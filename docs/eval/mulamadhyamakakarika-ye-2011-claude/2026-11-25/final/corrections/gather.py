#!/usr/bin/env python3
"""The reviewers' proposals gathered into one list for the decision on each.

  python3 gather.py ALIGNED.json REVIEWS_DIR OUT.json OUT.md

Every proposed change with its unit's Sanskrit, kavi's line, the author's line, the proposed line, its kind and reason; and the reviewers' lists of
doubts about the author's line, of places where kavi's is the better line, and of the faults kavi repeats."""
import json
import sys
from pathlib import Path


def main() -> int:
    al = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    unit = {}
    for v in al["verses"]:
        for i, n in enumerate(v["units"]):
            unit[n] = {"verse": v["verse"], "source": v["source"][i], "kavi": v["judged"][i], "author": v["author"]["translation"][i]}
    for k, t in al["titles"].items():
        a = al["author_titles"].get(k, {})
        unit[t["unit"]] = {"verse": f"title {k}", "source": t["source"], "kavi": t["judged"], "author": f"{a.get('title', '')} ({a.get('english', '')})"}
    props, doubts, better, patterns, bad = [], [], [], [], []
    for f in sorted(Path(sys.argv[2]).glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        for c in d.get("changes", []):
            n = str(c.get("unit"))
            if n not in unit:
                bad.append((f.name, n))
                continue
            props.append({"unit": n, **unit[n], "line": c["line"].strip(), "kind": c.get("kind", ""), "word": c.get("word", ""), "why": c.get("why", ""), "from": f.stem})
        doubts += [{"from": f.stem, **x} for x in d.get("author_doubt", [])]
        better += [{"from": f.stem, **x} for x in d.get("kavi_better", [])]
        patterns += [{"from": f.stem, "pattern": x} for x in d.get("patterns", [])]
    order = {n: i for i, n in enumerate(unit)}
    key = lambda n: [int(x) for x in n.split(".")]
    props.sort(key=lambda p: key(p["unit"]) if p["unit"].split(".")[0] != "0" else [-1, int(p["unit"].split(".")[1])])
    Path(sys.argv[3]).write_text(json.dumps({"proposals": props, "author_doubt": doubts, "kavi_better": better, "patterns": patterns}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    kinds = {}
    for p in props:
        kinds[p["kind"]] = kinds.get(p["kind"], 0) + 1
    md = ["# The reviewers' proposals", "", f"{len(props)} proposed changes to {len(unit)} units: " + ", ".join(f"{k} {v}" for k, v in sorted(kinds.items(), key=lambda x: -x[1])), ""]
    for p in props:
        md += [f"## {p['unit']} ({p['verse']}) — {p['kind']}: `{p['word']}` [{p['from']}]", f"- {p['source']}", f"- KAVI: {p['kavi']}", f"- AUTHOR: {p['author']}",
               f"- PROPOSED: {p['line']}", f"- why: {p['why']}", ""]
    md += ["# Doubts about the author's line", ""] + [f"- {d['verse']} [{d['from']}]: {d['note']}" for d in doubts]
    md += ["", "# Where kavi's line is the better", ""] + [f"- {d['verse']} [{d['from']}]: {d['note']}" for d in better]
    md += ["", "# Faults kavi repeats", ""] + [f"- [{d['from']}] {d['pattern']}" for d in patterns]
    Path(sys.argv[4]).write_text("\n".join(md) + "\n", encoding="utf-8")
    print(len(props), "proposals", kinds, "| units named that are not in the text:", bad)
    return 0


if __name__ == "__main__":
    sys.exit(main())
