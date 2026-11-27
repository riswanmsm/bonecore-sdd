---
inclusion: always
---

# Skeleton Crew Decoupling Invariant

1. **Zero Domain Leakage in Core:** Modules inside `src/skeleton_core/` MUST NEVER import from `src/apps/` or hardcode domain-specific business thresholds.
2. **Spec-Driven Injection:** All domain-specific rules, limits, and invariants for `AegisLedger` (FinTech) and `PulseTriage` (Clinical ER) must be loaded dynamically from `.kiro/specs/domains/*.md`.
