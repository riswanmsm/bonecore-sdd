# 🎃 Kiroween

> **Kiroween 2026 Submission** | **Track:** Frankenstein  
> **Theme:** Stitching incompatible or divergent technologies together into a unified, high-leverage application.  
> **Built With:** Kiro IDE, EARS Specs, Steering Docs, Agent Hooks, MCP, Kiro Crew  

---

## 📖 Master Project Book (Kiro University + Hackathon Manual)
The complete textbook covering the 7 Kiro University lessons and Kiroween winning execution strategy is available in:
👉 **[PROJECT_BOOK.md](PROJECT_BOOK.md)**

---

## 🎬 Demo Video & Live Links
* **YouTube Demo (Strictly < 3 min):** `[INSERT YOUTUBE LINK HERE]`
* **Devpost Project Submission:** `[INSERT DEVPOST LINK HERE]`
* **Live Deployment / Web Sandbox:** `[INSERT DEMO LINK HERE]`

---

## 🏗️ Architectural Overview & The Kiro Ecosystem

```text
kiroween/
├── .kiro/
│   ├── specs/                  # Lesson 1: EARS Requirements, Design & Tasks
│   ├── steering/               # Lesson 2: Standing Operational Invariants
│   ├── hooks/                  # Lesson 3: Deterministic Pre/Post Hooks
│   ├── mcp.json                # Lesson 6: Model Context Protocol Tool Server
│   └── agents/                 # Lesson 7: Kiro Crew Multi-Agent Seat Roles
├── src/                        # Core Application Source Code
├── tests/property_tests/       # Lesson 4: Hypothesis Invariant Fuzzing
└── scripts/                    # Guardrails & Verification Automation
```

---

## ⚡ Quick Start & Verification

```bash
# 1. Run Property-Based Tests
pytest tests/property_tests/ -v

# 2. Run the Kiroween Compliance & Rubric Auditor
python3 /Users/riswansaheed/Development/competitions/.agents/skills/kiroween-hackathon/scripts/audit_kiroween_compliance.py --repo .
```
