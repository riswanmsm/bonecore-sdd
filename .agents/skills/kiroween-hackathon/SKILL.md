---
name: kiroween-hackathon
description: >-
  Complete model-agnostic, cross-session engineering, multi-agent orchestration, deterministic guardrails,
  and submission runbook for the Kiroween 2026 AI Hackathon (Oct 30 - Dec 4, 2026; $100,000 cash prize pool,
  hosted by Kiro & AWS on Devpost). Locked-in strategy for the Skeleton Crew Track ($5k) + Best Startup ($10k)
  + Best Kiro Crew App ($1k) + Overall Podium ($30k). Use this skill whenever any model (Gemini, Claude, Qwen,
  Gemma, GPT, Kiro, Antigravity) is designing, building, orchestrating, auditing, or submitting our Kiroween
  Skeleton Crew project (`BoneCore`: 1 Spec-Driven Dual-Brain Skeleton powering 2 distinct live applications:
  `AegisLedger` FinTech & `PulseTriage` Clinical ER), configuring root `/.kiro` artifacts (EARS specs, steering,
  agent hooks, MCP, Kiro Crew), executing Hypothesis property-based tests, or verifying sub-3-minute video demos.
---

# 🎃 Kiroween 2026 Master Hackathon Skill — 💀 Skeleton Crew Edition (`BoneCore`)

This skill provides a **100% model-agnostic, cross-session engineering runbook and deterministic guardrail suite** so **any LLM or coding agent** (Gemini, Claude, Qwen, Gemma, Llama, Kiro IDE, Antigravity) can seamlessly build, verify, and submit a podium-grade entry for **Kiroween 2026** (**$100,000 USD** cash prize pool hosted by Kiro & AWS on Devpost).

---

## 1. Cross-Model Continuity Protocol (Execute First in Every Session!)

Any model or agent starting or resuming work on `/Users/riswansaheed/Development/competitions/kiroween` **MUST** execute this 4-step handoff protocol:

1. **Read Live Project State & Next Action:**
   ```bash
   cat /Users/riswansaheed/Development/competitions/kiroween/STATE.json
   ```
2. **Run the Deterministic 100-Point Compliance & Skeleton Crew Auditor:**
   ```bash
   python3 /Users/riswansaheed/Development/competitions/.agents/skills/kiroween-hackathon/scripts/audit_kiroween_compliance.py \
     --repo /Users/riswansaheed/Development/competitions/kiroween
   ```
3. **Run the Property-Based & Dual-Application Test Suite:**
   ```bash
   python3 -m unittest discover -s /Users/riswansaheed/Development/competitions/kiroween/tests/property_tests -v
   ```
4. **Update `STATE.json` Before Ending Your Turn:**
   Always record completed milestones, test counts, compliance scores, and the exact next task in `/Users/riswansaheed/Development/competitions/kiroween/STATE.json` so the next model session resumes with zero context loss.

---

## 2. Competition Vital Signs, Prize Stacking & Zero-Credit Privacy Policy

