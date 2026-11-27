# 📖 The Kiro Master Project Book: From Kiro University to Winning Kiroween 2026

> **Author:** riswanmsm / Antigravity Engineering  
> **Target Event:** Kiroween 2026 ($100,000 Cash Prize Pool, Kiro & AWS)  
> **Last Updated:** November 2026  
> **Standard:** Agent-Agnostic, Spec-Driven Development (SDD), Dual-Brain Architecture (System-1 + System-2)

---

# Table of Contents

- [Preface: The Spec-Driven Revolution](#preface-the-spec-driven-revolution)
- [PART I: THE KIRO UNIVERSITY CURRICULUM](#part-i-the-kiro-university-curriculum)
  - [Chapter 1: The Paradigm Shift – Vibe Coding vs. Spec-Driven Development (SDD)](#chapter-1-the-paradigm-shift--vibe-coding-vs-spec-driven-development-sdd)
  - [Chapter 2: Lesson 1 – Spec-Driven Development with EARS Grammar](#chapter-2-lesson-1--spec-driven-development-with-ears-grammar)
  - [Chapter 3: Lesson 2 – Steering Documents & Standing Invariants](#chapter-3-lesson-2--steering-documents--standing-invariants)
  - [Chapter 4: Lesson 3 – Agent Hooks & Event-Driven Deterministic Interception](#chapter-4-lesson-3--agent-hooks--event-driven-deterministic-interception)
  - [Chapter 5: Lesson 4 – Property-Based Testing in Kiro IDE](#chapter-5-lesson-4--property-based-testing-in-kiro-ide)
  - [Chapter 6: Lesson 5 & Bonus 2 – Kiro Powers & Reusable Packaging](#chapter-6-lesson-5--bonus-2--kiro-powers--reusable-packaging)
  - [Chapter 7: Lesson 6 – Model Context Protocol (MCP) in Kiro](#chapter-7-lesson-6--model-context-protocol-mcp-in-kiro)
  - [Chapter 8: Lesson 7 & Bonus 1 – Custom Agents, Kiro Crew & Cloud Sync](#chapter-8-lesson-7--bonus-1--custom-agents-kiro-crew--cloud-sync)
- [PART II: THE KIROWEEEN HACKATHON BLUEPRINT ($100K)](#part-ii-the-kiroweeen-hackathon-blueprint-100k)
  - [Chapter 9: Competition Rules, Deadlines & Disqualification Guardrails](#chapter-9-competition-rules-deadlines--disqualification-guardrails)
  - [Chapter 10: The Winning DNA – Deconstructing Past Champions](#chapter-10-the-winning-dna--deconstructing-past-champions)
  - [Chapter 11: The Four Spooky Tracks & Tactical Playbooks](#chapter-11-the-four-spooky-tracks--tactical-playbooks)
  - [Chapter 12: Dual-Brain System Architecture (System-1 + System-2)](#chapter-12-dual-brain-system-architecture-system-1--system-2)
  - [Chapter 13: The Video Demo Formula (Strictly < 3 Minutes)](#chapter-13-the-video-demo-formula-strictly--3-minutes)
  - [Chapter 14: Automated Guardrails & Pre-Flight Submission Runbook](#chapter-14-automated-guardrails--pre-flight-submission-runbook)

---

# Preface: The Spec-Driven Revolution

In early 2024, software engineering experienced the initial wave of AI coding assistants: autocomplete on steroids, conversational chat sidebars, and "vibe coding". By late 2026, the limits of pure vibe coding have become glaringly apparent:
* **Context Rot & Drift:** As conversation length grows, language models hallucinate deprecated APIs, alter schema definitions, and undo previously passing tests.
* **Non-Deterministic Churn:** Asking an LLM to "build me an app" generates a non-repeatable mixture of code with missing edge cases.
* **The Verification Vacuum:** Without formal constraints, code that *looks* right frequently fails under concurrency, network failure, or edge data.

**The Kiro approach solves this with Spec-Driven Development (SDD):**  
Before generating a single line of application logic, the developer and agent collaborate on structured specifications, strict steering documents, deterministic hooks, and property-based test suites. The code is then generated *to satisfy the specification*, rather than synthesized from thin air.

---

# PART I: THE KIRO UNIVERSITY CURRICULUM

---

## Chapter 1: The Paradigm Shift – Vibe Coding vs. Spec-Driven Development (SDD)

### 1.1 The Anatomy of the `.kiro/` Directory
The fundamental unit of project control in Kiro is the root `/.kiro` folder. It serves as the single source of truth for all autonomous agent operations:

```text
my-project/
├── .kiro/
│   ├── specs/                  # Requirements, design documents, and task lists
│   │   ├── requirements.md     # Formal EARS requirements syntax
│   │   ├── design.md           # Structural architecture & component diagrams
│   │   └── tasks.md            # Hierarchical implementation checklist
│   ├── steering/               # Standing instructions & coding conventions
│   │   └── project-rules.md    # Always-injected guidelines
│   ├── hooks/                  # Event-driven shell & lint actions
│   │   └── post-save-lint.json # Fires on file save/tool call
│   ├── mcp.json                # Model Context Protocol server configuration
│   └── agents/                 # Custom multi-agent persona definitions
│       └── planner.json
```

### 1.2 The Three Modes of Kiro
1. **Kiro IDE:** A modern VS Code-compatible editor equipped with native agent panels, diff inspectors, and property-test runners.
2. **Kiro CLI (`kiro`):** Headless terminal execution for continuous integration, autonomous refactoring loops, and remote container environments.
3. **Kiro Web & Cloud Sessions:** Cloud-hosted, persistent execution environments allowing multiple human and agent collaborators to sync state in real time.

---

## Chapter 2: Lesson 1 – Spec-Driven Development with EARS Grammar

Spec-Driven Development begins in `.kiro/specs/requirements.md`. Rather than writing informal user stories ("As a user, I want..."), Kiro standardizes on **EARS (Easy Approach to Requirements Syntax)**. Developed by Rolls-Royce systems engineers, EARS eliminates ambiguity by categorizing requirements into 5 rigid grammatical patterns:

### 2.1 The 5 EARS Clauses

| Pattern Type | Syntax Template | When to Use | Practical Example |
| :--- | :--- | :--- | :--- |
| **1. Ubiquitous** | `THE SYSTEM SHALL <action>` | Continual invariants active across all states | *THE SYSTEM SHALL store all ledger events with SHA-256 cryptographic hashes.* |
| **2. Event-Driven** | `WHEN <trigger>, THE SYSTEM SHALL <action>` | Immediate response to discrete events | *WHEN an order is submitted, THE SYSTEM SHALL acquire a row-level lock within 50ms.* |
| **3. State-Driven** | `WHILE <state>, THE SYSTEM SHALL <action>` | Actions active only during specific modes | *WHILE in offline mode, THE SYSTEM SHALL buffer outgoing mutations in local SQLite.* |
| **4. Optional Feature** | `WHERE <feature is included>, THE SYSTEM SHALL <action>`| Configurable or tenant-specific logic | *WHERE biometric hardware is available, THE SYSTEM SHALL prompt for WebAuthn authentication.* |
| **5. Unwanted Behavior**| `IF <error condition>, THEN THE SYSTEM SHALL <action>` | Error handling, race conditions, edge cases | *IF a double-spend attempt is detected, THEN THE SYSTEM SHALL abort transaction and alert security.* |

### 2.2 The Spec Trio: `requirements.md`, `design.md`, `tasks.md`
1. **`requirements.md`:** The *what*. Exhaustive list of EARS statements with unique IDs (`U-01`, `E-01`, `S-01`).
2. **`design.md`:** The *how*. Mermaid diagrams, relational schemas (DDL), API contracts, and concurrency models.
3. **`tasks.md`:** The *sequence*. Checkable list of atomic implementation steps mapped 1:1 to requirements.

---

## Chapter 3: Lesson 2 – Steering Documents & Standing Invariants

While specs describe *what to build*, **Steering Documents** in `.kiro/steering/` tell agents *how to behave* across every conversation turn without polluting prompt context.

### 3.1 YAML Frontmatter & Inclusion Rules
Every steering document must start with YAML frontmatter specifying its inclusion trigger:

```markdown
---
inclusion: always
---

# Operational Steering Rules

1. Deterministic Gating: Never commit unvalidated JSON payloads to disk.
2. Error Handling: Always return explicit Result/Option wrappers; never raise raw exceptions across boundaries.
3. Formatting: Enforce 2-space indentation and strict TypeScript/Python typing.
```

* **`inclusion: always`:** Automatically injected into every agent prompt context. Use for universal standards (typing, styling, security invariants).
* **`inclusion: file_pattern: "**/*.sql"`:** Dynamically loaded only when the agent reads or modifies matching files. Perfect for SQL dialect rules or UI styling constraints.

---

## Chapter 4: Lesson 3 – Agent Hooks & Event-Driven Deterministic Interception

Agent Hooks in `.kiro/hooks/*.json` bridge the gap between AI generation and deterministic validation. They trigger automated shell commands or scripts at key moments in the agent lifecycle.

### 4.1 The Hook JSON Schema (`version: "v1"`)

```json
{
  "version": "v1",
  "name": "sub-15ms-ast-guard",
  "description": "Intercepts file saves to verify Python syntax and run fast invariants",
  "trigger": "PostFileSave",
  "matcher": "src/**/*.py",
  "action": {
    "type": "command",
    "command": "python3 scripts/verify_ast_and_types.py {file}"
  }
}
```

### 4.2 Supported Hook Triggers
1. **`PostFileSave`:** Fires immediately after an agent or developer writes a file. Ideal for automated formatters (`ruff`, `prettier`) and fast syntax checks.
2. **`PreToolCall`:** Intercepts an agent's attempt to run a tool (e.g., executing a command or writing a file) and can veto the action if arguments violate safety constraints.
3. **`PostToolCall`:** Audits tool execution results and appends deterministic diagnostics back into agent context.

---

## Chapter 5: Lesson 4 – Property-Based Testing in Kiro IDE

Standard unit tests verify that `f(x) == y` for a handful of hand-crafted examples. **Property-Based Testing (PBT)** verifies that mathematical properties hold true across hundreds or thousands of automatically generated, randomized inputs (fuzzing).

### 5.1 The Four Core Universal Properties

1. **Roundtrip / Invertibility:**  
   Encoding then decoding restores the exact original value:
   $$\text{deserialize}(\text{serialize}(x)) \equiv x$$
2. **Idempotence:**  
   Applying an operation multiple times produces the identical result as applying it once:
   $$f(f(x)) \equiv f(x)$$
3. **Invariant Preservation:**  
   A critical system condition remains true before and after state mutation (e.g., account balance conservation, no double allocation):
   $$\sum \text{balances}_{\text{after}} \equiv \sum \text{balances}_{\text{before}}$$
4. **Error Containment / Boundedness:**  
   Random or adversarial payloads never trigger unhandled panics or stack traces:
   $$\forall x \in \text{AdversarialInputs}, \; \text{status}(f(x)) \in \{\text{OK}, \text{REJECTED}\}$$

### 5.2 Example Hypothesis Invariant Suite

```python
from hypothesis import given, strategies as st
from src.protocol_engine import encode_packet, decode_packet

@given(st.binary(min_size=0, max_size=4096))
def test_packet_codec_roundtrip_invariant(payload):
    """Property: Any valid byte payload survives encode -> decode without bit loss."""
    packet = encode_packet(payload)
    decoded = decode_packet(packet)
    assert decoded == payload

@given(st.lists(st.integers(min_value=1, max_value=100), max_size=50))
def test_atomic_allocation_never_exceeds_capacity(allocations):
    """Property: Cumulative resource grants never exceed maximum pool capacity."""
    pool = ResourcePool(capacity=500)
    for req in allocations:
        pool.try_allocate(req)
    assert pool.used <= pool.capacity
```

---

## Chapter 6: Lesson 5 & Bonus 2 – Kiro Powers & Reusable Packaging

A **Kiro Power** is a self-contained, distributable bundle containing skills, MCP tool servers, agent definitions, and steering documents. It turns repeatable domain expertise into a plug-and-play package.

### 6.1 Power Directory Structure
```text
my-custom-power/
├── plugin.json                 # Power manifest & metadata
├── mcp.json                    # MCP tools exposed by the power
└── skills/
    └── domain-specialist/
        ├── SKILL.md            # Actionable prompt guide
        └── scripts/            # Helper automation
```

### 6.2 The `plugin.json` Manifest
```json
{
  "name": "kiroween-guardrail-power",
  "version": "1.0.0",
  "description": "Deterministic System-1 guardrails & property testing harness for Kiro",
  "author": "riswanmsm",
  "capabilities": ["mcp", "skills", "hooks"]
}
```

---

## Chapter 7: Lesson 6 – Model Context Protocol (MCP) in Kiro

The **Model Context Protocol (MCP)**, open-sourced by Anthropic and natively integrated into Kiro, is the universal standard for connecting AI agents to data sources and execution tools via JSON-RPC.

### 7.1 Registering MCP Servers in `.kiro/mcp.json`
```json
{
  "mcpServers": {
    "sqlite-ledger": {
      "command": "python3",
      "args": ["-m", "src.mcp_sqlite_service"],
      "env": {
        "DB_PATH": "workspace/app.db"
      }
    },
    "hardware-bridge": {
      "command": "node",
      "args": ["dist/mcp_hardware_bridge.js"]
    }
  }
}
```

### 7.2 MCP Architecture: Three Fundamental Primitives
1. **Tools:** Executable functions callable by the model (e.g., `execute_sql`, `send_terminal_command`).
2. **Resources:** Read-only data endpoints queryable by URI (e.g., `sqlite://tables/reservations/schema`).
3. **Prompts:** Reusable prompt templates parameterizable by the developer.

---

## Chapter 8: Lesson 7 & Bonus 1 – Custom Agents, Kiro Crew & Cloud Sync

Rather than forcing a single model to act as coder, tester, architect, and reviewer simultaneously, **Kiro Crew** enables multi-agent seat specialization.

### 8.1 The Three Essential Seats

```mermaid
flowchart LR
    Operator([Human Operator]) --> Planner["@planner<br/>(System-2 Architect)"]
    Planner --> Builder["@builder<br/>(Implementation Engine)"]
    Builder --> Verifier["@verifier<br/>(System-1 Gatekeeper)"]
    Verifier -- Pass --> Production([Verified Artifact])
    Verifier -- Fail (Drift Detected) --> Builder
```

1. **`@planner` (System-2):** Decomposes human briefs into EARS requirements, relational DDL, and API contracts. **Never** writes implementation code.
2. **`@builder`:** Implements atomic functions and UI components to satisfy the planner's checklist.
3. **`@verifier` (System-1):** Executes property tests, checks AST linting, and inspects schemas. Vetoes any build that fails invariants.

---

# PART II: THE KIROWEEEN HACKATHON BLUEPRINT ($100K)

---

## Chapter 9: Competition Rules, Deadlines & Disqualification Guardrails

### 9.1 Vital Event Parameters
* **Host & Platform:** Kiro & AWS on Devpost ([kiroween.devpost.com](https://kiroween.devpost.com/))
* **Total Cash Prize Pool:** **$100,000 USD**
* **Official Window:** **October 30, 2026 (1:00 PM PDT)** to **December 4, 2026 (2:00 PM PST)**
* **Free Kiro Pro Credits Cutoff:** **December 1, 2026 (12:00 PM PT)**
* **Winners Announced:** **February 3, 2027**

### 9.2 The Non-Negotiable Disqualification Rules
1. **Brand-New Repository:** Initial commit MUST be after October 30, 2026 at 1:00 PM PDT.
2. **Root `/.kiro` Directory:** Must be present, committed to Git, and NOT in `.gitignore`.
3. **Open-Source License:** Must include a valid OSI license file (MIT, Apache 2.0).
4. **Video Length Limit:** Video demo must be public on YouTube and strictly **under 3 minutes (<= 180s)**.
5. **Functioning Proof:** Video must display the application functioning on its target platform.

---

## Chapter 10: The Winning DNA – Deconstructing Past Champions

| Winning Project | Category / Prize | Key Innovation | Why the Judges Picked It |
| :--- | :--- | :--- | :--- |
| **InteractionKit** | 🥇 **1st Place Overall ($30k)** | MediaPipe + Kiro SDK for gesture apps | Solved real AI hallucination problems for developers; visual demo was instantly engaging. |
| **Splat-n-Treat** | 🚀 **Best Startup ($10k)** | 3D Gaussian Splatting browser CMS | Immediate commercial SaaS utility; clean AWS Cognito + S3 integration. |
| **Impulse Kit** | 💀 **Best Skeleton Crew** | Neurological Go/No-Go state machine | Demonstrated true decoupling: one core engine powered 3 distinct minigames. |
| **ELIZA EXHUMED** | 🧟 **Best Resurrection** | Dual-mode 1966 chatbot vs possessed LLM | Thematic storytelling backed by strict Rogerian steering constraints. |
| **Symphony.js** | 🧪 **Best Frankenstein** | Code AST parser stitched to audio synth | Bizarre yet functional mashup of two conflicting domains (syntax trees + music). |

### The 5 Golden Rules of Hackathon Selection:
1. **The 15-Second Hook:** Show the working app in the first 15 seconds of the demo video.
2. **Developer Tool + Visual Showcase:** Build a developer framework or engine, but ship two polished demo apps on top.
3. **Deep `.kiro` Evidence:** Ensure judges find full EARS specs, steering docs, and hooks in your repo.
4. **Theme Resonance:** Name your architecture to match the Halloween theme with technical elegance.
5. **Bonus Stacking:** Optimize for both a main track ($5,000) and the Best Kiro Crew / Startup bonus ($10,000).

---

## Chapter 11: The Four Spooky Tracks & Our Locked Skeleton Crew Playbook

### 11.1 💀 Track 1: Skeleton Crew (OUR LOCKED CHAMPION TRACK — $5,000 + $10k Startup + $1k Kiro Crew)
* **Official Mandate:** Build a lean, flexible code template/foundation and demonstrate it powering **two distinct applications**.
* **Our Winning System (`BoneCore-SDD`):** A 100% domain-agnostic **Spec-Driven Dual-Brain Skeleton Engine** (`src/skeleton_core/`) that compiles `.kiro/specs/domains/*.md` EARS clauses at runtime into `< 5ms` System-1 deterministic guardrails and System-2 Kiro Crew workflows, powering **two radically different mission-critical apps** side-by-side:
  1. **App 1 — `AegisLedger` (FinTech Atomic Settlement & Fraud Guard):** Double-entry balance conservation (`sum(before) == sum(after)`), idempotent replay veto, and `$50,000` velocity guard.
  2. **App 2 — `PulseTriage` (Clinical ER Acuity & Medication Safety Verifier):** ESI (1–5) vitals triage, atomic ICU bed allocation lock, and lethal drug contraindication/dosage veto.
* **Strict Decoupling Invariant:** `src/skeleton_core/` contains **zero imports** from `src/apps/`, enforced on every file save via `.kiro/hooks/post-save-guard.json`.

### 11.2 🧪 Track 2: Frankenstein
* **Goal:** Stitch together technologies that don't usually work together.
* **Winning Formula:** Modern Multimodal AI Agent + Archaic Legacy Protocol (e.g., Telnet, Modbus, ANSI terminals).

### 11.3 🧟 Track 3: Resurrection
* **Goal:** Bring an obsolete or dead technology back to life.
* **Winning Formula:** Revive HyperCard, Gopher, BBS, or Winamp by infusing it with autonomous Kiro MCP agents.

### 11.4 🎭 Track 4: Costume Contest
* **Goal:** Deliver an application with an unforgettable, haunting UI/UX.
* **Winning Formula:** Deep dark-mode aesthetic with interactive canvas shaders, particle effects, and audio-reactive elements.

---

## Chapter 12: Dual-Brain + Dual-App System Architecture (`BoneCore-SDD`)

```text
[ .kiro/specs/domains/fintech_ledger.md ]      [ .kiro/specs/domains/clinical_triage.md ]
                   │                                                │
                   └──────────────────────┬─────────────────────────┘
                                          ▼
┌──────────────────────────────────────────────────────────────────────────┐
│  SYSTEM-1: DETERMINISTIC GUARD ENGINE (src/skeleton_core/system1_guard)  │
│  • Runtime EARS Clause Compilation (< 5ms)                               │
│  • Conservation, Idempotence & Capacity Lock Verification                │
│  • Zero-Domain-Leakage Pre-Execution Interception                        │
└────────────────────────────────────┬─────────────────────────────────────┘
                                     │ Verified State Payload
                                     ▼
┌──────────────────────────────────────────────────────────────────────────┐
│  SYSTEM-2: DEEP AGENTIC REASONING (src/skeleton_core/system2_crew)       │
│  • @planner: Formulates EARS Task Blueprints                             │
│  • @builder: Synthesizes Atomic Domain Adapters                          │
│  • @verifier: Audits Hypothesis Property Checklists                      │
└────────────────────────────────────┬─────────────────────────────────────┘
                                     │
                   ┌─────────────────┴─────────────────┐
                   ▼                                   ▼
┌─────────────────────────────────────┐ ┌─────────────────────────────────────┐
│ APP 1: AegisLedger (FinTech)        │ │ APP 2: PulseTriage (Clinical ER)    │
│ • Double-entry atomic wire ledger   │ │ • ESI 1-5 vitals acuity classifier  │
│ • Overdraft & replay fraud veto     │ │ • Dosage & allergy safety veto      │
└─────────────────────────────────────┘ └─────────────────────────────────────┘
```

---

## Chapter 13: The Video Demo Formula (Strictly < 3 Minutes)

The demo video is the single most critical asset of your submission. Judges watch dozens of videos; their evaluation is heavily influenced by the first 60 seconds.

### The 2-Minute 45-Second Master Storyboard (Skeleton Crew Split-Screen):

| Timestamp | Screen Display | Voiceover Focus |
| :---: | :--- | :--- |
| **0:00 – 0:15** | Split-screen UI showing `BoneCore` hot-swapping between `AegisLedger` (FinTech) and `PulseTriage` (Clinical ER) in `< 10ms` | The "Hook": One Spec-Driven Skeleton Engine powering two high-stakes worlds with zero code duplication. |
| **0:15 – 0:55** | Live walkthrough of App 1 (`AegisLedger`) blocking a double-spend overdraft & App 2 (`PulseTriage`) blocking a lethal drug dosage | Prove that both distinct applications run on the exact same `src/skeleton_core/` runtime compiled from `.kiro/specs/domains/*.md`. |
| **0:55 – 1:30** | Split screen: Application running alongside Kiro IDE | Demonstrate Kiro in action: EARS domain specs, steering decoupling rules, MCP server, and `PostFileSave` agent hooks executing. |
| **1:30 – 2:05** | Terminal running Hypothesis Property-Based Tests & 100/100 Compliance Audit | Prove engineering rigor: show Hypothesis fuzzing tests + zero-domain-leakage AST guard passing in sub-seconds. |
| **2:05 – 2:35** | Architectural diagram & B2B SaaS Startup positioning | Explain why `BoneCore-SDD` is a venture-scale Spec-Driven Agent Runtime (targeting the $10,000 Best Startup Prize). |
| **2:35 – 2:45** | GitHub repository URL, MIT license, and sign-off | Reiterate the open-source release and close cleanly before `2:50`. |

---

## Chapter 14: Automated Guardrails & Pre-Flight Submission Runbook

Before submitting to Devpost, run the automated auditor:

```bash
python3 /Users/riswansaheed/Development/competitions/.agents/skills/kiroween-hackathon/scripts/audit_kiroween_compliance.py --repo .
```

### Pre-Flight Checklist:
- [x] First Git commit timestamp is verified $\ge$ **October 30, 2026 at 1:00 PM PDT**.
- [x] Root `/.kiro` exists and is NOT listed in `.gitignore`.
- [x] `STATE.json` exists at root for cross-model session continuity.
- [x] `.kiro/specs/requirements.md` and `.kiro/specs/domains/{fintech_ledger,clinical_triage}.md` contain formal `WHEN ... THE SYSTEM SHALL` clauses.
- [x] `.kiro/steering/` contains steering docs with `inclusion: always` frontmatter + Skeleton Crew decoupling invariant.
- [x] `.kiro/hooks/` contains valid `PostFileSave` JSON hook configurations running `scripts/verify_invariants.py`.
- [x] `.kiro/mcp.json` registers the active `bonecore-skeleton-mcp` server.
- [x] `.kiro/agents/` defines specialized Kiro Crew agent personas (`@planner`, `@builder`, `@verifier`).
- [x] Property-based test suite in `tests/property_tests/` passes without errors.
- [x] Root `LICENSE` file (MIT) is committed.
- [ ] Demo video duration is verified strictly between **30s and 180s (3:00 max)**.
- [ ] Devpost submission submitted before **December 4, 2026 at 2:00 PM PST**.
