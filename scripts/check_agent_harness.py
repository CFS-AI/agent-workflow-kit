#!/usr/bin/env python3
"""Verify agent harness invariants for this repository."""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
MAX_AGENTS_BYTES = 3072
SECRET_PATTERNS = (".env", ".env.", "secrets", "credentials", ".pem", ".key")


def main() -> int:
    agents = ROOT / "AGENTS.md"
    claude = ROOT / "CLAUDE.md"

    if not agents.is_file():
        print("FAIL: AGENTS.md is missing", file=sys.stderr)
        return 1
    if not claude.is_file():
        print("FAIL: CLAUDE.md is missing", file=sys.stderr)
        return 1

    agents_size = agents.stat().st_size
    if agents_size > MAX_AGENTS_BYTES:
        print(
            f"FAIL: AGENTS.md is {agents_size} bytes (max {MAX_AGENTS_BYTES})",
            file=sys.stderr,
        )
        return 1

    if claude.read_text(encoding="utf-8") != "@AGENTS.md\n":
        print("FAIL: CLAUDE.md must be exactly '@AGENTS.md\\n'", file=sys.stderr)
        return 1

    tracked = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-files"], text=True
    ).splitlines()
    for path in tracked:
        name = Path(path).name.lower()
        if any(
            name == pat or name.startswith(".env.") or name.endswith((".pem", ".key"))
            for pat in SECRET_PATTERNS
        ) and name != ".env.example":
            print(f"FAIL: tracked secret/env file: {path}", file=sys.stderr)
            return 1

    print(f"OK: AGENTS.md={agents_size}B, CLAUDE.md=@AGENTS.md, 0 tracked secret files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
