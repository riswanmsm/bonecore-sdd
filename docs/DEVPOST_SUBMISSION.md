# 🎃 Kiroween 2026 — Devpost Submission & 2m30s Jump-Cut Video Runbook

> **Submission Deadline:** December 4, 2026 at 2:00 PM PST (`22:00 UTC`)  
> **Primary Track:** 💀 **Skeleton Crew ($5,000)**  
> **Stacked Eligible Prizes:** 🏆 Overall Podium ($30k/$20k/$10k) · 🚀 Best Startup Project ($10,000) · 🤖 Best Kiro Crew App ($1,000) · 🎬 Best Demo ($1,000)

---

## 1. Ready-to-Paste Devpost Form Fields

* **Project Name (<= 60 chars):**  
  `BoneCore-SDD: Spec-Driven Dual-Brain Skeleton`
* **Tagline (<= 200 chars):**  
  `One zero-leakage Kiro EARS skeleton engine hot-swapping in <5ms to guard both FinTech wires (AegisLedger) and Clinical ER triage (PulseTriage)—guided by Spec-ter the Ghost.`
* **Category / Track:**  
  `Skeleton Crew`
* **Built With (Tags — Make Kiro Impossible to Miss):**  
  `Kiro`, `Python`, `HTML5`, `SQLite`, `Model Context Protocol (MCP)`, `EARS Specs`, `Property-Based Testing`, `Kiro Crew`
* **Open-Source License:**  
  `MIT License` (`LICENSE` at repository root)

---

## 2. Full Devpost Project Description (Passes the 30-Second Test)

### ⚡ In 30 Seconds: What, Who, Why
* **What it does:** **`BoneCore-SDD`** compiles Kiro `.kiro/specs/domains/*.md` EARS rules at runtime into `< 5ms` deterministic safety guardrails (`System-1`) and traceable multi-agent execution (`System-2`), enabling **one untouched core engine (`src/skeleton_core/`)** to hot-swap between **two live, mission-critical apps**—**AegisLedger** (FinTech settlement) and **PulseTriage** (Clinical ER safety)—guided interactively by **Spec-ter (`👻`)**, our witty ghost companion.
* **Who it is for:** AI engineers, regulated startups (FinTech & HealthTech), and open-source builders who need reliable guardrails without brittle prompt engineering.
* **Why it matters:** Before Kiro, specifications were passive markdown files forgotten as soon as coding started. With Kiro Specs, Steering, Hooks, MCP, and Kiro Crew, the `.kiro/` directory becomes a **living, tamper-evident runtime skeleton** that outlives the hackathon via our open-source domain pack generator (`scripts/create_domain_pack.py`) and 14-chapter `PROJECT_BOOK.md`.

### Inspiration
AI applications routinely suffer from prompt drift: critical safety constraints buried in long prompts silently fail under edge cases. We asked: *"What if Kiro's Spec-Driven Development didn't stop at build time—what if `.kiro/specs/` compiled directly into the runtime skeleton?"*

### What It Does (1 Core Skeleton $\rightarrow$ 2 Distinct Worlds)
1. **🏦 App 1 — `AegisLedger` (FinTech Atomic Settlement & Fraud Guard):**  
   Compiled from `.kiro/specs/domains/fintech_ledger.md`. Enforces `$50,000` single-wire velocity caps (`FIN-E01`), strict double-entry balance conservation (`FIN-E02`), and zero-overdraft / idempotent replay vetoes (`FIN-IF01`).
2. **🏥 App 2 — `PulseTriage` (Clinical ER Acuity & Medication Safety Verifier):**  
   Compiled from `.kiro/specs/domains/clinical_triage.md`. Computes deterministic Emergency Severity Index (`ESI 1–5`, `CLIN-E01`), locks atomic ICU bed capacity (`CLIN-E02`), and vetoes lethal `mg/kg` overdoses and allergy cross-reactions (`CLIN-IF01`).
