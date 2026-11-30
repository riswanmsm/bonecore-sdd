# 💀 BoneCore-SDD — Spec-Driven Dual-Brain Skeleton Engine

> **Kiroween 2026 Submission** | **Primary Track:** 💀 **Skeleton Crew (\$5,000)**  
> **Stacked Tracks:** 🚀 **Best Startup Project (\$10,000)** · 🤖 **Best Kiro Crew App (\$1,000)** · 🏆 **Overall Podium (\$30,000)**  
> **Built With:** Kiro IDE, EARS Spec Packs, Steering Invariants, Agent Hooks, MCP Server, Kiro Crew (`@planner`, `@builder`, `@verifier`), Python, SQLite WAL, Property-Based Fuzzing

---

## ⚡ 30-Second Overview

* **What It Does:** **`BoneCore-SDD`** compiles Kiro `.kiro/specs/domains/*.md` EARS rules at runtime into `< 5ms` deterministic safety guardrails (`System-1`) and traceable multi-agent workflows (`System-2`)—letting **one untouched core engine (`src/skeleton_core/`)** hot-swap between **two live, mission-critical applications** in real time.
* **Who It's For:** AI builders, FinTech/HealthTech teams, and hackathon learners tired of fragile system prompts silently hallucinating overdrafts or unsafe actions.
* **Why Kiro Made This Possible:** Before Kiro, specs were static docs that rotted the moment code was written. With Kiro's `.kiro/` specs, always-on steering, and save-time hooks, the specification *is* the live runtime brain—guided playfully in the UI by **Spec-ter (`👻`)**, our mischievous haunting ghost who spotlights what to tap next and laughs when System-1 catches an attack.

---

## 📣 Kiro Features Used (Impossible to Miss)

| Kiro Feature | Where It Lives in This Repo | How It Powers `BoneCore-SDD` |
| :--- | :--- | :--- |
| **EARS Specifications** | [`.kiro/specs/requirements.md`](.kiro/specs/requirements.md) & [`.kiro/specs/domains/`](.kiro/specs/domains/) | Compiled live by `ears_compiler.py` to switch between FinTech (`AegisLedger`) and Clinical ER (`PulseTriage`) in `< 5ms`. |
| **Always-On Steering** | [`.kiro/steering/project-rules.md`](.kiro/steering/project-rules.md) & [`skeleton-decoupling.md`](.kiro/steering/skeleton-decoupling.md) | Enforces typed invariants and **zero domain imports** inside `src/skeleton_core/`. |
| **Agent Hooks (`PostFileSave`)** | [`.kiro/hooks/post-save-guard.json`](.kiro/hooks/post-save-guard.json) | Automatically runs `scripts/verify_invariants.py` on save to verify AST syntax, core decoupling, and zero leaked API keys. |
| **Model Context Protocol (MCP)** | [`.kiro/mcp.json`](.kiro/mcp.json) | Exposes `swap_domain_pack`, `evaluate_payload`, `verify_invariants`, and `audit_chain_status` over JSON-RPC 2.0. |
| **Kiro Crew Custom Agents** | [`.kiro/agents/{planner,builder,verifier}.json`](.kiro/agents/) | Coordinates `@planner` $\rightarrow$ `@builder` $\rightarrow$ `@verifier` traces across every execution. |
| **Property-Based Testing** | [`tests/property_tests/test_invariants.py`](tests/property_tests/test_invariants.py) | Fuzzes canonical roundtrip, EARS idempotence, FinTech conservation, Clinical safety, and SHA-256 tamper detection. |

---

## 🎯 Two Distinct Live Applications, One Shared Skeleton

Without modifying a single line of `src/skeleton_core/`, **BoneCore** hot-swaps EARS specification packs to power:

1. **🏦 Application 1 — `AegisLedger` (FinTech Atomic Settlement & Fraud Guard):**
   * Powered by [`.kiro/specs/domains/fintech_ledger.md`](.kiro/specs/domains/fintech_ledger.md)
   * Enforces double-entry balance conservation (`sum(before) == sum(after)`), idempotent replay protection, and `$50,000` single-wire velocity limits.
2. **🏥 Application 2 — `PulseTriage` (Clinical ER Acuity & Medication Safety Verifier):**
   * Powered by [`.kiro/specs/domains/clinical_triage.md`](.kiro/specs/domains/clinical_triage.md)
   * Computes Emergency Severity Index (`ESI 1–5`) from patient vitals, enforces atomic ICU bed allocation locks, and vetoes lethal drug dosage contraindications.

---

## 🌱 Built to Outlive Kiroween (Open-Source Tool & Learner Resource)

* **Bootstrap Your Own Domain Pack in 1 Command:** Any builder can generate a new `.kiro/specs/domains/<domain>.md` pack and plug a 3rd, 4th, or 10th domain into `BoneCoreEngine`:
  ```bash
  python3 scripts/create_domain_pack.py --domain supply_chain --app-name "VaultChain Guard" --unit PALLETS --limit 500
  ```
* **Zero External Runtime Dependencies & Zero API Keys Required:** Runs 100% locally on Python stdlib (`sqlite3`, `http.server`, `unittest`)—safe, reproducible, and ready to fork.
* **14-Chapter Textbook & Cross-Model Runbook:** [**`PROJECT_BOOK.md`**](PROJECT_BOOK.md) · [**`STATE.json`**](STATE.json) · [`.agents/skills/kiroween-hackathon/SKILL.md`](.agents/skills/kiroween-hackathon/SKILL.md)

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
│   ├── hooks/                              # PostFileSave Sub-15ms AST, Decoupling & Secret Guard
│   ├── mcp.json                            # Model Context Protocol Tool Server
│   └── agents/                             # Kiro Crew (@planner, @builder, @verifier)
├── src/
│   ├── skeleton_core/                      # Reusable Domain-Agnostic Skeleton Engine
│   ├── apps/
│   │   ├── app1_fintech_ledger/            # App 1: AegisLedger FinTech Engine
│   │   └── app2_clinical_triage/           # App 2: PulseTriage Clinical ER Engine
│   └── web/                                # Split-Screen Dashboard + Spec-ter Guiding Ghost
├── tests/                                  # Property-Based Invariants & Dual-App Integration Suite
└── scripts/                                # Domain Pack Generator, Secret/AST Guard & Auditor
```

---

## ⚡ Quick-Start & Verification

```bash
# 1. Run AST, Zero-Domain-Leakage & Zero-API-Key Guard
python3 scripts/verify_invariants.py

# 2. Run Property-Based & Dual-App Integration Tests (Zero-Dependency)
python3 -m unittest discover -s tests -v

# 3. Run MCP JSON-RPC 2.0 Server Self-Test
python3 -m src.skeleton_core.mcp_server --self-test

# 4. Run the 100-Point Kiroween Compliance & Skeleton Crew Auditor
python3 .agents/skills/kiroween-hackathon/scripts/audit_kiroween_compliance.py --repo .

# 5. Launch Split-Screen Dual-App Dashboard with Spec-ter Ghost (http://127.0.0.1:8090)
python3 -m src.web.server --port 8090
```
