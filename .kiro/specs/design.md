# System Design Document — `BoneCore` Skeleton Crew Architecture

> **Architecture:** Spec-Driven Dual-Brain Skeleton (`System-1` Deterministic Gatekeeper + `System-2` Kiro Crew)  
> **Track Mandate:** One lean, decoupled core foundation powering two distinct applications (`AegisLedger` FinTech & `PulseTriage` Clinical ER).

---

## 1. Dual-Brain + Dual-App Architecture

```text
[ .kiro/specs/domains/fintech_ledger.md ]      [ .kiro/specs/domains/clinical_triage.md ]
                   │                                                │
                   └──────────────────────┬─────────────────────────┘
                                          ▼
                   ┌──────────────────────────────────────────────┐
                   │   src/skeleton_core/ (REUSABLE SKELETON)     │
                   │  • ears_compiler.py: Parses EARS -> Rules    │
                   │  • system1_guard.py: <5ms Invariant Gate     │
                   │  • system2_crew.py:  @planner/@builder/@ver. │
                   │  • wal_audit_store.py: SQLite WAL Hash Chain │
                   │  • mcp_server.py: JSON-RPC 2.0 MCP Server    │
                   └──────────┬────────────────────────┬──────────┘
                              │                        │
                 ┌────────────┘                        └────────────┐
                 ▼                                                  ▼
┌──────────────────────────────────┐              ┌──────────────────────────────────┐
│ App 1: AegisLedger (FinTech)     │              │ App 2: PulseTriage (Clinical ER) │
│ • Double-entry atomic settlement │              │ • ESI 1-5 vitals acuity scoring  │
│ • Overdraft & replay veto        │              │ • Dosage & contraindication veto │
└──────────────────────────────────┘              └──────────────────────────────────┘
```
