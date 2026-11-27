"""
Runtime EARS Specification Compiler (`< 5ms` Spec Pack Loader).
Compiles `.kiro/specs/domains/*.md` frontmatter and EARS clauses into typed rule packs.
"""

from __future__ import annotations

import re
import time
from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class EARSClause:
    """Single compiled Easy Approach to Requirements Syntax (EARS) rule."""

    clause_id: str
    pattern_type: str  # UBIQUITOUS | EVENT_DRIVEN | STATE_DRIVEN | OPTIONAL | UNWANTED
    condition: str
    action: str
    raw_text: str

    def to_dict(self) -> dict[str, str]:
        return {
            "clause_id": self.clause_id,
            "pattern_type": self.pattern_type,
            "condition": self.condition,
            "action": self.action,
            "raw_text": self.raw_text,
        }


@dataclass
class DomainSpecPack:
    """Compiled runtime specification pack for a pluggable domain application."""

    domain_id: str
    app_name: str
    version: str
    resource_unit: str
    max_single_tx_limit: int
    clauses: list[EARSClause] = field(default_factory=list)
    metadata: dict[str, str | int] = field(default_factory=dict)
    source_path: str = ""
    compile_latency_ms: float = 0.0

    def to_dict(self) -> dict:
        return {
            "domain_id": self.domain_id,
            "app_name": self.app_name,
            "version": self.version,
            "resource_unit": self.resource_unit,
            "max_single_tx_limit": self.max_single_tx_limit,
            "clauses": [c.to_dict() for c in self.clauses],
            "source_path": self.source_path,
            "compile_latency_ms": round(self.compile_latency_ms, 3),
        }


class EARSCompiler:
    """Deterministic parser for `.kiro/specs/domains/*.md` EARS specification packs."""

    _CLAUSE_LINE_RE = re.compile(
        r"^\s*[-*]\s*(?:\*\*([A-Za-z0-9_-]+):?\*\*\s*)?(.+)$"
    )
    _WHEN_RE = re.compile(r"\bWHEN\s+(.+?),?\s+THE SYSTEM SHALL\s+(.+)$", re.IGNORECASE)
    _IF_RE = re.compile(r"\bIF\s+(.+?),?\s+THEN THE SYSTEM SHALL\s+(.+)$", re.IGNORECASE)
    _WHILE_RE = re.compile(r"\bWHILE\s+(.+?),?\s+THE SYSTEM SHALL\s+(.+)$", re.IGNORECASE)
    _WHERE_RE = re.compile(r"\bWHERE\s+(.+?),?\s+THE SYSTEM SHALL\s+(.+)$", re.IGNORECASE)
    _UBIQ_RE = re.compile(r"\bTHE SYSTEM SHALL\s+(.+)$", re.IGNORECASE)

    @staticmethod
    def normalize_clause(clause: str) -> str:
        """Idempotently normalize whitespace and EARS keywords."""
        collapsed = " ".join(clause.strip().split())
        for kw in ("WHEN", "WHILE", "WHERE", "IF", "THEN THE SYSTEM SHALL", "THE SYSTEM SHALL"):
            collapsed = re.sub(rf"\b{kw}\b", kw, collapsed, flags=re.IGNORECASE)
        return collapsed

    @staticmethod
    def _parse_frontmatter(text: str) -> tuple[dict[str, str | int], str]:
        if not text.startswith("---"):
            return {}, text
        parts = text.split("---", 2)
        if len(parts) < 3:
            return {}, text

        meta: dict[str, str | int] = {}
        for raw_line in parts[1].splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or ":" not in line:
                continue
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            if re.fullmatch(r"-?\d+", val):
                meta[key] = int(val)
            else:
                meta[key] = val
        return meta, parts[2]

    def _classify_clause(self, clause_id: str, body: str) -> EARSClause | None:
        normalized = self.normalize_clause(body)
        if m := self._IF_RE.search(normalized):
            return EARSClause(clause_id, "UNWANTED", m.group(1).strip(), m.group(2).strip(), normalized)
        if m := self._WHEN_RE.search(normalized):
            return EARSClause(clause_id, "EVENT_DRIVEN", m.group(1).strip(), m.group(2).strip(), normalized)
        if m := self._WHILE_RE.search(normalized):
            return EARSClause(clause_id, "STATE_DRIVEN", m.group(1).strip(), m.group(2).strip(), normalized)
        if m := self._WHERE_RE.search(normalized):
            return EARSClause(clause_id, "OPTIONAL", m.group(1).strip(), m.group(2).strip(), normalized)
        if m := self._UBIQ_RE.search(normalized):
            return EARSClause(clause_id, "UBIQUITOUS", "ALWAYS", m.group(1).strip(), normalized)
        return None

    def compile_text(self, text: str, source_path: str = "<memory>") -> DomainSpecPack:
        """Compile raw markdown specification text into a DomainSpecPack."""
        t0 = time.perf_counter()
        meta, body = self._parse_frontmatter(text)

        clauses: list[EARSClause] = []
        auto_idx = 1
        for line in body.splitlines():
            match = self._CLAUSE_LINE_RE.match(line)
            if not match:
                continue
            explicit_id = match.group(1)
            clause_body = match.group(2).strip()
            cid = explicit_id.rstrip(":") if explicit_id else f"CLAUSE-{auto_idx:02d}"
            parsed = self._classify_clause(cid, clause_body)
            if parsed is not None:
                clauses.append(parsed)
                auto_idx += 1

        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        domain_id = str(meta.get("domain_id") or Path(source_path).stem)
        return DomainSpecPack(
            domain_id=domain_id,
            app_name=str(meta.get("app_name") or domain_id),
            version=str(meta.get("version") or "1.0.0"),
            resource_unit=str(meta.get("resource_unit") or "UNITS"),
            max_single_tx_limit=int(meta.get("max_single_tx_limit") or 1_000_000),
            clauses=clauses,
            metadata=meta,
            source_path=source_path,
            compile_latency_ms=elapsed_ms,
        )

    def compile_file(self, spec_path: str | Path) -> DomainSpecPack:
        """Compile a markdown spec pack file from disk."""
        path = Path(spec_path)
        return self.compile_text(path.read_text(encoding="utf-8"), source_path=str(path))

    def compile_directory(self, domains_dir: str | Path) -> dict[str, DomainSpecPack]:
        """Compile all `.md` domain spec packs inside `.kiro/specs/domains/`."""
        packs: dict[str, DomainSpecPack] = {}
        root = Path(domains_dir)
        if not root.exists():
            return packs
        for md_file in sorted(root.glob("*.md")):
            pack = self.compile_file(md_file)
            packs[pack.domain_id] = pack
        return packs
