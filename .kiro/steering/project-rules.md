---
inclusion: always
---

# Global Project Steering & Engineering Standards

## 1. Non-Negotiable Invariants
- All generated code must be strictly typed, deterministic, and backed by Hypothesis property-based assertions.
- The root `.kiro/` directory must remain tracked in Git and never added to `.gitignore`.
- Every state mutation must pass through `System-1` deterministic invariant gating prior to execution.
- Concurrency operations must guarantee zero deadlocks and zero double-allocations.

## 2. Model-Agnostic Execution
- Update `STATE.json` at the end of every work session.
- Always run `audit_kiroween_compliance.py` and `pytest` before marking any milestone complete.
