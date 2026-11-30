#!/usr/bin/env python3
"""The author's page of the Mūlamadhyamakakārikā (buddhavacana, `Sanskrit Texts/mulamadhyamakakarika.mdx`) read into one JSON file.

  python3 parse_author.py PAGE.mdx OUT.json

For every chapter (`### §N Title (English)`): its title, and for every verse of its three tabs the translation's lines (footnote marks taken out and
listed), the Sanskrit's lines, and the interlinear's source line, tokens (line 2), glosses (line 3) and translation lines. The footnotes are kept by
their mark. Nothing of the page is changed."""
import json
import re
import sys
from pathlib import Path

VERSE_RE = re.compile(r"^\*\*(\[?\d+\.\d+\\?\*?\]?)\*\*\s+(.*)$")
IL_RE = re.compile(r"^(\[?\d+\.\d+\\?\*?\]?)\s+(.*)$")
NOTE_RE = re.compile(r"\[\^([^\]]+)\]")


def vid(raw: str) -> str:
    return raw.replace("\\", "")


def main() -> int:
    text = Path(sys.argv[1]).read_text(encoding="utf-8")
    lines = text.split("\n")
    notes = {}
    for line in lines:
        m = re.match(r"^\[\^([^\]]+)\]:\s*(.*)$", line)
        if m:
            notes[m.group(1)] = m.group(2).strip()
    chapters, chapter, tab, cur = [], None, None, None
    for line in lines:
        m = re.match(r"^### §(\d+)\s+(.*?)\s*\((.*)\)\s*$", line)
        if m:
            chapter = {"n": int(m.group(1)), "title": m.group(2), "english": m.group(3), "verses": {}}
            chapters.append(chapter)
            tab = cur = None
            continue
        if chapter is None:
            continue
        m = re.match(r'^<TabItem label="([^"]+)">', line)
        if m:
            tab, cur = m.group(1), None
            continue
        if line.startswith("</TabItem>") or line.startswith("</Tabs>"):
            tab = cur = None
            continue
        if tab in ("Translation", "Sanskrit (Roman IAST)"):
            key = "translation" if tab == "Translation" else "sanskrit"
            m = VERSE_RE.match(line)
            if m:
                cur = chapter["verses"].setdefault(vid(m.group(1)), {})
                cur[key] = [m.group(2)]
            elif line.strip() and cur is not None and key in cur:
                cur[key].append(line)
            elif not line.strip():
                cur = None
        elif tab == "Interlinear":
            m = IL_RE.match(line)
            if m and cur is None:
                cur = chapter["verses"].setdefault(vid(m.group(1)), {})
                cur["il"] = [m.group(2)]
            elif line.strip() and cur is not None and "il" in cur:
                cur["il"].append(line)
            elif not line.strip():
                cur = None
    for c in chapters:
        for v in c["verses"].values():
            marks = []
            out = []
            for l in v.get("translation", []):
                marks += NOTE_RE.findall(l)
                out.append(re.sub(r"\s*\\$", "", NOTE_RE.sub("", l)).rstrip())
            v["translation"] = out
            v["notes"] = marks
            v["sanskrit"] = [re.sub(r"\s*\\$", "", l).rstrip() for l in v.get("sanskrit", [])]
            il = [l.rstrip() for l in v.get("il", [])]
            v["il"] = {"source": il[0] if il else "", "tokens": il[1] if len(il) > 1 else "", "glosses": il[2] if len(il) > 2 else "", "translation": il[3:]}
    Path(sys.argv[2]).write_text(json.dumps({"chapters": chapters, "notes": notes}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    n = sum(len(c["verses"]) for c in chapters)
    print(f"{len(chapters)} sections, {n} verses, {len(notes)} footnotes")
    for c in chapters:
        bad = [k for k, v in c["verses"].items() if len(v["translation"]) != 2 or len(v["sanskrit"]) != 2 or not v["il"]["glosses"] or len(v["il"]["translation"]) != 2]
        if bad:
            print(f"  §{c['n']}: not two lines or no interlinear: {bad}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