| Dimension | Specification | Strategic Rule / Guardrail |
| :--- | :--- | :--- |
| **Official Devpost Hub** | [kiroween.devpost.com](https://kiroween.devpost.com/) | Official submission portal |
| **Submission Window** | **Oct 30, 2026 (1:00 PM PDT) – Dec 4, 2026 (2:00 PM PST)** | Hard deadline; zero extensions |
| **Locked Primary Track** | **💀 Skeleton Crew ($5,000 Cash)** | *Mandate:* Build a lean, flexible architectural foundation and demonstrate it powering **two distinct applications**. |
| **Stacked Prizes ($46k Max)** | • **1st Place Overall:** $30,000 ($20k 2nd / $10k 3rd)<br>• **Best Skeleton Crew:** $5,000<br>• **Best Startup Project:** $10,000<br>• **Best Kiro Crew App:** $1,000<br>• **Best Demo:** $1,000 | Single submission stacks Primary Track + Overall + Startup + Kiro Crew + Demo prizes. |
| **Biometric KYC / Credits Policy** | **Zero-Didit / Local-First Build** | Do **not** submit biometric ID to Didit for the optional $80 credit coupon. Build & verify 99% of code, `.kiro/` artifacts, MCP tools, and Hypothesis tests model-agnostically in local workspace; use Kiro IDE Free tier (or $20 Pro) only for the 40-second split-screen video clip. |
| **Team Size** | **Solo or up to 3 members** | Single designated submitter on Devpost |

---

## 3. The 6 Non-Negotiable Disqualification Safeguards

> [!CAUTION]
> 1. **Commit Timestamp Boundary:** The repository's first git commit **MUST be on or after October 30, 2026 at 1:00 PM PDT (`2026-10-30T20:00:00Z`)**. Never merge git history from older repositories (`architectos-pulse`, etc.).
> 2. **Root `/.kiro` Inclusion:** The repository root **MUST** contain `/.kiro/` (`specs/`, `steering/`, `hooks/`, `mcp.json`, `agents/`) and it must **NEVER** be ignored in `.gitignore` (enforce `!.kiro/`).
> 3. **Skeleton Crew Dual-App Proof:** To win **Skeleton Crew**, the repository and video demo must prove **one shared core engine (`src/skeleton_core/`)** powering **at least two radically distinct applications** (`App-A: AegisLedger` FinTech & `App-B: PulseTriage` Clinical ER) without duplicating core engine logic.
> 4. **Open-Source License:** A valid OSI license (`LICENSE` — MIT or Apache 2.0) **MUST** exist at the repository root.
> 5. **Strict Sub-3-Minute Video Cap:** Public YouTube video demo must be strictly $\le$ **180 seconds (target $\le$ 170s)**. Judges stop watching at `3:00`.
> 6. **Live Functioning Software:** Video must show the live applications and `.kiro` workflows functioning in real time (no static slide decks).

---

## 4. Our Winning Architecture: `BoneCore` (Dual-Brain Spec-Driven Skeleton)

### 4.1 The Core Thesis (Why Judges Pick This for Skeleton Crew + Startup + Overall)
Modern AI applications fail in production because business rules are buried inside brittle prompts. **`BoneCore`** is a **Spec-Driven Dual-Brain Skeleton Engine** where the application behavior is 100% compiled at runtime from `.kiro/specs/` EARS grammar packs and enforced by deterministic System-1 guardrails.

To prove extreme architectural flexibility for the **💀 Skeleton Crew** track, **one untouched `src/skeleton_core/` engine** dynamically hot-swaps `.kiro/specs/domains/<pack>/` to power **two high-stakes applications simultaneously**:

```text
                       ┌───────────────────────────────────────────────┐
                       │         ROOT /.kiro CONTROL PLANE             │
                       │  • specs/domains/{fintech,clinical}/ (EARS)   │
                       │  • steering/ (inclusion: always invariants)   │
                       │  • hooks/ (PostFileSave & PreToolCall guards) │
                       │  • agents/ (@planner, @builder, @verifier)    │
                       │  • mcp.json (JSON-RPC 2.0 Tool Server)        │
                       └───────────────────────┬───────────────────────┘
                                               │ Hot-Swappable Spec Pack (< 10ms)
                                               ▼
                       ┌───────────────────────────────────────────────┐
                       │      src/skeleton_core/ (THE SKELETON)        │
                       │  1. ears_compiler.py   (EARS AST Parser)      │
                       │  2. system1_guard.py   (<5ms Invariant Gate)  │
                       │  3. system2_crew.py    (Model-Agnostic Crew)  │
                       │  4. wal_audit_store.py (Cryptographic Ledger) │
                       │  5. mcp_server.py      (Unified MCP Server)   │
                       └───────────┬───────────────────────┬───────────┘
                                   │                       │
            ┌──────────────────────┘                       └──────────────────────┐
            ▼                                                                     ▼
┌───────────────────────────────────────────┐         ┌───────────────────────────────────────────┐
│   APP 1: AegisLedger (FinTech & Fraud)    │         │  APP 2: PulseTriage (Clinical ER Safety)  │
│ • Spec Pack: .kiro/specs/domains/fintech  │         │ • Spec Pack: .kiro/specs/domains/clinical │
│ • Double-entry balance conservation       │         │ • ESI (1-5) acuity deterministic triage   │
│ • Velocity & double-spend interception    │         │ • Contraindication & dosage bounds guard  │
│ • Atomic wire settlement + SHA-256 audit  │         │ • Zero-double-booking ICU bed lock        │
└───────────────────────────────────────────┘         └───────────────────────────────────────────┘
```

### 4.2 Repository Directory Structure (`/Users/riswansaheed/Development/competitions/kiroween`)

```text
kiroween/
├── STATE.json                              # Cross-model session continuity & milestone tracker
├── README.md                               # Judge-facing pitch, architecture, & quick-start
├── PROJECT_BOOK.md                         # 14-Chapter Kiro Master Textbook (Skeleton Crew Edition)
├── LICENSE                                 # MIT Open-Source License (Required)
├── .gitignore                              # Explicitly protects !.kiro/
├── .kiro/                                  # REQUIRED ROOT KIRO ARTIFACTS
│   ├── specs/
│   │   ├── requirements.md                 # Core Skeleton EARS Requirements (U/E/S/W/IF)
│   │   ├── design.md                       # Dual-Brain + Dual-App System Architecture
│   │   ├── tasks.md                        # Atomic implementation checklist mapped to EARS IDs
│   │   └── domains/                        # Hot-swappable domain spec packs for Skeleton Crew
│   │       ├── fintech_ledger.md           # App 1 EARS Spec Pack (AegisLedger)
│   │       └── clinical_triage.md          # App 2 EARS Spec Pack (PulseTriage)
│   ├── steering/
│   │   ├── project-rules.md                # Global steering (`inclusion: always`)
│   │   └── skeleton-decoupling.md          # Enforces zero domain leakage in src/skeleton_core/
│   ├── hooks/
│   │   ├── post-save-guard.json            # PostFileSave -> AST, type & decoupling verification
│   │   └── pre-commit-pbt.json             # Runs fast Hypothesis invariant check
│   ├── mcp.json                            # Registers `bonecore-mcp` server
│   └── agents/                             # Kiro Crew Multi-Agent Seat Definitions
│       ├── planner.json                    # @planner: System-2 EARS Blueprint Architect
│       ├── builder.json                    # @builder: Atomic Engine & UI Implementer
│       └── verifier.json                   # @verifier: System-1 Hypothesis & AST Gatekeeper
├── src/
│   ├── skeleton_core/                      # 100% Domain-Agnostic Reusable Skeleton Engine
│   │   ├── __init__.py
│   │   ├── ears_compiler.py                # Compiles EARS clauses into executable runtime rules
│   │   ├── system1_guard.py                # Sub-5ms deterministic invariant & concurrency guard
│   │   ├── system2_crew.py                 # Model-agnostic Kiro Crew router (Claude/Gemini/Local)
│   │   ├── wal_audit_store.py              # SQLite WAL hash-chained immutable state store
│   │   └── mcp_server.py                   # Model Context Protocol server exposing skeleton tools
│   ├── apps/                               # Two Distinct Applications Powered by `skeleton_core`
│   │   ├── app1_fintech_ledger/            # App 1: AegisLedger (FinTech Settlement & Fraud Guard)
│   │   └── app2_clinical_triage/           # App 2: PulseTriage (Clinical ER Triage & Dosage Guard)
│   └── web/                                # Split-Screen Interactive Dual-App Chameleon UI (FastAPI + Tailwind)
├── tests/
│   ├── property_tests/                     # Lesson 4: Hypothesis Property-Based Fuzzing Suite
│   │   └── test_invariants.py
│   └── test_dual_apps.py                   # Proves 1 Skeleton Core powers both FinTech & Clinical apps
└── scripts/
    ├── verify_invariants.py                # Sub-15ms hook target verifying AST & zero domain leakage
    ├── audit_kiroween_compliance.py        # 100-Point compliance + Skeleton Crew readiness auditor
    ├── scaffold_kiroween_project.py        # Deterministic workspace scaffolder
    └── verify_video_and_metadata.py        # Video duration (<= 180s) & Devpost metadata validator
```

---

## 5. Model-Agnostic Seat Mandates (System-1 + System-2 Kiro Crew)

Whether executed by a single agent sequentially or via parallel subagents (`invoke_subagent` / Kiro Crew / Claude Code / Gemini CLI), adhere strictly to these four standing seat mandates:

### Seat 1: `@planner` (System-2 EARS Blueprint Architect)
* **Responsibility:** Translates user stories or new domain requirements into formal EARS syntax (`UBIQUITOUS`, `WHEN`, `WHILE`, `WHERE`, `IF...THEN`) inside `.kiro/specs/`.
* **Hard Invariant:** Never writes application Python/JS code directly. Updates `.kiro/specs/requirements.md`, `.kiro/specs/domains/*.md`, and `.kiro/specs/tasks.md`.

### Seat 2: `@builder` (Skeleton Core & Dual-App Engineer)
* **Responsibility:** Implements `src/skeleton_core/`, `src/apps/app1_fintech_ledger/`, `src/apps/app2_clinical_triage/`, and `src/web/` to satisfy `@planner`'s EARS IDs.
* **Hard Invariant:** **Strict Decoupling Rule:** Files inside `src/skeleton_core/` must **NEVER** import from `src/apps/` or hardcode domain strings (`fintech`, `clinical`). All domain specifics must be injected via `.kiro/specs/domains/*.md`.

### Seat 3: `@verifier` (System-1 Deterministic Gatekeeper)
* **Responsibility:** Authors and runs `tests/property_tests/` (Hypothesis fuzzing across 4 universal properties: *Roundtrip*, *Idempotence*, *Conservation/Invariant Preservation*, *Adversarial Boundedness*) and runs `scripts/verify_invariants.py`.
* **Hard Invariant:** Vetoes any commit or milestone completion if `audit_kiroween_compliance.py` scores `< 100/100` or if any Hypothesis property test fails.

### Seat 4: `@producer` (Demo Storyboard & Devpost Packaging Specialist)
* **Responsibility:** Crafts the split-screen visual UI showcase, verifies the `< 175s` video storyboard, and prepares the **Best Startup Project ($10k)** + **Best Kiro Crew ($1k)** Devpost submission text.

---

## 6. Deterministic Guardrail Commands

Run these commands from any terminal or model environment:

1. **Full 100-Point Compliance & Skeleton Crew Audit:**
   ```bash
   python3 /Users/riswansaheed/Development/competitions/.agents/skills/kiroween-hackathon/scripts/audit_kiroween_compliance.py \
     --repo /Users/riswansaheed/Development/competitions/kiroween
   ```
2. **Sub-15ms Hook & Architectural Decoupling Guard:**
   ```bash
   python3 /Users/riswansaheed/Development/competitions/kiroween/scripts/verify_invariants.py
   ```
3. **Scaffold or Repair a Skeleton Crew Workspace:**
   ```bash
   python3 /Users/riswansaheed/Development/competitions/.agents/skills/kiroween-hackathon/scripts/scaffold_kiroween_project.py \
     --name bonecore-sdd --track skeleton-crew --target /Users/riswansaheed/Development/competitions/kiroween
   ```
4. **Verify Video Duration ($\le$ 180s) & Devpost Metadata:**
   ```bash
   python3 /Users/riswansaheed/Development/competitions/.agents/skills/kiroween-hackathon/scripts/verify_video_and_metadata.py \
     --video /path/to/demo.mp4 --url https://youtu.be/xyz --repo https://github.com/riswanmsm/kiroween
   ```

---

## 7. Progressive Disclosure Reference Files

* **[Master Project Book (14 Chapters)](./references/PROJECT_BOOK.md):** Complete textbook covering Kiro University Lessons 1–7, the Skeleton Crew `BoneCore` architecture, Startup prize positioning, and the 2m45s video storyboard.
* **[Compliance & Skeleton Crew Auditor (`audit_kiroween_compliance.py`)](./scripts/audit_kiroween_compliance.py):** 100-point rubric + disqualification + dual-app decoupling inspector.
* **[Project Scaffolder (`scaffold_kiroween_project.py`)](./scripts/scaffold_kiroween_project.py):** Bootstraps or upgrades a compliant Skeleton Crew repository.
* **[Video & Metadata Validator (`verify_video_and_metadata.py`)](./scripts/verify_video_and_metadata.py):** Enforces the `< 3:00` video rule and Devpost submission fields.
* **[Template Library (`examples/`)](./examples/):** Reference EARS specs, steering docs, hooks, MCP configs, and Kiro Crew agent definitions.
