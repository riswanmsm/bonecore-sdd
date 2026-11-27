#!/usr/bin/env python3
"""
Kiroween Hackathon Compliance & Skeleton Crew Rubric Auditor (Deterministic Guardrail)
======================================================================================
Validates that a project repository complies with all official Kiroween 2026 rules,
enforces cross-model continuity (STATE.json), and provides a 100-point rubric breakdown
tailored for our Skeleton Crew (`BoneCore`) + Best Startup + Best Kiro Crew strategy.

Non-Negotiable Guardrails Verified:
1. First git commit timestamp >= 2026-10-30T13:00:00-07:00 (No pre-existing repos)
2. .kiro directory exists at repo root and is NOT in .gitignore
3. All core .kiro artifacts present and syntactically valid:
   - .kiro/specs/ (EARS syntax: WHEN... THE SYSTEM SHALL + Skeleton Crew domain packs)
   - .kiro/steering/ (YAML frontmatter inclusion: always + decoupling rules)
   - .kiro/hooks/ (Valid triggers: PostFileSave/PreToolCall)
   - .kiro/mcp.json (Configured MCP servers)
   - .kiro/agents/ (Custom Kiro Crew multi-agent definitions: planner, builder, verifier)
4. Open-source license present at root + STATE.json cross-model continuity file
5. Property-based tests exist (Hypothesis/invariant testing)
6. Skeleton Crew Zero-Leakage Invariant: src/skeleton_core/ must never import src/apps/

Usage:
  python3 audit_kiroween_compliance.py --repo /path/to/project
  python3 audit_kiroween_compliance.py --repo /path/to/project --json
"""

import os
import sys
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
import argparse

# Official Kiroween 2026 launch timestamp (Oct 30, 2026 13:00 PDT = 20:00 UTC)
OFFICIAL_START_UTC = datetime(2026, 10, 30, 20, 0, 0, tzinfo=timezone.utc)
OFFICIAL_DEADLINE_UTC = datetime(2026, 12, 4, 22, 0, 0, tzinfo=timezone.utc)


