#!/usr/bin/env python3
"""What the line-finishing conventions change: every run of words of Stage 3's judged line that the final line replaces, tallied over a run's stage3.json.

  python3 conventions_changes.py RUN/stage3.json [--min N] > changes.md

A change that is the house form (a rendering wrapped as `term` (rendering) at its first use, or written as the bare term after it) shows as
"intrinsic nature -> svabhāva"; anything else in the tally is to be read."""
import collections
import difflib
import json
import re
import sys


def words(s: str) -> list[str]:
    return re.findall(r"`[^`]+` \([^()]*\)|[^\s]+", s)


def main() -> int:
    d = json.loads(open(sys.argv[1], encoding="utf-8").read())
    least = int(sys.argv[sys.argv.index("--min") + 1]) if "--min" in sys.argv else 1
    tally, where = collections.Counter(), {}
    changed = 0
    for u in d:
        a, b = words(u["model"]), words(u["final"])
        if a == b:
            continue
        changed += 1
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op == "equal":
                continue
            key = (" ".join(a[i1:i2]).strip(".,;:?!'\""), " ".join(b[j1:j2]).strip(".,;:?!'\""))
            tally[key] += 1
            where.setdefault(key, u["n"])
    print(f"{len(d)} sentences, {changed} changed by the conventions; {len(tally)} distinct changes, {sum(tally.values())} in all\n")
    print("| times | Stage 3's words | the final line's | first in |")
    print("| ---: | :--- | :--- | :--- |")
    for (old, new), n in sorted(tally.items(), key=lambda x: (-x[1], x[0])):
        if n >= least:
            print(f"| {n} | {old} | {new} | {where[(old, new)]} |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
