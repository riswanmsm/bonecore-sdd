# 🎃 Kiroween 2026 — Devpost Submission & 2m45s Video Recording Runbook

> **Submission Deadline:** December 4, 2026 at 2:00 PM PST (`22:00 UTC`)  
> **Primary Track:** 💀 **Skeleton Crew ($5,000)**  
> **Stacked Eligible Prizes:** 🏆 Overall Podium ($30k/$20k/$10k) · 🚀 Best Startup Project ($10,000) · 🤖 Best Kiro Crew App ($1,000) · 🎬 Best Demo ($1,000)

---

## 1. Ready-to-Paste Devpost Form Fields

* **Project Name (<= 60 chars):**  
  `BoneCore-SDD: Spec-Driven Dual-Brain Skeleton`
* **Tagline (<= 200 chars):**  
  `One zero-leakage EARS Spec-Driven skeleton engine hot-swapping in <5ms to guard both FinTech wire settlements (AegisLedger) and Clinical ER triage (PulseTriage).`
* **Category / Track:**  
  `Skeleton Crew`
* **Built With (Tags):**  
  `kiro`, `python`, `ears-specs`, `model-context-protocol`, `sqlite`, `property-based-testing`, `kiro-crew`, `fastapi-html5`
* **Open-Source License:**  
  `MIT License` (`LICENSE` at repository root)

---

## 2. Full Devpost Project Description (Copy-Paste Markdown)

### Inspiration
AI coding agents and LLM-backed applications routinely suffer from **prompt drift and verification vacuums**: business rules buried inside long system prompts get forgotten under pressure, leading to silent financial overdrafts or dangerous clinical dosage mistakes. We wanted to prove that **Kiro's Spec-Driven Development (SDD)** paradigm isn't just a build-time IDE workflow—it can serve as a **reusable, hot-swappable runtime skeleton** that compiles formal `.kiro/specs/domains/*.md` EARS clauses into sub-5ms deterministic guardrails.

### What It Does
**`BoneCore-SDD`** is a lean, 100% domain-agnostic architectural skeleton (`src/skeleton_core/`) that powers **two radically distinct, mission-critical applications simultaneously** without changing a single line of core engine code:

1. **🏦 App 1 — `AegisLedger` (FinTech Atomic Settlement & Fraud Guard):**  
   Compiled from `.kiro/specs/domains/fintech_ledger.md`. Enforces `$50,000` single-wire velocity caps (`FIN-E01`), strict double-entry balance conservation (`FIN-E02`), and zero-overdraft / idempotent replay interception (`FIN-IF01`).
2. **🏥 App 2 — `PulseTriage` (Clinical ER Acuity & Medication Safety Verifier):**  
   Compiled from `.kiro/specs/domains/clinical_triage.md`. Computes deterministic Emergency Severity Index (`ESI 1–5`, `CLIN-E01`), enforces atomic ICU bed capacity locks (`CLIN-E02`), and vetoes lethal mg/kg overdoses and allergy cross-reactions (`CLIN-IF01`).

Both applications execute through one shared Dual-Brain runtime:
* **System-1 Deterministic Guard (`system1_guard.py`):** Thread-safe, `< 5ms` invariant enforcement and replay protection.
* **System-2 Kiro Crew (`system2_crew.py`):** Traceable `@planner` $\rightarrow$ `@builder` $\rightarrow$ `@verifier` orchestration loaded from `.kiro/agents/`.
* **SQLite WAL SHA-256 Audit Store (`wal_audit_store.py`):** Tamper-evident cryptographic hash chain across every approved and vetoed operation.
* **Model Context Protocol Server (`mcp_server.py`):** JSON-RPC 2.0 MCP tools (`swap_domain_pack`, `evaluate_payload`, `verify_invariants`, `audit_chain_status`) configured in `.kiro/mcp.json`.

### How We Built It with Kiro
* **EARS Specifications (`.kiro/specs/`):** Core invariants in `requirements.md` plus hot-swappable domain spec packs in `.kiro/specs/domains/`.
* **Always-On Steering (`.kiro/steering/`):** `skeleton-decoupling.md` forbids `src/skeleton_core/` from importing `src/apps/`.
* **Deterministic Agent Hooks (`.kiro/hooks/`):** `post-save-guard.json` triggers `scripts/verify_invariants.py` on every save to check Python AST validity and zero domain leakage in `< 15ms`.
* **Property-Based Testing (`tests/property_tests/test_invariants.py`):** 600+ randomized fuzzing runs verifying canonical roundtrip serialization, EARS normalization idempotence, FinTech balance conservation, Clinical ICU/dosage safety, and SHA-256 tamper detection.

### Startup Potential (Best Startup Track)
Regulated industries (FinTech, Healthcare, Defense) cannot deploy autonomous AI agents without deterministic compliance guarantees. `BoneCore-SDD` turns natural-language regulatory/EARS policies into an auditable, drop-in **Spec-Driven Agentic Guardrail SaaS** with cryptographic proof of compliance.

---

## 3. Exact 2m45s Video Recording Script (Strictly < 180s!)

### Preparation Before Recording
1. Start the Split-Screen Dashboard:
   ```bash
   cd /Users/riswansaheed/Development/competitions/kiroween
   python3 -m src.web.server --port 8090
   ```
2. Open `http://127.0.0.1:8090` in your browser alongside **Kiro IDE** (showing `.kiro/` expanded in the sidebar).

### Recording Cue Sheet (Target: `2m 40s`)
* **0:00 – 0:15 (The Hook):** Show `http://127.0.0.1:8090` split-screen. Click **⚡ Hot-Swap Spec Pack** to demonstrate `< 5ms` switching between `fintech_ledger.md` and `clinical_triage.md` on one shared engine.
* **0:15 – 0:55 (Dual-App Live Proof):**
  * Left pane (`AegisLedger`): Click **Valid $12,500 Wire**, then **Trigger $85,000 Velocity Veto**, then **Trigger Double-Spend Replay**. Point out `CONSERVATION: INTACT`.
  * Right pane (`PulseTriage`): Click **Admit ESI-1 Critical + Epi**, then **Veto Lethal Morphine Dose**, then **Veto Penicillin Cross-Allergy**. Point out the live SHA-256 WAL Audit Ledger updating at the bottom.
* **0:55 – 1:35 (Kiro IDE Deep Dive):** Switch to Kiro IDE. Show `.kiro/specs/domains/{fintech_ledger,clinical_triage}.md`, `.kiro/steering/skeleton-decoupling.md`, `.kiro/hooks/post-save-guard.json`, `.kiro/mcp.json`, and `.kiro/agents/{planner,builder,verifier}.json`.
* **1:35 – 2:10 (Engineering Rigor in Terminal):** Run:
  ```bash
  python3 scripts/verify_invariants.py
  python3 -m unittest discover -s tests -v
  python3 -m src.skeleton_core.mcp_server --self-test
  python3 scripts/audit_kiroween_compliance.py --repo .
  ```
* **2:10 – 2:40 (Architecture & Startup Close):** Show the `100 / 100` compliance score, mention the B2B SaaS compliance pitch (`AegisLedger` + `PulseTriage`), MIT License, and GitHub repo URL.
* **Final Check Before YouTube Upload:**
  ```bash
  python3 scripts/verify_video_and_metadata.py --video /path/to/demo.mp4 --url https://youtu.be/YOUR_ID --repo https://github.com/YOUR_USER/kiroween
  ```
