---
inclusion: always
---

# Global Project Steering & Engineering Standards

## 1. Non-Negotiable Invariants
- Code generated must be clean, typed, and accompanied by property-based assertions.
- The `.kiro` directory must remain pristine and never added to `.gitignore`.
- Every external tool invocation must pass through deterministic schema validation.
- Concurrency operations must guarantee zero deadlocks and zero double-booking/double-writes.

## 2. Formatting & Documentation Standards
- Python code: PEP 8, strict type hints, docstrings with complexity notes.
- Frontend code: Tailwind CSS, semantic HTML, accessible ARIA attributes.
