---
domain_id: fintech_ledger
app_name: "AegisLedger: Autonomous FinTech Settlement & Fraud Guard"
version: "1.0.0"
resource_unit: "USD_CENTS"
max_single_tx_limit: 5000000
---

# Domain Spec Pack 1: AegisLedger (FinTech & Atomic Settlement)

## EARS Domain Clauses
* **FIN-E01:** WHEN a wire transfer payload is received, THE SYSTEM SHALL verify that `amount_cents > 0` and `amount_cents <= 5000000` ($50,000.00 max single wire).
* **FIN-E02:** WHEN a transfer is committed between sender and receiver accounts, THE SYSTEM SHALL preserve strict double-entry conservation (`sum(balances_before) == sum(balances_after)`).
* **FIN-IF01:** IF a transaction reuses an existing `idempotency_key` or causes an account overdraft (`balance_after < 0`), THEN THE SYSTEM SHALL reject the transfer with `DOUBLE_SPEND_OR_OVERDRAFT_VETO`.
