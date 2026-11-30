#!/usr/bin/env python3
"""The accepted corrections: the reviewers' proposals, less those refused or reworded on reading, plus the ones added by hand.

  python3 decide.py PROPOSALS.json EXCEPTIONS.json MINE.json OUT_CORRECTIONS.json OUT_DECISIONS.md

`EXCEPTIONS.json`: unit -> {"decision": "refuse" | "reword", "line": the reworded line, "why": …}; a proposal that is not listed there is accepted as
proposed (each was read against the Sanskrit). `MINE.json`: a list of corrections not proposed by a reviewer (unit, verse, kind, word, line, why).
Two proposals for one unit, or a proposal and one of mine, stop the script: one line must be chosen in `EXCEPTIONS.json` or `MINE.json`."""
import json
import sys
from pathlib import Path


def main() -> int:
    props = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["proposals"]
    exc = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    mine = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
    out, md = {}, ["# The decision on each proposal", ""]
    counts = {"accepted": 0, "reworded": 0, "refused": 0, "added by hand": 0}
    seen = {}
    for p in props:
        n = p["unit"]
        if n in seen:
            raise SystemExit(f"two proposals for unit {n}: {seen[n]} and {p['from']}")
        seen[n] = p["from"]
        e = exc.get(n)
        if e and e["decision"] == "refuse":
            counts["refused"] += 1
            md += [f"- **{n}** ({p['verse']}) refused: {e.get('why', '')}", f"  - proposed: {p['line']}", f"  - stays: {p['kavi']}"]
            continue
        line, why, src = p["line"], p["why"], p["from"]
        if e and e["decision"] == "reword":
            counts["reworded"] += 1
            md += [f"- **{n}** ({p['verse']}) reworded: {e.get('why', '')}", f"  - proposed: {p['line']}", f"  - made: {e['line']}"]
            line, why, src = e["line"], p["why"] + " (reworded on reading: " + e.get("why", "") + ")", p["from"] + ", reworded"
        else:
            counts["accepted"] += 1
        out[n] = {"verse": p["verse"], "kind": p["kind"], "word": p["word"], "line": line, "why": why, "from": src}
    for m in mine:
        n = m["unit"]
        if n in out:
            raise SystemExit(f"unit {n} has a reviewer's correction and one by hand: reword it in the exceptions instead")
        counts["added by hand"] += 1
        out[n] = {"verse": m.get("verse", ""), "kind": m["kind"], "word": m.get("word", ""), "line": m["line"], "why": m["why"], "from": "added on reading"}
    stray = [n for n in exc if n not in seen]
    if stray:
        raise SystemExit(f"exceptions for units with no proposal: {stray}")
    Path(sys.argv[4]).write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    md.insert(2, ", ".join(f"{k} {v}" for k, v in counts.items()) + f"; {len(out)} corrections in all.")
    md.insert(3, "")
    Path(sys.argv[5]).write_text("\n".join(md) + "\n", encoding="utf-8")
    print(counts, len(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
