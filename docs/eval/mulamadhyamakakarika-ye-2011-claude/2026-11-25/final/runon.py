#!/usr/bin/env python3
"""The lines the term step starts from: the corrected lines themselves, with kavi's finish where it is the page's form.

  python3 runon.py STAGE3.json CORRECTED_LINES.txt OUT.json

kavi's finishing step (run with a glossary that rules no term) does three things to these lines, and only these (listed in `base-lines.txt`):
- the title of the text as the source writes it, with its English in parentheses: taken;
- a capital where a paragraph (a verse) begins and a full stop where it ends: the capital is taken, but not after a verse that ends with a comma or a
  semicolon (a list running on, 17.4 into 17.5); the full stop is taken only where the line has no closing mark of its own, so a verse that runs on
  into the next with a colon, a semicolon, a comma or a dash keeps it (the benediction's 0.1 into 0.2);
- a title of the Buddha written in Sanskrit wherever its English stands (the checker's honorific rule: "the Teacher" made "the Śāstṛ", "the
  Conquerors" "the Jinas", "the disciples" "the śrāvakas"): not taken, since the author's rulings for this text have the English.
Every difference between kavi's line and the line taken is logged."""
import json
import re
import sys
from pathlib import Path


def main() -> int:
    units = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    lines = dict(re.match(r"^(\d+\.\d+) (.*)$", l).groups() for l in Path(sys.argv[2]).read_text(encoding="utf-8").split("\n") if l.strip())
    out, log = [], []
    prev_mine = ""
    for i, u in enumerate(units):
        n, kavi = u["n"], u["final"].strip()
        mine = lines.get(n, "").strip()
        if n == "0.1" or not mine:
            new = kavi                                          # the title of the text
        else:
            new = mine
            if kavi[:1].isupper() and mine[:1].islower() and not re.search(r"[,;]$", prev_mine):
                new = new[:1].upper() + new[1:]                 # a verse begins with a capital
            if kavi.endswith(".") and not re.search(r"[.!?…:;,—'’\"”)]$", mine):
                new = new + "."                                 # and ends with a full stop where the line has no closing mark
        if new != kavi:
            log.append(f"{n}: kavi {kavi!r}\n      taken {new!r}")
        out.append({"n": n, "final": new})
        prev_mine = mine
    Path(sys.argv[3]).write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(log), "lines where the line taken is not kavi's")
    for x in log:
        print("  " + x)
    return 0


if __name__ == "__main__":
    sys.exit(main())
