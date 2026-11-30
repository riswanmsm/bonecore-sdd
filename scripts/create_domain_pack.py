#!/usr/bin/env python3
"""
Open-Source Domain Spec Pack Generator for BoneCore-SDD
======================================================
Allows any developer or learner to bootstrap a new EARS domain spec pack
inside `.kiro/specs/domains/<domain>.md` that immediately compiles in `BoneCoreEngine`.

Usage:
  python3 scripts/create_domain_pack.py --domain supply_chain --app-name "VaultChain Guard" --unit PALLETS --limit 500 --dry-run
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


def sanitize_domain_id(raw: str) -> str:
    """Normalize a domain identifier to safe lowercase snake_case."""
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "_", raw.strip().lower()).strip("_")
    if not cleaned:
        raise ValueError("Domain ID must contain at least one alphanumeric character.")
    return cleaned


def generate_domain_spec_markdown(
    domain_id: str,
    app_name: str,
    resource_unit: str,
    max_single_tx_limit: int,
) -> str:
    """Generate a ready-to-compile EARS specification pack for BoneCoreEngine."""
    safe_id = sanitize_domain_id(domain_id)
    prefix = re.sub(r"[^A-Z0-9]", "", safe_id.upper())[:4] or "DOM"
    safe_unit = resource_unit.strip().upper() or "UNITS"
    return (
        f"---\n"
        f"domain_id: {safe_id}\n"
        f'app_name: "{app_name.strip()}"\n'
        f'version: "1.0.0"\n'
        f'resource_unit: "{safe_unit}"\n'
        f"max_single_tx_limit: {int(max_single_tx_limit)}\n"
        f"---\n\n"
        f"# Domain Spec Pack: {app_name.strip()}\n\n"
        f"## EARS Domain Clauses\n"
        f"* **{prefix}-E01:** WHEN a `{safe_id}` operation payload is received, "
        f"THE SYSTEM SHALL verify that `limit_value > 0` and `limit_value <= {int(max_single_tx_limit)}` {safe_unit}.\n"
        f"* **{prefix}-E02:** WHEN a state transition commits in `{safe_id}`, "
        f"THE SYSTEM SHALL append a SHA-256 hash-chained record to SQLite WAL.\n"
        f"* **{prefix}-IF01:** IF a duplicate `idempotency_key` or `{safe_unit}` invariant breach occurs, "
        f"THEN THE SYSTEM SHALL veto the request before state mutation.\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Bootstrap a new BoneCore-SDD EARS domain spec pack")
    parser.add_argument("--domain", required=True, help="Snake-case domain identifier (e.g. supply_chain)")
    parser.add_argument("--app-name", required=True, help="Human-readable application name")
    parser.add_argument("--unit", default="UNITS", help="Resource unit label (e.g. PALLETS, CREDITS)")
    parser.add_argument("--limit", type=int, default=1000, help="Positive max single-transaction limit")
    parser.add_argument(
        "--output-dir",
        default=str(Path(__file__).resolve().parents[1] / ".kiro" / "specs" / "domains"),
        help="Target directory for the domain spec markdown file",
    )
    parser.add_argument("--dry-run", action="store_true", help="Print compiled EARS preview without writing to disk")
    args = parser.parse_args()

    if args.limit <= 0:
        print("[Generator VETO] --limit must be a positive integer.", file=sys.stderr)
        return 1

    safe_id = sanitize_domain_id(args.domain)
    markdown = generate_domain_spec_markdown(safe_id, args.app_name, args.unit, args.limit)

    if args.dry_run:
        print(f"--- DRY-RUN PREVIEW ({safe_id}.md) ---")
        print(markdown)
        return 0

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"{safe_id}.md"
    out_file.write_text(markdown, encoding="utf-8")
    print(f"✅ Created domain spec pack: {out_file}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
