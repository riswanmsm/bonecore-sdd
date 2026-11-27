"""
System-1 Deterministic Guardrail Engine (`< 5ms` Invariant & Concurrency Gate).
Executes serializable contract checks, replay protection, and spec-bound invariants
before any state mutation or System-2 reasoning proceeds.
"""

from __future__ import annotations

import threading
import time
from dataclasses import dataclass, field
from typing import Any, Callable

from src.skeleton_core.ears_compiler import DomainSpecPack


@dataclass
class GuardVerdict:
    """Typed deterministic gating decision returned by System-1."""

    allowed: bool
    code: str
    reason: str
    latency_ms: float
    violated_clause_id: str | None = None
    state_snapshot: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "allowed": self.allowed,
            "code": self.code,
            "reason": self.reason,
            "latency_ms": round(self.latency_ms, 3),
            "violated_clause_id": self.violated_clause_id,
            "state_snapshot": self.state_snapshot,
        }


InvariantFn = Callable[[DomainSpecPack, dict[str, Any]], GuardVerdict | None]


class System1Guard:
    """Thread-safe, domain-agnostic System-1 deterministic gatekeeper."""

    def __init__(self) -> None:
        self.lock = threading.RLock()
        self._seen_keys: dict[str, set[str]] = {}
        self._invariants: dict[str, list[tuple[str, InvariantFn]]] = {}

    def register_invariant(self, domain_id: str, name: str, fn: InvariantFn) -> None:
        """Register a domain-injected invariant callback without polluting skeleton_core."""
        with self.lock:
            self._invariants.setdefault(domain_id, []).append((name, fn))

    def clear_idempotency_keys(self, domain_id: str | None = None) -> None:
        with self.lock:
            if domain_id is None:
                self._seen_keys.clear()
            else:
                self._seen_keys.pop(domain_id, None)

    def evaluate(
        self,
        spec: DomainSpecPack,
        payload: dict[str, Any],
        dry_run: bool = False,
    ) -> GuardVerdict:
        """Run deterministic System-1 checks in < 5ms under serializable lock."""
        t0 = time.perf_counter()
        with self.lock:
            if not isinstance(payload, dict) or not payload:
                return GuardVerdict(
                    allowed=False,
                    code="INVALID_PAYLOAD_SCHEMA",
                    reason="Payload must be a non-empty JSON object.",
                    latency_ms=(time.perf_counter() - t0) * 1000.0,
                    violated_clause_id="E-02",
                )

            idem_key = payload.get("idempotency_key")
            if idem_key is not None:
                domain_keys = self._seen_keys.setdefault(spec.domain_id, set())
                if str(idem_key) in domain_keys:
                    return GuardVerdict(
                        allowed=False,
                        code="IDEMPOTENCY_REPLAY_VETO",
                        reason=f"Duplicate idempotency_key '{idem_key}' intercepted by System-1 replay guard.",
                        latency_ms=(time.perf_counter() - t0) * 1000.0,
                        violated_clause_id="IF-01",
                    )

            if "limit_value" in payload:
                try:
                    val = float(payload["limit_value"])
                except (TypeError, ValueError):
                    return GuardVerdict(
                        allowed=False,
                        code="INVALID_NUMERIC_BOUND",
                        reason="Field 'limit_value' must be numeric.",
                        latency_ms=(time.perf_counter() - t0) * 1000.0,
                        violated_clause_id="E-02",
                    )
                if val <= 0 or val > spec.max_single_tx_limit:
                    return GuardVerdict(
                        allowed=False,
                        code="SPEC_LIMIT_EXCEEDED_VETO",
                        reason=(
                            f"Value {val} violates spec bound (0 < x <= {spec.max_single_tx_limit} "
                            f"{spec.resource_unit}) in {spec.domain_id}."
                        ),
                        latency_ms=(time.perf_counter() - t0) * 1000.0,
                        violated_clause_id="IF-01",
                    )

            for _, fn in self._invariants.get("*", []) + self._invariants.get(spec.domain_id, []):
                veto = fn(spec, payload)
                if veto is not None and not veto.allowed:
                    veto.latency_ms = (time.perf_counter() - t0) * 1000.0
                    return veto

            if idem_key is not None and not dry_run:
                self._seen_keys.setdefault(spec.domain_id, set()).add(str(idem_key))

            return GuardVerdict(
                allowed=True,
                code="APPROVED",
                reason=f"All System-1 invariants verified for {spec.domain_id} ({len(spec.clauses)} EARS clauses).",
                latency_ms=(time.perf_counter() - t0) * 1000.0,
            )
