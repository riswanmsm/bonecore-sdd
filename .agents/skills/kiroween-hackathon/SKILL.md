---
name: kiroween-hackathon
description: >-
  Complete end-to-end engineering, multi-agent orchestration, guardrails, and submission runbook
  for the Kiroween AI Hackathon (Oct 30 - Dec 4, 2026; $100,000 cash prize pool, hosted by Kiro & AWS on Devpost).
  Use this skill whenever designing, building, orchestrating, auditing, or submitting a project for Kiroween,
  configuring root /.kiro artifacts (EARS specs, steering, agent hooks, MCP, Kiro Crew), executing property-based
  tests, enforcing deterministic guardrails, or verifying sub-3-minute video demos.
---

# 🎃 Kiroween 2026 Master Hackathon Skill & Guardrail Engine

This skill provides an agent-agnostic, complete engineering playbook, automated compliance auditor, scaffolding tools, and project book for **Kiroween 2026** (Oct 30 – Dec 4, 2026; **$100,000 USD** total cash prize pool hosted by Kiro & AWS on Devpost).

---

## 1. Quick-Start Helper Scripts & Accessible Guardrails

Any model or agent operating in this workspace can execute these deterministic scripts:

1. **Run the Automated Compliance & Rubric Auditor (100-Point Inspection):**
   ```bash
   python3 /Users/riswansaheed/Development/competitions/.agents/skills/kiroween-hackathon/scripts/audit_kiroween_compliance.py --repo /path/to/project
   ```
2. **Scaffold a 100% Compliant Kiroween Repository with Full `.kiro/` Architecture:**
   ```bash
   python3 /Users/riswansaheed/Development/competitions/.agents/skills/kiroween-hackathon/scripts/scaffold_kiroween_project.py --name phantom-protocol --track frankenstein --target /path/to/project
   ```
3. **Audit Demo Video Duration (<= 180s) & Devpost Metadata:**
   ```bash
   python3 /Users/riswansaheed/Development/competitions/.agents/skills/kiroween-hackathon/scripts/verify_video_and_metadata.py --video /path/to/demo.mp4 --url https://youtu.be/xyz
   ```
4. **Read the Complete 14-Chapter Project Book:**
   ```bash
   cat /Users/riswansaheed/Development/competitions/.agents/skills/kiroween-hackathon/references/PROJECT_BOOK.md
   ```

---

## 2. Competition Vital Signs & Timeline

| Dimension | Specification | Critical Operational Rule |
| :--- | :--- | :--- |
| **Official Devpost Hub** | [kiroween.devpost.com](https://kiroween.devpost.com/) | Official submission portal |
| **Submission Window** | **Oct 30, 2026 (1:00 PM PDT) – Dec 4, 2026 (2:00 PM PST)** | Hard deadline; no extensions |
| **Credit Cutoff** | **Dec 1, 2026 (12:00 PM PT)** | Deadline to request free Kiro Pro credits |
| **Prize Pool** | **$100,000 in cash** | 1st: $30k, 2nd: $20k, 3rd: $10k; Tracks: $5k each; Best Startup: $10k |
| **Team Size** | **Solo or teams up to 3** | One designated representative submits on behalf of team |
| **Judging Period** | **Jan 11, 2027 – Jan 22, 2027** | Winners announced **Feb 3, 2027** |

---

## 3. The 5 Non-Negotiable Disqualification Safeguards

> [!CAUTION]
> 1. **Commit Timestamp Boundary:** The repository's first git commit **MUST be on or after October 30, 2026 at 1:00 PM PDT**. Pre-existing projects are strictly disqualified.
> 2. **Root `/.kiro` Inclusion:** The repository root **MUST** contain the `/.kiro` directory (specs, steering, hooks, mcp.json, agents). It must **NEVER** be listed in `.gitignore`.
> 3. **Open-Source License:** A recognized open-source license (MIT, Apache 2.0, BSD) must exist at the repository root.
> 4. **Strict Sub-3-Minute Video Limit:** Video demo must be public on YouTube and strictly $\le$ **180 seconds (3:00)**. Judges stop watching after 3:00.
> 5. **Functioning Proof:** The video demo must display the software functioning on its intended platform/device (not static slides).

---

## 4. The 4 Thematic Tracks & Strategic Selection

Every submission must declare one primary category track ($5,000 prize each):

1. **🧪 Frankenstein Track (Stitching Divergent Technologies):**
   * *Mandate:* Stitch together a chimera of incompatible technologies into a powerful, unified tool.
   * *Recommended Strategy:* Bridge retro terminal/industrial protocols (ANSI/Telnet/SCADA) with modern multimodal Kiro MCP agents.
2. **💀 Skeleton Crew Track (Reusable Architectural Foundations):**
   * *Mandate:* Build a lean, flexible code template and demonstrate it powering two distinct applications.
   * *Recommended Strategy:* Build a dual-brain (System-1 + System-2) blueprint engine powering both a financial ledger and a clinical triage app.
3. **🧟 Resurrection Track (Reviving Dead or Obsolete Tech):**
   * *Mandate:* Bring dead or abandoned technology back to life with modern innovations.
   * *Recommended Strategy:* Revive HyperCard, Gopher, or BBS protocols with autonomous AI agent hooks.
4. **🎭 Costume Contest Track (Haunting & Polished UI/UX):**
   * *Mandate:* Build an app featuring an unforgettable, highly polished, spooky user interface.
   * *Recommended Strategy:* Dark-mode reactive canvas shaders, audio-reactive telemetry, and sleek styling.

---

## 5. Agent-Agnostic Seat Mandates (System-1 + System-2)

When coordinating multi-agent builds (Kiro Crew / Antigravity / Claude), assign these generic standing mandates to prevent prompt drift:

### Mandate 1: `@planner` (System-2 Blueprint Architect)
* **Goal:** Synthesizes human stage requests into formal EARS specifications, relational schemas (DDL), API contracts, and verification checklists.
* **Invariant:** Never writes implementation code directly. Always produces `.kiro/specs/requirements.md` and `.kiro/specs/design.md`.

### Mandate 2: `@builder` (Full-Stack Implementation Engine)
* **Goal:** Implements atomic functions, schemas, and UI components that satisfy `@planner`'s EARS checklist.
* **Invariant:** Adheres strictly to typing, formats code via pre-commit standards, and never mutates `.kiro/specs/` without planner authorization.

### Mandate 3: `@verifier` (System-1 Deterministic Gatekeeper)
* **Goal:** Executes property-based tests (Hypothesis), AST linting, and race condition stress tests prior to git commits.
* **Invariant:** Vetoes and rolls back any pull request with failing invariants or drift.

---

## 6. Progressive Disclosure Documentation Directory

Read these files for exhaustive guidance during specific project phases:

* **[Master Project Book (14 Chapters)](./references/PROJECT_BOOK.md):** Complete textbook covering the Kiro University curriculum (Lessons 1–7) through the Kiroween hackathon execution playbook.
* **[Compliance Auditor Script](./scripts/audit_kiroween_compliance.py):** Automated 100-point rubric inspection tool.
* **[Project Scaffolder Script](./scripts/scaffold_kiroween_project.py):** Automated repository initialization tool.
* **[Video & Metadata Validator](./scripts/verify_video_and_metadata.py):** Demo duration and Devpost form auditor.
* **[Example Specifications & Templates](./examples/):** Ready-to-copy EARS specs, steering docs, hooks, and MCP servers.
