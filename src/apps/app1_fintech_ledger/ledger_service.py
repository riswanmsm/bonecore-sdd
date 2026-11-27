"""
Application 1: AegisLedger — Autonomous FinTech Atomic Settlement & Fraud Guard.
Powered by the domain-agnostic `BoneCoreEngine` compiled from `.kiro/specs/domains/fintech_ledger.md`.
"""

from __future__ import annotations

from typing import Any

from src.skeleton_core.ears_compiler import DomainSpecPack
from src.skeleton_core.engine import BoneCoreEngine
from src.skeleton_core.system1_guard import GuardVerdict


DEFAULT_ACCOUNTS: dict[str, int] = {
    "treasury_vault": 25_000_000,   # $250,000.00
    "merchant_alpha": 5_000_000,    # $50,000.00
    "escrow_reserve": 10_000_000,   # $100,000.00
    "vendor_beta": 1_000_000,       # $10,000.00
}


class AegisLedgerApp:
    """FinTech double-entry wire settlement app running on BoneCoreEngine."""

    DOMAIN_ID = "fintech_ledger"

    def __init__(
        self,
        engine: BoneCoreEngine | None = None,
        initial_accounts: dict[str, int] | None = None,
    ) -> None:
        self.engine = engine or BoneCoreEngine()
        self.accounts: dict[str, int] = dict(initial_accounts or DEFAULT_ACCOUNTS)
        self.initial_total_cents: int = sum(self.accounts.values())
        self.settled_transfers: list[dict[str, Any]] = []
        self.vetoed_transfers: int = 0

        self.engine.register_domain_handler(
            domain_id=self.DOMAIN_ID,
            invariant_fn=self._check_fintech_invariants,
            apply_fn=self._apply_wire_transfer,
            state_fn=self.get_state,
        )

    def _check_fintech_invariants(
        self,
        spec: DomainSpecPack,
        payload: dict[str, Any],
    ) -> GuardVerdict | None:
        sender = payload.get("sender")
        receiver = payload.get("receiver")
        amount_cents = payload.get("amount_cents")

        if sender not in self.accounts or receiver not in self.accounts:
            self.vetoed_transfers += 1
            return GuardVerdict(
                allowed=False,
                code="UNKNOWN_LEDGER_ACCOUNT_VETO",
                reason=f"Unknown account in transfer '{sender}' -> '{receiver}'.",
                latency_ms=0.0,
                violated_clause_id="FIN-IF01",
                state_snapshot=self.get_state(),
            )

        if sender == receiver:
            self.vetoed_transfers += 1
            return GuardVerdict(
                allowed=False,
                code="SELF_TRANSFER_VETO",
                reason="Sender and receiver accounts must be distinct.",
                latency_ms=0.0,
                violated_clause_id="FIN-IF01",
                state_snapshot=self.get_state(),
            )

        if not isinstance(amount_cents, int) or isinstance(amount_cents, bool):
            self.vetoed_transfers += 1
            return GuardVerdict(
                allowed=False,
                code="INVALID_AMOUNT_TYPE_VETO",
                reason="amount_cents must be a positive integer in USD cents.",
                latency_ms=0.0,
                violated_clause_id="FIN-E01",
                state_snapshot=self.get_state(),
            )

        if amount_cents <= 0 or amount_cents > spec.max_single_tx_limit:
            self.vetoed_transfers += 1
            return GuardVerdict(
                allowed=False,
                code="VELOCITY_LIMIT_EXCEEDED_VETO",
                reason=(
                    f"Wire of ${amount_cents / 100:,.2f} violates FIN-E01 bound "
                    f"(0 < x <= ${spec.max_single_tx_limit / 100:,.2f})."
                ),
                latency_ms=0.0,
                violated_clause_id="FIN-E01",
                state_snapshot=self.get_state(),
            )

        if self.accounts[sender] < amount_cents:
            self.vetoed_transfers += 1
            return GuardVerdict(
                allowed=False,
                code="OVERDRAFT_CONSERVATION_VETO",
                reason=(
                    f"Insufficient funds in '{sender}' (${self.accounts[sender] / 100:,.2f} "
                    f"< ${amount_cents / 100:,.2f})."
                ),
                latency_ms=0.0,
                violated_clause_id="FIN-IF01",
                state_snapshot=self.get_state(),
            )

        return None

    def _apply_wire_transfer(
        self,
        spec: DomainSpecPack,
        payload: dict[str, Any],
    ) -> dict[str, Any]:
        sender = str(payload["sender"])
        receiver = str(payload["receiver"])
        amount_cents = int(payload["amount_cents"])
        idem_key = str(payload.get("idempotency_key", ""))

        before_total = sum(self.accounts.values())
        self.accounts[sender] -= amount_cents
        self.accounts[receiver] += amount_cents
        after_total = sum(self.accounts.values())

        if before_total != after_total or after_total != self.initial_total_cents:
            # Defensive rollback in case of impossible state drift (FIN-E02)
            self.accounts[sender] += amount_cents
            self.accounts[receiver] -= amount_cents
            raise RuntimeError("Double-entry conservation invariant violated!")

        tx_record = {
            "sender": sender,
            "receiver": receiver,
            "amount_cents": amount_cents,
            "amount_usd": round(amount_cents / 100.0, 2),
            "idempotency_key": idem_key,
            "conservation_verified": True,
            "total_system_cents": after_total,
        }
        self.settled_transfers.append(tx_record)
        return tx_record

    def execute_wire_transfer(
        self,
        sender: str,
        receiver: str,
        amount_cents: int,
        idempotency_key: str,
        memo: str = "wire_settlement",
    ) -> dict[str, Any]:
        """Submit a wire settlement request through BoneCoreEngine."""
        payload = {
            "sender": sender,
            "receiver": receiver,
            "amount_cents": amount_cents,
            "idempotency_key": idempotency_key,
            "memo": memo,
        }
        out = self.engine.execute(self.DOMAIN_ID, "wire_transfer", payload)
        if not out["verdict"]["allowed"] and out["verdict"]["code"] == "IDEMPOTENCY_REPLAY_VETO":
            self.vetoed_transfers += 1
        return out

    def get_state(self) -> dict[str, Any]:
        total_cents = sum(self.accounts.values())
        return {
            "domain_id": self.DOMAIN_ID,
            "accounts_cents": dict(self.accounts),
            "accounts_usd": {k: round(v / 100.0, 2) for k, v in self.accounts.items()},
            "total_cents": total_cents,
            "initial_total_cents": self.initial_total_cents,
            "conservation_intact": total_cents == self.initial_total_cents,
            "settled_count": len(self.settled_transfers),
            "vetoed_count": self.vetoed_transfers,
            "recent_transfers": self.settled_transfers[-10:],
        }

    def run_demo_scenarios(self) -> list[dict[str, Any]]:
        """Execute representative approved & vetoed FinTech scenarios."""
        return [
            self.execute_wire_transfer("treasury_vault", "merchant_alpha", 1_250_000, "wire-demo-001", "Vendor settlement"),
            self.execute_wire_transfer("treasury_vault", "merchant_alpha", 8_500_000, "wire-demo-002", "Exceeds $50k velocity"),
            self.execute_wire_transfer("treasury_vault", "merchant_alpha", 1_250_000, "wire-demo-001", "Replay attack"),
            self.execute_wire_transfer("vendor_beta", "escrow_reserve", 2_500_000, "wire-demo-003", "Overdraft attempt"),
        ]
