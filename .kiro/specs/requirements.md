# System Requirements Specification (EARS Grammar)

> **Project:** `bonecore-sdd` (`BoneCore` Dual-Brain Spec-Driven Skeleton)  
> **Primary Track:** 💀 **Skeleton Crew** (Building a lean, flexible Spec-Driven Dual-Brain architectural skeleton demonstrated across two distinct mission-critical applications (AegisLedger FinTech & PulseTriage Clinical ER).)  
> **Stacked Tracks:** 🚀 Best Startup Project ($10k) + 🤖 Best Kiro Crew App ($1k) + 🏆 Overall ($30k)  
> **Standard:** Easy Approach to Requirements Syntax (EARS)

---

## 1. Ubiquitous Requirements (Skeleton Core Invariants)
* **U-01:** THE SYSTEM SHALL maintain an immutable, SHA-256 hash-chained audit log of all state mutations and agent evaluations in SQLite with WAL mode.
* **U-02:** THE SYSTEM SHALL enforce strict architectural decoupling where `src/skeleton_core/` contains zero imports or hardcoded references to domain applications in `src/apps/`.
* **U-03:** THE SYSTEM SHALL enforce zero unhandled runtime exceptions, returning deterministic typed `GuardVerdict` envelopes across all boundaries.

## 2. Event-Driven Requirements (WHEN ... THE SYSTEM SHALL ...)
* **E-01:** WHEN a domain EARS specification pack is loaded from `.kiro/specs/domains/`, THE SYSTEM SHALL compile all `WHEN ... THE SYSTEM SHALL` clauses and numeric invariants into an executable rule table within 15ms.
* **E-02:** WHEN an incoming domain transaction or clinical telemetry payload is submitted, THE SYSTEM SHALL execute System-1 deterministic schema and invariant gating within 10ms prior to invoking System-2 Kiro Crew reasoning.
* **E-03:** WHEN an operator triggers a hot-swap between Application 1 (`AegisLedger` FinTech) and Application 2 (`PulseTriage` Clinical ER), THE SYSTEM SHALL switch active domain rules and MCP tool bindings without restarting the core runtime.
* **E-04:** WHEN a tool execution or state mutation fails an invariant check, THE SYSTEM SHALL execute an atomic rollback and emit a structured violation diagnostic.

## 3. State-Driven Requirements (WHILE ... THE SYSTEM SHALL ...)
* **S-01:** WHILE operating in offline or zero-cloud mode, THE SYSTEM SHALL route Kiro Crew (`@planner`, `@builder`, `@verifier`) orchestration through the local deterministic reasoning engine with 100% functional continuity.
* **S-02:** WHILE concurrent requests target a shared resource pool (account balance or ICU bed inventory), THE SYSTEM SHALL enforce serializable row-level locking to prevent double-allocation.

## 4. Optional Feature Requirements (WHERE ... THE SYSTEM SHALL ...)
* **W-01:** WHERE Model Context Protocol (MCP) clients connect via `.kiro/mcp.json`, THE SYSTEM SHALL expose unified JSON-RPC tools (`evaluate_payload`, `swap_domain_pack`, `verify_invariants`, `audit_chain_status`).

## 5. Unwanted Behavior Requirements (IF ... THEN THE SYSTEM SHALL ...)
* **IF-01:** IF a payload violates domain conservation laws (e.g., negative ledger balance, duplicate transaction nonce, or lethal drug dosage contraindication), THEN THE SYSTEM SHALL veto execution in System-1 and log a high-severity security/safety event.
