#!/usr/bin/env python3
"""The buddhavacana page of the Mūlamadhyamakakārikā with its translation replaced by kavi's final version (run only if kavi's is judged the better:
`../judge/RULE.md`).

  python3 replace_page.py PAGE.mdx FINAL_LINES.json UNIT_VERSE.json OUT.mdx REPORT.md

What changes, verse by verse, for the 447 verses of Ye's text:
- the Translation tab: the verse's two lines are kavi's; the verse number, the line break after the first line and every footnote mark of the verse
  are kept, each mark after the same word as before where kavi's line has that word, else at the end of its line;
- the Interlinear tab: the two English lines under the verse's analysis are kavi's; the Sanskrit, the symbols and the glosses (the author's, checked by
  hand) are kept.
Nothing else: the introduction, the source note (but its one sentence that describes the translation), the Sanskrit tab, the footnotes, the two verses
from outside Ye's text (12.5\\*, [23.20]) stay as they are."""
import json
import re
import sys
from pathlib import Path

VERSE_RE = re.compile(r"^\*\*(\[?\d+\.\d+\\?\*?\]?)\*\* (.*)$")
IL_RE = re.compile(r"^(\[?\d+\.\d+\\?\*?\]?) \S")
NOTE_RE = re.compile(r"\[\^[^\]]+\]")
STOP = {"there", "where", "which", "whose", "those", "these", "other", "again", "about", "being", "would", "could", "should", "without", "within", "indeed"}
OLD_NOTE = ("The translation is literal: each word by its dictionary meaning, the grammar recast only where English needs it, one line per half-verse; "
            "the terms kept in Sanskrit are glossed at their first occurrence in each chapter.")
NEW_NOTE = ("The translation is kavi's (2026-11-30): its three stages with Claude as the model, then every verse compared with this page's earlier, more "
            "literal translation and corrected where it said something other than the Sanskrit as that translation construes it or did not use the "
            "glossary's renderings; one line per half-verse, the terms kept in Sanskrit glossed at their first occurrence in each chapter. The earlier "
            "translation is in the page's history.")


def place_marks(author_line: str, kavi_line: str) -> tuple[str, list[str]]:
    """kavi's line with the author's footnote marks: after the same word where kavi's line has it, else at the end."""
    out, how = kavi_line, []
    for m in NOTE_RE.finditer(author_line):
        mark = m.group(0)
        before = NOTE_RE.sub("", author_line[:m.start()]).rstrip(" \\")
        word = re.findall(r"[\w’'-]+", before)
        at_end = not re.search(r"[^\W\d_]", NOTE_RE.sub("", author_line[m.end():]))      # only punctuation after it: the mark closes the line
        anchor, hit = "", None
        if not at_end and word:
            two = word[-2:]                                  # the two words before the mark; one word only if it is no short function word
            hit = re.search(r"(?<![\w`])" + r"[\W]+".join(map(re.escape, two)) + r"(?![\w])`?", out, re.I) if len(two) == 2 else None
            anchor = " ".join(two)
            if hit is None and len(word[-1]) >= 5 and word[-1].lower() not in STOP:
                anchor = word[-1]
                hit = re.search(r"(?<![\w`])" + re.escape(anchor) + r"(?![\w])`?", out, re.I)
        if hit:
            out = out[:hit.end()] + mark + out[hit.end():]
            how.append(f"{mark} after '{anchor}'")
        else:
            out = out + mark
            how.append(f"{mark} at the end" + ("" if at_end else f" ('{anchor}' is not in kavi's line)"))
    return out, how


def main() -> int:
    page = Path(sys.argv[1]).read_text(encoding="utf-8").split("\n")
    finals = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    verse_of = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
    kavi: dict[str, list[str]] = {}
    for u in finals:
        info = verse_of.get(u["n"])
        if info and not info["verse"].startswith("title"):
            kavi.setdefault(info["verse"], []).append(u["final"])
    assert all(len(v) == 2 for v in kavi.values()), [k for k, v in kavi.items() if len(v) != 2]
    tab, report, done_t, done_i, kept = None, [], set(), set(), []
    out = list(page)
    i = 0
    while i < len(out):
        line = out[i]
        m = re.match(r'^<TabItem label="([^"]+)">', line)
        if m:
            tab = m.group(1)
        elif line.startswith("</TabItem>"):
            tab = None
        elif tab == "Translation" and (vm := VERSE_RE.match(line)):
            v = vm.group(1).replace("\\", "")
            if v not in kavi:
                kept.append(v)
            else:
                a1, a2 = line[len(vm.group(0)) - len(vm.group(2)):], out[i + 1]
                k1, how1 = place_marks(a1, kavi[v][0])
                k2, how2 = place_marks(a2, kavi[v][1])
                out[i] = f"**{vm.group(1)}** {k1} \\"
                out[i + 1] = k2
                done_t.add(v)
                if how1 or how2:
                    report.append(f"- {v}: " + "; ".join(how1 + how2))
                i += 1
        elif tab == "Interlinear" and IL_RE.match(line) and not line.startswith(("<", "**")):
            v = line.split(" ", 1)[0].replace("\\", "")
            if v in kavi and i + 4 < len(out):
                assert out[i + 4].strip() and not out[i + 5].strip(), f"the interlinear block of {v} is not five lines"
                out[i + 3] = kavi[v][0] + "  "
                out[i + 4] = kavi[v][1]
                done_i.add(v)
                i += 4
            elif v not in kavi:
                kept.append(v + " (interlinear)")
        i += 1
    text = "\n".join(out)
    if OLD_NOTE not in text:
        raise SystemExit("the source note's sentence on the translation was not found")
    text = text.replace(OLD_NOTE, NEW_NOTE)
    missing = sorted(set(kavi) - done_t), sorted(set(kavi) - done_i)
    if missing[0] or missing[1]:
        raise SystemExit(f"verses not replaced: translation {missing[0][:10]}, interlinear {missing[1][:10]}")
    Path(sys.argv[4]).write_text(text, encoding="utf-8")
    Path(sys.argv[5]).write_text("# The page with kavi's translation: where each footnote mark went\n\n"
                                 f"{len(done_t)} verses replaced in the Translation tab and {len(done_i)} in the Interlinear tab; kept as they were: {kept}.\n\n"
                                 + "\n".join(report) + "\n", encoding="utf-8")
    print(len(done_t), len(done_i), "verses replaced; kept:", kept, "; footnote placements:", sum(r.count("[^") for r in report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
