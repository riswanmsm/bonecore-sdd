# 💀 BoneCore-SDD — Spec-Driven Dual-Brain Skeleton Engine

> **Kiroween 2026 Submission** | **Primary Track:** 💀 **Skeleton Crew ($5,000)**  
> **Stacked Tracks:** 🚀 **Best Startup Project ($10,000)** · 🤖 **Best Kiro Crew App ($1,000)** · 🏆 **Overall Podium ($30,000)**  
> **Built With:** Kiro IDE, EARS Spec Packs, Steering Invariants, Agent Hooks, MCP Server, Kiro Crew (`@planner`, `@builder`, `@verifier`), Hypothesis PBT

---

## 🎯 The Skeleton Crew Thesis: One Core Engine, Two Mission-Critical Worlds

Most AI applications hardcode domain logic inside fragile prompts. **`BoneCore-SDD`** is a **100% domain-agnostic, reusable architectural skeleton** (`src/skeleton_core/`) that compiles formal `.kiro/specs/domains/*.md` EARS specifications at runtime into deterministic **System-1 Guardrails** (`< 5ms`) and **System-2 Kiro Crew Workflows**.

Without modifying a single line of `src/skeleton_core/`, **BoneCore** hot-swaps EARS specification packs in `< 10ms` to power **two radically distinct applications side-by-side**:

1. **🏦 Application 1 — `AegisLedger` (FinTech Atomic Settlement & Fraud Guard):**
   * Powered by [`.kiro/specs/domains/fintech_ledger.md`](.kiro/specs/domains/fintech_ledger.md)
   * Enforces double-entry balance conservation (`sum(before) == sum(after)`), idempotent replay protection, and `$50,000` single-wire velocity limits.
2. **🏥 Application 2 — `PulseTriage` (Clinical ER Acuity & Medication Safety Verifier):**
   * Powered by [`.kiro/specs/domains/clinical_triage.md`](.kiro/specs/domains/clinical_triage.md)
   * Computes Emergency Severity Index (`ESI 1–5`) from patient vitals, enforces atomic ICU bed allocation locks, and vetoes lethal drug dosage contraindications.

---

## 📖 Master Project Book & Model-Agnostic Skill
* **14-Chapter Textbook:** [**`PROJECT_BOOK.md`**](PROJECT_BOOK.md)
* **Live Session State (Model-Agnostic Continuity):** [**`STATE.json`**](STATE.json)
* **Master Skill Runbook:** [`.agents/skills/kiroween-hackathon/SKILL.md`](.agents/skills/kiroween-hackathon/SKILL.md)

---

## 🏗️ Repository Architecture

```text
kiroween/
├── STATE.json                              # Cross-model session continuity & milestone state
├── .kiro/                                  # Root Kiro Control Plane (Committed & Tracked)
│   ├── specs/
│   │   ├── requirements.md                 # Core Skeleton EARS Requirements
│   │   ├── design.md                       # System-1 + System-2 Dual-App Blueprint
│   │   ├── tasks.md                        # Implementation Checklist
│   │   └── domains/                        # Hot-Swappable Skeleton Crew Spec Packs
│   │       ├── fintech_ledger.md           # App 1 EARS Spec Pack (AegisLedger)
│   │       └── clinical_triage.md          # App 2 EARS Spec Pack (PulseTriage)
│   ├── steering/                           # Always-Injected Coding & Decoupling Invariants
│   ├── hooks/                              # PostFileSave Sub-15ms AST & Decoupling Guard
│   ├── mcp.json                            # Model Context Protocol Tool Server
│   └── agents/                             # Kiro Crew (@planner, @builder, @verifier)
├── src/
│   ├── skeleton_core/                      # Reusable Domain-Agnostic Skeleton Engine
│   ├── apps/
│   │   ├── app1_fintech_ledger/            # App 1: AegisLedger FinTech Engine
│   │   └── app2_clinical_triage/           # App 2: PulseTriage Clinical ER Engine
│   └── web/                                # Split-Screen Dual-App Chameleon Dashboard
├── tests/property_tests/                   # Hypothesis Property-Based Invariant Fuzzing
└── scripts/                                # Deterministic Compliance & Hook Verifiers
```

---

## ⚡ Quick-Start & Verification

```bash
# 1. Run the 100-Point Kiroween Compliance & Skeleton Crew Auditor
python3 .agents/skills/kiroween-hackathon/scripts/audit_kiroween_compliance.py --repo .

# 2. Run Sub-15ms Hook & Zero-Domain-Leakage Invariant Check
python3 scripts/verify_invariants.py

# 3. Run Property-Based & Dual-App Integration Tests (Zero-Dependency)
python3 -m unittest discover -s tests -v

# 4. Run MCP JSON-RPC 2.0 Server Self-Test
python3 -m src.skeleton_core.mcp_server --self-test

# 5. Launch Split-Screen Dual-App Chameleon Dashboard (http://127.0.0.1:8090)
python3 -m src.web.server --port 8090
```