3. **👻 Spec-ter Guiding Ghost UX:**  
   Scares first, then guides clearly—spotlighting the exact button to tap next (`Step 1/4` $\rightarrow$ `Step 4/4`), throwing humorous error quips when catching attacks (*"WHOA, Dr. Frankenstein! 40mg of morphine for a 65kg patient?!"*), and offering a 1-click **"👻 Scare Me"** chaos button.
4. **🔐 Cryptographic Proof & Zero-Dependency Longevity:**  
   Every approved and vetoed verdict is sealed into a SQLite WAL SHA-256 hash chain (`wal_audit_store.py`), and any developer can generate a brand-new 3rd domain spec pack in one command using `scripts/create_domain_pack.py`.

### How We Built It with Kiro (Every Pillar Used)
* **EARS Specs (`.kiro/specs/requirements.md` & `.kiro/specs/domains/*.md`):** Formal `WHEN`, `WHILE`, `WHERE`, and `IF...THEN` contracts compiled dynamically by `ears_compiler.py`.
* **Always-On Steering (`.kiro/steering/skeleton-decoupling.md`):** Enforces zero domain imports inside `src/skeleton_core/` (`U-02`).
* **Deterministic Agent Hooks (`.kiro/hooks/post-save-guard.json`):** Fires `scripts/verify_invariants.py` on file save to validate Python AST syntax, core decoupling, and zero leaked API keys.
* **Model Context Protocol (`.kiro/mcp.json`):** Exposes `swap_domain_pack`, `evaluate_payload`, `verify_invariants`, and `audit_chain_status` via JSON-RPC 2.0 (`src/skeleton_core/mcp_server.py`).
* **Kiro Crew Agents (`.kiro/agents/{planner,builder,verifier}.json`):** Produces structured `@planner` $\rightarrow$ `@builder` $\rightarrow$ `@verifier` traces on every request.
* **Property-Based Fuzzing (`tests/property_tests/test_invariants.py`):** 600+ randomized invariant trials verifying canonical roundtrip, EARS idempotence, FinTech balance conservation, Clinical safety, and WAL tamper detection.

### Startup Potential & Community Longevity
Regulated teams cannot ship autonomous AI agents without deterministic compliance. `BoneCore-SDD` turns EARS specifications into a drop-in **Spec-Driven Agentic Guardrail Runtime** (`Best Startup`) while giving the open-source community a zero-dependency starter kit (`create_domain_pack.py` + `PROJECT_BOOK.md`) that anyone can extend in minutes.

---

## 3. Sharp 5-Clip Jump-Cut Video Script (`2m 30s` Total — Strictly < 3:00!)

### Video Rules Checklist (From Creator Email)
- [x] **Start already logged in / app already running** (no boot wait, no typing).
- [x] **Working app in the first 10–15 seconds** (Spec-ter + live FinTech wire + Hot-Swap).
- [x] **Zero live typing** (click UI buttons + paste pre-copied single command).
- [x] **Record 5 short clips & jump-cut pauses** (`2m 30s` total; zero copyrighted music).
- [x] **On-screen text overlays** + **Kiro `.kiro/` specs, steering & hooks visible on screen**.

### Pre-Flight Setup Before Recording Clip 1
1. Launch dashboard in Terminal 1:
   ```bash
   cd /Users/riswansaheed/Development/competitions/kiroween && python3 -m src.web.server --port 8090
   ```
2. Open `http://127.0.0.1:8090` in Chrome (full screen, zoomed nicely) and open **Kiro IDE** on `/Users/riswansaheed/Development/competitions/kiroween` with `.kiro/` expanded in the file tree.
3. Copy this single verification command to your clipboard (so you **paste, never type live** in Clip 4):
   ```bash
   python3 scripts/verify_invariants.py && python3 -m unittest discover -s tests -v && python3 -m src.skeleton_core.mcp_server --self-test && python3 scripts/audit_kiroween_compliance.py --repo .
   ```

---

### Clip-by-Clip Storyboard (`2m 30s`)

