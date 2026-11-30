#!/usr/bin/env python3
"""The units of the source file in its layout at the run (git HEAD of the nagarjuna repository) and in its present layout, lined up in order.

  uv run python units.py OLD.md NEW.md OUT.json

Checks that there are as many units in both and that each pair has the same words (the letters only: a line's closing bar, its verse number, a
backslash before an asterisk and spaces at a line's end are layout), and writes the old unit number of every new one."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kavi_api import translator, units_of             # noqa: E402


def letters(s: str) -> str:
    return re.sub(r"[^^\W\d_]+", "", "") or re.sub(r"[\W\d_]+", "", s)


def main() -> int:
    tr = translator()
    old = units_of(tr, Path(sys.argv[1]).read_text(encoding="utf-8"))
    tr2 = translator()
    new = units_of(tr2, Path(sys.argv[2]).read_text(encoding="utf-8"))
    print(len(old), "units in the old layout;", len(new), "in the new")
    pairs, bad = [], []
    for a, b in zip(old, new):
        same = letters(a.source) == letters(b.source)
        pairs.append({"old": a.number, "new": b.number, "old_source": a.source, "new_source": b.source, "kind": b.block.kind})
        if not same:
            bad.append((a.number, a.source, b.number, b.source))
    print(len(bad), "pairs whose letters differ")
    for x in bad[:20]:
        print("  ", x)
    moved = [p for p in pairs if p["old"] != p["new"]]
    print(len(moved), "units have another number in the new layout; the first:", [(p["old"], p["new"]) for p in moved[:6]])
    changed = [p for p in pairs if p["old_source"] != p["new_source"]]
    print(len(changed), "units whose source line differs in its marks:", [(p["new"], p["old_source"], p["new_source"]) for p in changed[:12]])
    Path(sys.argv[3]).write_text(json.dumps(pairs, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0 if len(old) == len(new) and not bad else 1


if __name__ == "__main__":
    sys.exit(main())
