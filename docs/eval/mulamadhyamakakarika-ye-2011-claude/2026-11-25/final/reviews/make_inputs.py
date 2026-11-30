#!/usr/bin/env python3
"""The reviewers' reading files: the two versions side by side, a group of chapters to a file.

  python3 make_inputs.py ALIGNED.json AUTHOR.json OUTDIR

For every half-verse (a unit of kavi's): the Sanskrit as the source file writes it, kavi's word glosses, kavi's line as Stage 3 judged it (plain
English), the author's line; for every verse the author's word glosses and the author's notes on how the verse is construed (a note that only gives
the DSBC's reading against Ye's is left out). The symbols of line 2 are left out: they double the size of a file."""
import json
import re
import sys
from pathlib import Path

GROUPS = {"A": [0, 1, 2], "B": [3, 4, 5, 6], "C": [7], "D": [8, 9, 10], "E": [11, 12, 13, 14], "F": [15, 16, 18], "G": [17], "H": [19, 20],
          "I": [21, 22], "J": [23, 26], "K": [24], "L": [25], "M": [27]}
READING_ONLY = re.compile(r"^Ye \(2011\) reads `[^`]*`; the DSBC \(de Jong's edition\) has `[^`]*`\.?$")


def main() -> int:
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    notes = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))["notes"]
    out = Path(sys.argv[3])
    by_ch = {}
    for v in data["verses"]:
        by_ch.setdefault(v["chapter"], []).append(v)
    sizes = {}
    for g, chapters in GROUPS.items():
        lines = [f"# Group {g}: " + ", ".join("the benediction" if c == 0 else f"chapter {c}" for c in chapters), ""]
        n = 0
        for ch in chapters:
            t = data["titles"].get(str(ch))
            at = data["author_titles"].get(str(ch), {})
            lines += [f"## Chapter {ch}" if ch else "## The benediction", ""]
            if t:
                lines += [f"**unit {t['unit']}** (the chapter's title) {t['source']}", f"KAVI: {t['judged']}", f"AUTHOR: {at.get('title', '')} ({at.get('english', '')})", ""]
            for v in by_ch[ch]:
                a = v["author"]
                lines.append(f"### {v['verse']}")
                for i, unit in enumerate(v["units"]):
                    lines.append(f"**unit {unit}** {v['source'][i]}")
                    lines.append(f"kavi's glosses: {v['glosses'][i]}")
                    lines.append(f"KAVI: {v['judged'][i]}")
                    lines.append(f"AUTHOR: {a['translation'][i]}")
                lines.append(f"the author's glosses for the verse: {a['il']['glosses']}")
                for mark in a["notes"]:
                    if mark in notes and not READING_ONLY.match(notes[mark]):
                        lines.append(f"the author's note: {notes[mark]}")
                lines.append("")
                n += 1
        (out / f"group-{g}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        sizes[g] = ((out / f"group-{g}.md").stat().st_size, n)
    print(sizes, sum(s for s, _ in sizes.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
