---
inclusion: always
---

# Global Architectural Steering Rules & Non-Negotiable Invariants

## 1. Core System Invariants
- Deterministic Guardrails: Every agent action that modifies state must pass through a System-1 deterministic gate (`< 15ms`).
- Clean Repository Boundary: The root `/.kiro` folder contains the canonical system blueprint. It must NEVER be added to `.gitignore`.
- Typing & Contracts: Python code must be fully type-annotated (`mypy --strict` compliant). TypeScript/JavaScript must be strict mode.

## 2. Concurrency & Reliability
- Zero Double-Booking / Double-Write: Use atomic transactions with explicit row-level locks or SQLite `BEGIN IMMEDIATE;`.
- Bounded Retries: Exponential backoff with jitter; maximum 3 retry attempts before falling back to circuit breakers.

## 3. UI/UX Design Standards (Spooky Theme)
- Dark mode first: Backgrounds `#0a0a0f`, `#12121a`, with high-contrast accenting (`#ff7700` pumpkin orange, `#9d4edd` spectral purple, `#00f5d4` ecto teal).
- Zero layout shifts (CLS < 0.1), sub-second page interactive state.
