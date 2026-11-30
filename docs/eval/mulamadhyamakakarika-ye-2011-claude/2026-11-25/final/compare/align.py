#!/usr/bin/env python3
"""kavi's units of the Mūlamadhyamakakārikā lined up with the verses of the author's page.

  python3 align.py RUN/stage3.json RUN/interlinear.md AUTHOR.json OUT.json

A verse is two units (its two half-verses); its number is the `|| N.M` that closes the second. The two verses of the benediction are the first
paragraph (units 1.1 to 1.4: the author's 0.1 and 0.2); a heading (0.2 to 0.28) is a chapter's title. Writes for every verse kavi's source lines,
its judged lines (Stage 3, before the conventions), its final lines, its words with their symbols and glosses, and the author's verse as parsed."""
import json
import re
import sys
from pathlib import Path


def main() -> int:
    units = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    il = Path(sys.argv[2]).read_text(encoding="utf-8").split("\n")
    author = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
    words = {}                                             # unit -> (symbols, glosses) from kavi's interlinear page
    for i, line in enumerate(il):
        m = re.match(r"^(\d+\.\d+) (.*)$", line)
        if m and i + 2 < len(il) and m.group(1) not in words:
            words[m.group(1)] = (il[i + 1].rstrip(), il[i + 2].rstrip())
    by = {u["n"]: u for u in units}
    paras = {}
    for u in units:
        p, k = u["n"].split(".")
        paras.setdefault(int(p), []).append(u["n"])
    out, chapter = [], 0
    heads = sorted((int(n.split(".")[1]) for n in paras.get(0, [])))
    titles = {k - 1: by[f"0.{k}"] for k in heads if k >= 2}       # chapter number -> its heading unit
    verse_of = {}
    for p in sorted(paras):
        if p == 0:
            continue
        ns = paras[p]
        if p == 1:
            groups = [("0.1", ns[:2]), ("0.2", ns[2:])]
        else:
            m = re.search(r"\|\|\s*(\d+\.\d+)\s*$", by[ns[-1]]["source"])
            if m:
                groups = [(m.group(1), ns)]
            else:                                          # the source file leaves a verse without its number (17.28): the one after the verse before
                c, k = last.split(".")
                groups = [(f"{c}.{int(k) + 1}", ns)]
                print(f"paragraph {p} has no verse number in the source file: taken as {groups[0][0]} (after {last})")
        for v, group in groups:
            verse_of[v] = group
            last = v
    a_verses = {v: (c["n"], body) for c in author["chapters"] for v, body in c["verses"].items()}
    for v, group in verse_of.items():
        ch = int(v.split(".")[0])
        a = a_verses.get(v)
        out.append({"verse": v, "chapter": ch, "units": group,
                    "source": [re.sub(r"\s*\|\|?(\s*\d+\.\d+)?\s*$", "", by[n]["source"]) for n in group],
                    "judged": [by[n]["model"] for n in group], "final": [by[n]["final"] for n in group],
                    "symbols": [words.get(n, ("", ""))[0] for n in group], "glosses": [words.get(n, ("", ""))[1] for n in group],
                    "warnings": [by[n].get("warnings", []) for n in group],
                    "author": a[1] if a else None})
    missing = [v for v in a_verses if v not in verse_of]
    extra = [e["verse"] for e in out if e["author"] is None]
    Path(sys.argv[4]).write_text(json.dumps({"verses": out, "titles": {str(k): {"unit": u["n"], "source": u["source"], "judged": u["model"], "final": u["final"]} for k, u in titles.items()},
                                             "author_titles": {str(c["n"]): {"title": c["title"], "english": c["english"]} for c in author["chapters"]},
                                             "author_only": missing}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(out)} verses of kavi's lined up; on the author's page only: {missing}; in kavi's text only: {extra}")
    print("units per verse other than two:", [e["verse"] for e in out if len(e["units"]) != 2])
    return 0


if __name__ == "__main__":
    sys.exit(main())