* **Clip 1 (`0:00 – 0:15`) — Instant Hook & Spec-ter Ghost (Browser)**
  * **On-Screen Text:** `1 Core Skeleton → 2 Mission-Critical Apps (<5ms Hot-Swap)`
  * **Action:** Show `http://127.0.0.1:8090` already loaded. Point to **Spec-ter (`👻`)** spotlighting Step 1. Click **✅ Valid $12,500 Wire**. Watch Treasury Vault update and SHA-256 WAL block #1 appear.
  * **Voiceover:** *"AI prompts silently fail—so we compiled Kiro EARS specs into a live runtime skeleton. Meet Spec-ter, guiding one core engine across FinTech and Clinical ER."*

* **Clip 2 (`0:15 – 0:55`) — Scare + Laugh + Hot-Swap (Browser)**
  * **On-Screen Text:** `System-1 Deterministic Guard (<5ms) + Zero Code Change Hot-Swap`
  * **Action:** Follow the glowing `TAP NEXT 👉` buttons:
    1. Click **🛡️ Trigger $85,000 Velocity Veto** (Spec-ter laughs at Phantom Whale; `CONSERVATION: INTACT`).
    2. Click **⚡ Hot-Swap Spec Pack** (badge flips to `clinical_triage` in `< 5ms`).
    3. Click **☠️ Veto Lethal Morphine Dose** (Spec-ter stops Dr. Frankenstein via `CLIN-IF01`).
    4. Click **👻 Scare Me** once to show random attack interception + live SHA-256 WAL chain.

* **Clip 3 (`0:55 – 1:40`) — Make Kiro Impossible to Miss (Kiro IDE)**
  * **On-Screen Text:** `Inside /.kiro — Specs, Steering, Hooks, MCP & Kiro Crew`
  * **Action:** Jump-cut to **Kiro IDE** (already open). Click quickly through 4 files (3–5 seconds each):
    1. `.kiro/specs/domains/fintech_ledger.md` & `clinical_triage.md` (show the EARS clauses that drove Clip 2).
    2. `.kiro/steering/skeleton-decoupling.md` (show the zero-domain-leakage rule).
    3. `.kiro/hooks/post-save-guard.json` (show automatic `PostFileSave` AST/secret/decoupling hook).
    4. `.kiro/mcp.json` & `.kiro/agents/` (`@planner`, `@builder`, `@verifier`).

* **Clip 4 (`1:40 – 2:10`) — Zero-Typing Proof & Open-Source Longevity (Terminal)**
  * **On-Screen Text:** `600+ Property Fuzz Trials · MCP Self-Test · 100/100 Compliance`
  * **Action:** Jump-cut to Terminal. **Paste** the clipboard command (`Cmd+V`, Enter) — no typing! Highlight `Ran 9 tests ... OK`, `[MCP Self-Test PASS]`, and `TOTAL COMPLIANCE SCORE: 100 / 100`.
  * **Bonus 5s Mention:** Show `scripts/create_domain_pack.py --help` (already pasted or pre-run in terminal history) explaining anyone can generate a 3rd EARS domain pack in one command.

* **Clip 5 (`2:10 – 2:30`) — Close & Repo Link (Browser / Title Card)**
  * **On-Screen Text:** `BoneCore-SDD · MIT Open Source · github.com/<YOUR_USER>/bonecore-sdd`
  * **Voiceover:** *"One zero-leakage Kiro skeleton, two live high-stakes apps, cryptographic auditability, and an open-source generator built to outlive Kiroween. Thanks for watching!"*

---

## 4. Final Pre-Submit Commands

```bash
# Verify video length <= 180s and Devpost metadata before submitting
python3 /Users/riswansaheed/Development/competitions/kiroween/scripts/verify_video_and_metadata.py \
  --video /path/to/demo.mp4 \
  --url https://youtu.be/YOUR_VIDEO_ID \
  --repo https://github.com/YOUR_GITHUB_USERNAME/bonecore-sdd \
  --title "BoneCore-SDD: Spec-Driven Dual-Brain Skeleton" \
  --tagline "One zero-leakage Kiro EARS skeleton engine hot-swapping in <5ms to guard both FinTech wires (AegisLedger) and Clinical ER triage (PulseTriage)—guided by Spec-ter the Ghost."
```
