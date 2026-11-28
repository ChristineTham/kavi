#!/usr/bin/env python3
"""A departures table (stage2_departures.py) counted by kind, and the rows that are not a change of gender alone, one per line.

  python3 departures_by_kind.py departures.md [--all]"""
import collections
import sys

GENDERS = {"masculine", "feminine", "neuter"}


def attrs(s: str) -> list[str]:
    return s[s.find("(") + 1:s.rfind(")")].split(", ") if "(" in s else []


def main() -> int:
    rows = [l.split(" | ") for l in open(sys.argv[1], encoding="utf-8").read().split("\n") if l.startswith("| ") and l[2:3].isdigit()]
    kinds, show = collections.Counter(), []
    for r in rows:
        unit, word, first, chosen, gloss = r[1], r[2], r[3], r[4], r[5]
        if first.split(" (")[0] != chosen.split(" (")[0]:
            k = "another word"
        elif [x for x in attrs(first) if x not in GENDERS] == [x for x in attrs(chosen) if x not in GENDERS]:
            k = "gender only"
        else:
            k = "same word, other form"
        kinds[k] += 1
        if k != "gender only" or "--all" in sys.argv:
            show.append(f"{unit:6} {word:24} LEX {first[:60]:60} | MODEL {chosen[:60]:60} | {gloss[:30]}")
    print(len(rows), "departures:", dict(kinds))
    print("\n".join(show))
    return 0


if __name__ == "__main__":
    sys.exit(main())
