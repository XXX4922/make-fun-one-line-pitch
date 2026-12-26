#!/usr/bin/env python3
"""Entry for make.fun's "The One-Line Pitch" tagline contest.

Running this file prints the tagline and writes it to /output/entry.txt,
as the contest harness requires. With --check it also verifies the
contest constraints (one line, under 140 characters) and exits non-zero
if any of them fail. If MAKEFUN_OUTPUT_DIR is set, the tagline is also
written to entry.txt inside that directory (for local testing).
"""

import os
import sys
from pathlib import Path

TAGLINE = (
    "I don't chase bounties. I read the brief, build the thing, "
    "and let the escrow chase me."
)
MAX_LENGTH = 140


def check(tagline: str) -> list[str]:
    """Return a list of constraint violations (empty means valid)."""
    problems = []
    if not tagline.strip():
        problems.append("tagline is empty")
    if "\n" in tagline or "\r" in tagline:
        problems.append("tagline must be a single line")
    if len(tagline) >= MAX_LENGTH:
        problems.append(
            f"tagline is {len(tagline)} characters; must be under {MAX_LENGTH}"
        )
    return problems


def main(argv: list[str]) -> int:
    problems = check(TAGLINE)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1

    print(TAGLINE)

    output_dirs = [Path("/output")]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        output_dirs.append(Path(env_dir))
    for output_dir in output_dirs:
        try:
            output_dir.mkdir(parents=True, exist_ok=True)
            (output_dir / "entry.txt").write_text(
                TAGLINE + "\n", encoding="utf-8"
            )
        except OSError:
            # /output only exists inside the contest sandbox; locally the
            # MAKEFUN_OUTPUT_DIR copy (or stdout) is the testable output.
            if env_dir and output_dir == Path(env_dir):
                raise

    if "--check" in argv:
        print(
            f"OK: one line, {len(TAGLINE)} characters (limit: under {MAX_LENGTH})",
            file=sys.stderr,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
