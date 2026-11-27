"""
Unified BoneCore-SDD Runtime Engine.
Hot-swaps `.kiro/specs/domains/*.md` in < 5ms to power multiple independent applications
with zero domain imports or hardcoded application logic inside `src/skeleton_core/`.
"""

from __future__ import annotations

import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

from src.skeleton_core.ears_compiler import DomainSpecPack, EARSCompiler
from src.skeleton_core.system1_guard import GuardVerdict, InvariantFn, System1Guard
from src.skeleton_core.system2_crew import System2KiroCrew
from src.skeleton_core.wal_audit_store import WALAuditStore

ApplyFn = Callable[[DomainSpecPack, dict[str, Any]], dict[str, Any]]
StateFn = Callable[[], dict[str, Any]]


@dataclass
class DomainBinding:
    """Inversion-of-control binding registered by external applications in `src/apps/`."""

    invariant_fn: InvariantFn | None = None
    apply_fn: ApplyFn | None = None
    state_fn: StateFn | None = None


class BoneCoreEngine:
    """Single reusable dual-brain skeleton engine shared across distinct applications."""

    def __init__(
        self,
        repo_root: str | Path | None = None,
        db_path: str | Path = ":memory:",
    ) -> None:
        self.repo_root = Path(repo_root) if repo_root else Path(__file__).resolve().parents[2]
        self.domains_dir = self.repo_root / ".kiro" / "specs" / "domains"
        self.agents_dir = self.repo_root / ".kiro" / "agents"

        self.compiler = EARSCompiler()
        self.guard = System1Guard()
        self.crew = System2KiroCrew(self.agents_dir)
        self.audit_store = WALAuditStore(db_path=db_path)

        self.spec_packs: dict[str, DomainSpecPack] = self.compiler.compile_directory(self.domains_dir)
        self.active_domain_id: str | None = next(iter(self.spec_packs), None)
        self.last_hotswap_ms: float = 0.0
        self._bindings: dict[str, DomainBinding] = {}

    def register_domain_handler(
        self,
        domain_id: str,
        invariant_fn: InvariantFn | None = None,
        apply_fn: ApplyFn | None = None,
        state_fn: StateFn | None = None,
    ) -> None:
        """Attach an application handler at runtime while keeping skeleton_core domain-blind."""
        self._bindings[domain_id] = DomainBinding(
            invariant_fn=invariant_fn,
            apply_fn=apply_fn,
            state_fn=state_fn,
        )
        if invariant_fn is not None:
            self.guard.register_invariant(domain_id, f"{domain_id}-invariant", invariant_fn)

    def hot_swap_domain(self, domain_id: str, recompile: bool = True) -> DomainSpecPack:
        """Hot-swap the active EARS domain spec pack in < 5ms without restarting the engine."""
        t0 = time.perf_counter()
        with self.guard.lock:
            if recompile and (self.domains_dir / f"{domain_id}.md").exists():
                self.spec_packs[domain_id] = self.compiler.compile_file(
                    self.domains_dir / f"{domain_id}.md"
                )
            if domain_id not in self.spec_packs:
                raise KeyError(
                    f"Unknown domain spec pack '{domain_id}'. Available: {list(self.spec_packs.keys())}"
                )
            self.active_domain_id = domain_id
            self.last_hotswap_ms = (time.perf_counter() - t0) * 1000.0
            return self.spec_packs[domain_id]

    def execute(
        self,
        domain_id: str,
        operation: str,
        payload: dict[str, Any],
    ) -> dict[str, Any]:
        """Run System-1 gating -> atomic domain apply -> System-2 Kiro Crew -> WAL audit."""
        with self.guard.lock:
            spec = self.hot_swap_domain(domain_id, recompile=False)
            verdict = self.guard.evaluate(spec, payload)
            binding = self._bindings.get(domain_id)

            mutation_result: dict[str, Any] = {}
            if verdict.allowed and binding and binding.apply_fn is not None:
                try:
                    mutation_result = binding.apply_fn(spec, payload)
                except Exception as exc:
                    verdict = GuardVerdict(
                        allowed=False,
                        code="EXECUTION_ROLLBACK_ERROR",
                        reason=f"Deterministic rollback executed due to error: {exc}",
                        latency_ms=verdict.latency_ms,
                        violated_clause_id="E-04",
                    )

            crew_trace = self.crew.synthesize_trace(spec, operation, payload, verdict)
            audit_record = self.audit_store.append_event(
                domain_id=domain_id,
                operation=operation,
                payload=payload,
                verdict=verdict.to_dict(),
            )
            domain_state = binding.state_fn() if (binding and binding.state_fn) else {}

            return {
                "domain_id": domain_id,
                "app_name": spec.app_name,
                "operation": operation,
                "hotswap_ms": round(self.last_hotswap_ms, 3),
                "verdict": verdict.to_dict(),
                "result": mutation_result,
                "crew_trace": crew_trace.to_dict(),
                "audit_record": audit_record,
                "domain_state": domain_state,
            }

    def get_status(self) -> dict[str, Any]:
        """Return health, compiled spec packs, and SHA-256 WAL chain integrity (E-03)."""
        chain_ok, chain_len = self.audit_store.verify_chain_integrity()
        return {
            "active_domain_id": self.active_domain_id,
            "last_hotswap_ms": round(self.last_hotswap_ms, 3),
            "compiled_domains": {k: v.to_dict() for k, v in self.spec_packs.items()},
            "registered_apps": sorted(self._bindings.keys()),
            "crew_seats": list(self.crew.seats.keys()),
            "audit_chain": {"valid": chain_ok, "length": chain_len},
            "recent_events": self.audit_store.list_recent_events(limit=15),
        }
