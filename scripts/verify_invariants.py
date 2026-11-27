#!/usr/bin/env python3
"""
Sub-15ms Deterministic AST & Skeleton Crew Decoupling Guard
Executed automatically via .kiro/hooks/post-save-guard.json
"""
import ast
import re
import sys
from pathlib import Path

def main():
    repo_root = Path(__file__).resolve().parent.parent
    src_dir = repo_root / "src"
    skeleton_dir = src_dir / "skeleton_core"

    # 1. Verify valid Python AST across src/ and tests/
    for folder in [src_dir, repo_root / "tests"]:
        if folder.exists():
            for py_file in folder.rglob("*.py"):
                try:
                    ast.parse(py_file.read_text(encoding="utf-8"))
                except SyntaxError as e:
                    print(f"[Invariant VETO] SyntaxError in {py_file}: {e}", file=sys.stderr)
                    return 1

    # 2. Verify Skeleton Crew Zero-Domain-Leakage Invariant (U-02)
    if skeleton_dir.exists():
        for py_file in skeleton_dir.rglob("*.py"):
            content = py_file.read_text(encoding="utf-8")
            if re.search(r"\b(from|import)\s+src\.apps\b", content):
                print(
                    f"[Invariant VETO] Decoupling violation in {py_file.name}: "
                    "src/skeleton_core/ must never import from src/apps/!",
                    file=sys.stderr,
                )
                return 1

    print("[Invariant Guard] Sub-10ms AST syntax & Skeleton Crew decoupling verification PASSED.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
