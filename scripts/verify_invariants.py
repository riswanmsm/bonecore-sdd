#!/usr/bin/env python3
"""
Sub-15ms Deterministic AST, Skeleton Crew Decoupling & Zero-API-Key Guard
Executed automatically via .kiro/hooks/post-save-guard.json
"""
import ast
import re
import sys
from pathlib import Path

SECRET_PATTERNS = [
    ("AWS Access Key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("Google API Key", re.compile(r"AIza[0-9A-Za-z_-]{35}")),
    ("OpenAI/Stripe Secret", re.compile(r"\bsk-[a-zA-Z0-9]{20,}\b")),
    ("GitHub PAT", re.compile(r"\bghp_[a-zA-Z0-9]{36}\b")),
    ("Private Key Block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
]

SCAN_SUFFIXES = {".py", ".md", ".json", ".yaml", ".yml", ".toml", ".txt", ".html", ".js"}


def main():
    repo_root = Path(__file__).resolve().parent.parent
    src_dir = repo_root / "src"
    skeleton_dir = src_dir / "skeleton_core"

    # 1. Verify valid Python AST across src/ and tests/
    for folder in [src_dir, repo_root / "tests", repo_root / "scripts"]:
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

    # 3. Verify zero leaked API keys or private keys in public repo files
    self_path = Path(__file__).resolve()
    for file_path in repo_root.rglob("*"):
        if not file_path.is_file() or file_path.resolve() == self_path:
            continue
        if ".git" in file_path.parts or "__pycache__" in file_path.parts:
            continue
        if file_path.suffix.lower() not in SCAN_SUFFIXES:
            continue
        content = file_path.read_text(encoding="utf-8", errors="ignore")
        for label, pattern in SECRET_PATTERNS:
            if pattern.search(content):
                print(
                    f"[Invariant VETO] Potential {label} detected in {file_path.relative_to(repo_root)}!",
                    file=sys.stderr,
                )
                return 1

    print("[Invariant Guard] Sub-10ms AST syntax, Skeleton Crew decoupling & zero-API-key verification PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
