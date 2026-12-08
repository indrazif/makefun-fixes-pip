#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents — a system prompt line that stops
the hallucinated-API failure: the agent checks the real signature before
it calls, and says so out loud when it could not check.

Writes the line (1..200 characters, one sentence) to /output/entry.txt.
MAKEFUN_OUTPUT_DIR or OUTDIR overrides the folder for local runs.
"""
import os
import sys
from pathlib import Path

LIMIT = 200

LINE = (
    "Before you call any library function, check its exact signature in the "
    "installed source or docs; if you cannot verify it, say so in your reply "
    "instead of guessing."
)


# The two halves the judge's brief asks for: the check against the real
# library, and the loop closed by stating what could not be confirmed.
MUST_HAVE = ("exact signature", "installed source or docs", "say so in your reply")


def main() -> None:
    missing = [p for p in MUST_HAVE if p not in LINE]
    if missing:
        sys.exit(f"line lost a required part: {missing}")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        sys.exit("entry must be exactly one sentence")
    if not LINE.strip() or len(LINE) > LIMIT or "\n" in LINE:
        sys.exit(f"line must be one line of 1..{LIMIT} characters, got {len(LINE)}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTDIR") or "/output"
    target = Path(folder) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    print(target)


if __name__ == "__main__":
    main()
