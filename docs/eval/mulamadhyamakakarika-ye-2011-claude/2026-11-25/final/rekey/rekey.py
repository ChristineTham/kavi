#!/usr/bin/env python3
"""A recorded Stage 2 file and a file of numbered lines, re-keyed from the old layout of the source file to the new one (`units.json`).

  python3 rekey.py UNITS.json stage2 OLD_stage2.json NEW_stage2.json
  python3 rekey.py UNITS.json lines  OLD_lines.txt   NEW_lines.txt

A unit keeps its place in the text and gets the number the new layout gives it; in the Stage 2 file its source line is the new layout's. Nothing else
is changed."""
import json
import re
import sys
from pathlib import Path


def main() -> int:
    pairs = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    new_of = {p["old"]: p for p in pairs}
    kind, src, dst = sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4])
    if kind == "stage2":
        d = json.loads(src.read_text(encoding="utf-8"))
        for u in d["units"]:
            p = new_of[str(u["n"])]
            u["n"], u["source"] = p["new"], p["new_source"]
        assert len({u["n"] for u in d["units"]}) == len(d["units"])
        dst.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(len(d["units"]), "units re-keyed")
    else:
        out = []
        for line in src.read_text(encoding="utf-8").split("\n"):
            m = re.match(r"^(\d+\.\d+)( .*)?$", line)
            if m:
                out.append(new_of[m.group(1)]["new"] + (m.group(2) or ""))
            elif line.strip():
                raise SystemExit(f"a line without a unit number: {line[:60]!r}")
        dst.write_text("\n".join(out) + "\n", encoding="utf-8")
        print(len(out), "lines re-keyed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
