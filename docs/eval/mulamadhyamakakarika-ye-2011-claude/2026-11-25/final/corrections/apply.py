#!/usr/bin/env python3
"""The corrected lines: Stage 3's judged lines with the accepted corrections put in.

  python3 apply.py JUDGED_LINES.txt CORRECTIONS.json OUT_LINES.txt OUT.md

`CORRECTIONS.json` maps a unit (the numbering of the run) to its corrected line, with the kind of the change, the Sanskrit word it rests on, the reason
and where the proposal came from. Writes the lines, corrected, in the same numbering, and a list of every change (before, after, why)."""
import json
import re
import sys
from pathlib import Path


def main() -> int:
    lines = [re.match(r"^(\d+\.\d+) (.*)$", l).groups() for l in Path(sys.argv[1]).read_text(encoding="utf-8").split("\n") if l.strip()]
    corr = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    known = {n for n, _ in lines}
    stray = [n for n in corr if n not in known]
    if stray:
        raise SystemExit(f"corrections for units that are not in the text: {stray}")
    out, md, changed = [], ["# The corrections made to kavi's lines", ""], 0
    kinds = {}
    for n, text in lines:
        c = corr.get(n)
        if c and c["line"].strip() != text.strip():
            changed += 1
            kinds[c.get("kind", "")] = kinds.get(c.get("kind", ""), 0) + 1
            md += [f"- **{n}** ({c.get('verse', '')}; {c.get('kind', '')}: `{c.get('word', '')}`; {c.get('from', '')})", f"  - was: {text}", f"  - now: {c['line'].strip()}", f"  - why: {c.get('why', '')}"]
            text = c["line"].strip()
        if "\n" in text:
            raise SystemExit(f"a line break in the line of unit {n}")
        out.append(f"{n} {text}")
    md.insert(2, f"{changed} of {len(lines)} lines changed: " + ", ".join(f"{k} {v}" for k, v in sorted(kinds.items(), key=lambda x: -x[1])))
    md.insert(3, "")
    Path(sys.argv[3]).write_text("\n".join(out) + "\n", encoding="utf-8")
    Path(sys.argv[4]).write_text("\n".join(md) + "\n", encoding="utf-8")
    print(changed, "lines changed", kinds)
    return 0


if __name__ == "__main__":
    sys.exit(main())
