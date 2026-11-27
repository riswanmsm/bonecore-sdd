"""
System-2 Model-Agnostic Kiro Crew Orchestrator (`@planner`, `@builder`, `@verifier`).
Reads agent seat manifests from `.kiro/agents/*.json` and emits structured execution traces.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from src.skeleton_core.ears_compiler import DomainSpecPack
from src.skeleton_core.system1_guard import GuardVerdict


@dataclass
class CrewTrace:
    """Structured multi-agent execution trace across Kiro Crew seats."""

    domain_id: str
    planner_clauses: list[str]
    builder_plan: str
    verifier_status: str
    agents_loaded: list[str] = field(default_factory=list)
    mode: str = "model-agnostic-deterministic"

    def to_dict(self) -> dict[str, Any]:
        return {
            "domain_id": self.domain_id,
            "planner_clauses": self.planner_clauses,
            "builder_plan": self.builder_plan,
            "verifier_status": self.verifier_status,
            "agents_loaded": self.agents_loaded,
            "mode": self.mode,
        }


class System2KiroCrew:
    """Loads `.kiro/agents/` seats and coordinates System-2 blueprint & verification traces."""

    def __init__(self, agents_dir: str | Path | None = None) -> None:
        self.agents_dir = Path(agents_dir) if agents_dir else None
        self.seats: dict[str, dict[str, Any]] = self._load_seats()

    def _load_seats(self) -> dict[str, dict[str, Any]]:
        seats: dict[str, dict[str, Any]] = {}
        if self.agents_dir and self.agents_dir.exists():
            for json_file in sorted(self.agents_dir.glob("*.json")):
                try:
                    data = json.loads(json_file.read_text(encoding="utf-8"))
                    seats[data.get("name", json_file.stem)] = data
                except (OSError, json.JSONDecodeError):
                    continue
        if not seats:
            seats = {
                "planner-agent": {"role": "System-2 EARS Blueprint Architect"},
                "builder-agent": {"role": "Skeleton Core & Dual-App Implementer"},
                "verifier-agent": {"role": "System-1 Deterministic Gatekeeper"},
            }
        return seats

    def synthesize_trace(
        self,
        spec: DomainSpecPack,
        operation: str,
        payload: dict[str, Any],
        verdict: GuardVerdict,
    ) -> CrewTrace:
        """Generate a traceable @planner -> @builder -> @verifier audit envelope."""
        clause_ids = [c.clause_id for c in spec.clauses]
        if verdict.allowed:
            builder_plan = (
                f"Committed '{operation}' on '{spec.domain_id}' using compiled spec v{spec.version} "
                f"({len(payload)} input fields)."
            )
            verifier_status = f"PASS (System-1 verified in {verdict.latency_ms:.3f}ms)"
        else:
            builder_plan = (
                f"Aborted '{operation}' on '{spec.domain_id}' and preserved pre-mutation state snapshot."
            )
            verifier_status = (
                f"VETOED [{verdict.code}] clause={verdict.violated_clause_id or 'N/A'}"
            )

        return CrewTrace(
            domain_id=spec.domain_id,
            planner_clauses=clause_ids,
            builder_plan=builder_plan,
            verifier_status=verifier_status,
            agents_loaded=list(self.seats.keys()),
        )