class KiroweenAuditor:
    def __init__(self, repo_dir: str):
        self.repo_path = Path(repo_dir).resolve()
        self.results = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "repo_dir": str(self.repo_path),
            "track": "skeleton-crew",
            "disqualification_risk": False,
            "disqualification_reasons": [],
            "scores": {
                "specs_ears": 0,       # Max 20
                "steering_docs": 0,    # Max 15
                "agent_hooks": 0,      # Max 15
                "mcp_integration": 0,  # Max 15
                "custom_agents": 0,    # Max 15
                "property_tests": 0,   # Max 10
                "repo_hygiene": 0,     # Max 10
            },
            "max_score": 100,
            "total_score": 0,
            "skeleton_crew_readiness": {
                "domain_spec_packs": 0,
                "core_decoupled": True,
                "dual_apps_detected": 0,
            },
            "checklist": {},
            "recommendations": []
        }

    def audit_all(self):
        if not self.repo_path.exists():
            self.results["disqualification_risk"] = True
            self.results["disqualification_reasons"].append(f"Directory does not exist: {self.repo_path}")
            return self.results

        self._check_git_history()
        self._check_gitignore()
        self._check_kiro_specs()
        self._check_kiro_steering()
        self._check_kiro_hooks()
        self._check_kiro_mcp()
        self._check_kiro_agents()
        self._check_property_tests()
        self._check_repo_hygiene()
        self._check_skeleton_crew_architecture()

        self.results["total_score"] = sum(self.results["scores"].values())
        return self.results

    def _check_git_history(self):
        git_dir = self.repo_path / ".git"
        if not git_dir.exists():
            self.results["checklist"]["git_initialized"] = {
                "status": "WARN",
                "details": "No .git directory found. Initialize git before committing to ensure commit dates are trackable."
            }
            return

        try:
            res = subprocess.run(
                ["git", "-C", str(self.repo_path), "log", "--reverse", "--pretty=format:%cI", "-n", "1"],
                capture_output=True, text=True, check=True
            )
            first_commit_str = res.stdout.strip()
            if first_commit_str:
                first_commit_dt = datetime.fromisoformat(first_commit_str)
                first_commit_utc = first_commit_dt.astimezone(timezone.utc)

                if first_commit_utc < OFFICIAL_START_UTC:
                    self.results["disqualification_risk"] = True
                    reason = (
                        f"First git commit ({first_commit_str}) is before the official hackathon start "
                        f"({OFFICIAL_START_UTC.isoformat()}). Submissions must be brand new!"
                    )
                    self.results["disqualification_reasons"].append(reason)
                    self.results["checklist"]["git_start_date"] = {"status": "FAIL", "details": reason}
                else:
                    self.results["checklist"]["git_start_date"] = {
                        "status": "PASS",
                        "details": f"First commit {first_commit_str} is after official launch."
                    }
        except Exception as e:
            self.results["checklist"]["git_start_date"] = {
                "status": "WARN",
                "details": f"Unable to parse git log: {e}"
            }

    def _check_gitignore(self):
        gitignore = self.repo_path / ".gitignore"
        kiro_dir = self.repo_path / ".kiro"

        if not kiro_dir.exists():
            self.results["disqualification_risk"] = True
            self.results["disqualification_reasons"].append("Missing required root '/.kiro' directory.")
            self.results["checklist"]["kiro_dir_exists"] = {"status": "FAIL", "details": "Root .kiro folder missing."}
        else:
            self.results["checklist"]["kiro_dir_exists"] = {"status": "PASS", "details": ".kiro folder present at root."}

        if gitignore.exists():
            content = gitignore.read_text(encoding="utf-8", errors="ignore")
            if re.search(r"^\s*\.?\/?\.kiro\/?\s*$", content, re.MULTILINE):
                self.results["disqualification_risk"] = True
                reason = ".kiro is listed in .gitignore! The .kiro directory MUST be committed to your public GitHub repo."
                self.results["disqualification_reasons"].append(reason)
                self.results["checklist"]["gitignore_safety"] = {"status": "FAIL", "details": reason}
            else:
                self.results["checklist"]["gitignore_safety"] = {"status": "PASS", "details": ".kiro is not ignored."}
        else:
            self.results["checklist"]["gitignore_safety"] = {"status": "WARN", "details": "No .gitignore found."}

    def _check_kiro_specs(self):
        specs_dir = self.repo_path / ".kiro" / "specs"
        pts = 0
        details = []

        req_file = specs_dir / "requirements.md"
        design_file = specs_dir / "design.md"
        tasks_file = specs_dir / "tasks.md"
        domains_dir = specs_dir / "domains"

        if req_file.exists():
            pts += 8
            content = req_file.read_text(encoding="utf-8", errors="ignore")
            ears_matches = re.findall(r"\bWHEN\b.+?\bTHE SYSTEM SHALL\b", content, re.IGNORECASE)
            if ears_matches:
                pts += 4
                details.append(f"requirements.md has {len(ears_matches)} formal EARS clauses")
            else:
                details.append("requirements.md present but missing formal EARS clauses (WHEN ... THE SYSTEM SHALL)")
                self.results["recommendations"].append("Add formal EARS requirements in .kiro/specs/requirements.md")
        else:
            details.append("Missing .kiro/specs/requirements.md")

        if design_file.exists():
            pts += 4
            details.append("design.md present")
        else:
            details.append("Missing .kiro/specs/design.md")

        if tasks_file.exists():
            pts += 4
            details.append("tasks.md present")
        else:
            details.append("Missing .kiro/specs/tasks.md")

        if domains_dir.exists():
            domain_files = list(domains_dir.glob("*.md")) + list(domains_dir.glob("*.json"))
            self.results["skeleton_crew_readiness"]["domain_spec_packs"] = len(domain_files)
            if len(domain_files) >= 2:
                details.append(f"{len(domain_files)} Skeleton Crew domain spec packs found")
            else:
                self.results["recommendations"].append(
                    "Add at least 2 domain spec packs in .kiro/specs/domains/ (e.g. fintech_ledger.md & clinical_triage.md) for Skeleton Crew."
                )

        self.results["scores"]["specs_ears"] = pts
        self.results["checklist"]["specs_ears"] = {
            "score": pts,
            "max": 20,
            "status": "PASS" if pts >= 16 else "PARTIAL" if pts > 0 else "FAIL",
            "details": "; ".join(details)
        }

    def _check_kiro_steering(self):
        steering_dir = self.repo_path / ".kiro" / "steering"
        pts = 0
        details = []

        if steering_dir.exists():
            md_files = list(steering_dir.glob("*.md"))
            if md_files:
                pts += 8
                valid_frontmatter = 0
                for f in md_files:
                    txt = f.read_text(encoding="utf-8", errors="ignore")
                    if "inclusion:" in txt:
                        valid_frontmatter += 1
                if valid_frontmatter > 0:
                    pts += 7
                    details.append(f"Found {len(md_files)} steering file(s), {valid_frontmatter} with YAML frontmatter")
                else:
                    details.append(f"Found {len(md_files)} steering file(s) but missing 'inclusion:' frontmatter")
            else:
                details.append("Empty .kiro/steering/ directory")
        else:
            details.append("Missing .kiro/steering/ directory")

        self.results["scores"]["steering_docs"] = pts
        self.results["checklist"]["steering_docs"] = {
            "score": pts,
            "max": 15,
            "status": "PASS" if pts >= 15 else "PARTIAL" if pts > 0 else "FAIL",
            "details": "; ".join(details)
        }

    def _check_kiro_hooks(self):
        hooks_dir = self.repo_path / ".kiro" / "hooks"
        pts = 0
        details = []

        if hooks_dir.exists():
            json_files = list(hooks_dir.glob("*.json"))
            if json_files:
                pts += 8
                valid_hooks = 0
                for f in json_files:
                    try:
                        data = json.loads(f.read_text(encoding="utf-8"))
                        if "trigger" in data and ("action" in data or "command" in data):
                            valid_hooks += 1
                    except Exception:
                        pass
                if valid_hooks > 0:
                    pts += 7
                    details.append(f"Found {len(json_files)} hook(s), {valid_hooks} valid JSON hook configs")
                else:
                    details.append(f"Found {len(json_files)} hook file(s) but schemas are incomplete")
            else:
                details.append("Empty .kiro/hooks/ directory")
        else:
            details.append("Missing .kiro/hooks/ directory")

        self.results["scores"]["agent_hooks"] = pts
        self.results["checklist"]["agent_hooks"] = {
            "score": pts,
            "max": 15,
            "status": "PASS" if pts >= 15 else "PARTIAL" if pts > 0 else "FAIL",
            "details": "; ".join(details)
        }

    def _check_kiro_mcp(self):
        pts = 0
        details = []
        mcp_candidates = [
            self.repo_path / ".kiro" / "mcp.json",
            self.repo_path / "mcp.json",
            self.repo_path / ".agents" / "mcp.json"
        ]
        found = False
        for mcp_path in mcp_candidates:
            if mcp_path.exists():
                found = True
                pts += 8
                try:
                    data = json.loads(mcp_path.read_text(encoding="utf-8"))
                    servers = data.get("mcpServers", {})
                    if servers:
                        pts += 7
                        details.append(f"Valid mcp.json at {mcp_path.name} configuring {len(servers)} server(s): {', '.join(servers.keys())}")
                    else:
                        details.append(f"mcp.json present at {mcp_path.name} but 'mcpServers' is empty")
                except Exception as e:
                    details.append(f"Invalid JSON in {mcp_path.name}: {e}")
                break

        if not found:
            details.append("Missing mcp.json configuration")
            self.results["recommendations"].append("Add .kiro/mcp.json defining MCP tools to demonstrate advanced Kiro capabilities.")

        self.results["scores"]["mcp_integration"] = pts
        self.results["checklist"]["mcp_integration"] = {
            "score": pts,
            "max": 15,
            "status": "PASS" if pts >= 15 else "PARTIAL" if pts > 0 else "FAIL",
            "details": "; ".join(details)
        }

    def _check_kiro_agents(self):
        agents_dir = self.repo_path / ".kiro" / "agents"
        pts = 0
        details = []

        if agents_dir.exists():
            agent_files = list(agents_dir.glob("*.json")) + list(agents_dir.glob("*.md"))
            if agent_files:
                pts += 8
                valid_agents = 0
                for f in agent_files:
                    if f.suffix == ".json":
                        try:
                            d = json.loads(f.read_text(encoding="utf-8"))
                            if "name" in d and ("prompt" in d or "tools" in d):
                                valid_agents += 1
                        except Exception:
                            pass
                    elif f.suffix == ".md":
                        valid_agents += 1
                if valid_agents > 0:
                    pts += 7
                    details.append(f"Found {len(agent_files)} agent config(s), {valid_agents} valid definitions")
                else:
                    details.append("Agent configs present but incomplete schemas")
            else:
                details.append("Empty .kiro/agents/ directory")
        else:
            details.append("Missing .kiro/agents/ directory")
            self.results["recommendations"].append("Define custom agents in .kiro/agents/ to qualify for Best Kiro Crew Bonus.")

        self.results["scores"]["custom_agents"] = pts
        self.results["checklist"]["custom_agents"] = {
            "score": pts,
            "max": 15,
            "status": "PASS" if pts >= 15 else "PARTIAL" if pts > 0 else "FAIL",
            "details": "; ".join(details)
        }

    def _check_property_tests(self):
        pts = 0
        details = []
        test_dir = self.repo_path / "tests"
        prop_tests = []

        if test_dir.exists():
            for root, _, files in os.walk(test_dir):
                for f in files:
                    if f.startswith("test_") and f.endswith(".py"):
                        path = Path(root) / f
                        txt = path.read_text(encoding="utf-8", errors="ignore")
                        if "hypothesis" in txt or "given" in txt or "invariant" in txt.lower() or "property" in txt.lower():
                            prop_tests.append(f)

            if prop_tests:
                pts = 10
                details.append(f"Found {len(prop_tests)} property-based test file(s): {', '.join(prop_tests)}")
            else:
                pts = 5
                details.append("Standard test files found, but no property-based testing (Hypothesis/invariants)")
                self.results["recommendations"].append("Add property-based testing to demonstrate rigorous invariant verification.")
        else:
            details.append("Missing tests/ directory")
            self.results["recommendations"].append("Add comprehensive test suite in tests/.")

        self.results["scores"]["property_tests"] = pts
        self.results["checklist"]["property_tests"] = {
            "score": pts,
            "max": 10,
            "status": "PASS" if pts == 10 else "PARTIAL" if pts > 0 else "FAIL",
            "details": "; ".join(details)
        }

    def _check_repo_hygiene(self):
        pts = 0
        details = []

        license_file = None
        for cand in ["LICENSE", "LICENSE.md", "LICENSE.txt"]:
            if (self.repo_path / cand).exists():
                license_file = cand
                break

        if license_file:
            pts += 5
            details.append(f"Open-source license present ({license_file})")
        else:
            details.append("Missing root LICENSE file (required for open-source eligibility)")
            self.results["disqualification_reasons"].append("Missing LICENSE file. Kiroween requires an open-source license.")
            self.results["disqualification_risk"] = True

        readme = self.repo_path / "README.md"
        if readme.exists():
            pts += 5
            txt = readme.read_text(encoding="utf-8", errors="ignore")
            if len(txt) > 500:
                details.append("Comprehensive README.md present")
            else:
                details.append("README.md is very brief")
        else:
            details.append("Missing README.md")

        state_file = self.repo_path / "STATE.json"
        if state_file.exists():
            details.append("STATE.json present (cross-model continuity active)")
        else:
            self.results["recommendations"].append("Create STATE.json at root for model-agnostic session continuity.")

        self.results["scores"]["repo_hygiene"] = pts
        self.results["checklist"]["repo_hygiene"] = {
            "score": pts,
            "max": 10,
            "status": "PASS" if pts == 10 else "PARTIAL" if pts > 0 else "FAIL",
            "details": "; ".join(details)
        }

    def _check_skeleton_crew_architecture(self):
        skeleton_dir = self.repo_path / "src" / "skeleton_core"
        apps_dir = self.repo_path / "src" / "apps"

        if skeleton_dir.exists():
            for py_file in skeleton_dir.rglob("*.py"):
                txt = py_file.read_text(encoding="utf-8", errors="ignore")
                if re.search(r"\b(from|import)\s+src\.apps\b", txt):
                    self.results["skeleton_crew_readiness"]["core_decoupled"] = False
                    self.results["recommendations"].append(
                        f"Decoupling violation in {py_file.name}: src/skeleton_core must never import from src/apps."
                    )

        if apps_dir.exists():
            app_subdirs = [d for d in apps_dir.iterdir() if d.is_dir() and not d.name.startswith("__")]
            self.results["skeleton_crew_readiness"]["dual_apps_detected"] = len(app_subdirs)

    def print_report(self):
        print("=" * 76)
        print("  🎃 KIROWEEN 2026 COMPLIANCE & SKELETON CREW AUDITOR")
        print("=" * 76)
        print(f"Target Directory: {self.repo_path}")
        print(f"Locked Track:     💀 Skeleton Crew (BoneCore Dual-App Engine)")
        print(f"Audit Timestamp:  {self.results['timestamp']}")
        print("-" * 76)

        if self.results["disqualification_risk"]:
            print("🚨 DISQUALIFICATION RISK DETECTED:")
            for r in self.results["disqualification_reasons"]:
                print(f"   ❌ {r}")
            print("-" * 76)
        else:
            print("✅ ZERO DISQUALIFICATION RISKS DETECTED")
            print("-" * 76)

        print(f"{'Category':<32} | {'Score':<8} | {'Max':<5} | {'Status'}")
        print("-" * 76)
        for cat, data in self.results["checklist"].items():
            if "score" in data:
                print(f"{cat:<32} | {data['score']:<8} | {data['max']:<5} | {data['status']}")
            else:
                print(f"{cat:<32} | {'-':<8} | {'-':<5} | {data['status']}")

        print("-" * 76)
        sc = self.results["skeleton_crew_readiness"]
        print(
            f"💀 Skeleton Crew Readiness: Domain Spec Packs={sc['domain_spec_packs']} | "
            f"Dual Apps={sc['dual_apps_detected']} | Core Decoupled={sc['core_decoupled']}"
        )
        print("=" * 76)
        print(f"TOTAL COMPLIANCE SCORE: {self.results['total_score']} / {self.results['max_score']}")
        print("=" * 76)

        if self.results["recommendations"]:
            print("\n💡 ACTIONABLE REMEDIATIONS / NEXT STEPS:")
            for idx, rec in enumerate(self.results["recommendations"], 1):
                print(f"  {idx}. {rec}")
            print()


def main():
    parser = argparse.ArgumentParser(description="Audit Kiroween 2026 Repository Compliance")
    parser.add_argument("--repo", default=".", help="Path to project repository")
    parser.add_argument("--json", action="store_true", help="Output results as JSON")
    args = parser.parse_args()

    auditor = KiroweenAuditor(args.repo)
    results = auditor.audit_all()

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        auditor.print_report()

    if results["disqualification_risk"]:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
