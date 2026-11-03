# System Design Document

> **Architecture:** Dual-Brain System (System-1 Deterministic Gating + System-2 Agent Reasoning)  
> **Repository:** kiroween

---

## 1. High-Level Architecture

```text
[ External Inputs / Telemetry ]
               │
               ▼
┌──────────────────────────────────────────────┐
│  System-1: Deterministic Guardrail (Jev)     │  < 10ms Invariant Verification
│  • Pydantic Schema Validation                │  Pre-Tool Call Interception
│  • Race-Condition & Safety Gating            │
└──────────────────────┬───────────────────────┘
                       │ Validated State
                       ▼
┌──────────────────────────────────────────────┐
│  System-2: Multi-Agent Engine (Kiro Crew)    │
│  • @planner: Synthesizes EARS tasks          │
│  • @builder: Implements atomic business logic│
│  • @verifier: Audits property tests          │
└──────────────────────┬───────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────┐
│  Model Context Protocol (MCP) Bridge         │
│  • Local SQLite / Storage Service            │
│  • Domain Adapter Subsystem                  │
└──────────────────────────────────────────────┘
```
