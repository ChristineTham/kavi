#!/usr/bin/env python3
"""One file a chapter with the two versions side by side, for reading.

  python3 chapters.py ALIGNED.json AUTHOR.json OUTDIR

For every verse: the Sanskrit of each half-verse (kavi's source file, Ye 2011, with the edition's junction marks), kavi's words (symbols and glosses),
the author's words for the whole verse, kavi's two lines as Stage 3 judged them (plain English, before the conventions), the author's two lines, and
the author's footnotes to the verse."""
import json
import re
import sys
from pathlib import Path


def main() -> int:
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    author = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    notes = author["notes"]
    out = Path(sys.argv[3])
    by_ch = {}
    for v in data["verses"]:
        by_ch.setdefault(v["chapter"], []).append(v)
    for ch, verses in sorted(by_ch.items()):
        t = data["titles"].get(str(ch))
        at = data["author_titles"].get(str(ch), {})
        lines = [f"# Chapter {ch}" if ch else "# The benediction", ""]
        if t:
            lines += [f"Title, unit {t['unit']}: {t['source']}", f"- kavi: {t['judged']}", f"- the author: §{ch} {at.get('title', '')} ({at.get('english', '')})", ""]
        for v in verses:
            a = v["author"]
            lines.append(f"## {v['verse']}")
            lines.append("")
            for i, n in enumerate(v["units"]):
                lines.append(f"**unit {n}** {v['source'][i]}")
                lines.append(f"- kavi's words: {v['symbols'][i]}")
                lines.append(f"- kavi's glosses: {v['glosses'][i]}")
                lines.append(f"- KAVI: {v['judged'][i]}")
                lines.append(f"- AUTHOR: {a['translation'][i]}")
                lines.append("")
            lines.append(f"The author's words for the verse: {a['il']['tokens']}")
            lines.append(f"The author's glosses: {a['il']['glosses']}")
            for mark in a["notes"]:
                if mark in notes:
                    lines.append(f"The author's note [{mark}]: {notes[mark]}")
            lines.append("")
        (out / f"{ch:02d}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    sizes = {p.name: p.stat().st_size for p in sorted(out.glob("*.md"))}
    print(sum(sizes.values()), "bytes in", len(sizes), "files;", sizes)
    return 0


if __name__ == "__main__":
    sys.exit(main())
