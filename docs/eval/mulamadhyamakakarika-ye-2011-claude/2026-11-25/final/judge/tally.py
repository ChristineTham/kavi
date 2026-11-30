#!/usr/bin/env python3
"""The judges' verdicts, unblinded with the key, and the rule of RULE.md applied.

  python3 tally.py JUDGE_DIR OUT.md

Counts, for kavi's version and the page's: the verses each passes (accuracy, comprehensibility and conventions all pass); on accuracy, on
comprehensibility and overall, the verses where kavi's is the better, the page's is the better, or neither. Then the verdict by the rule, and the
verses where each is the better, with the judges' reasons."""
import json
import re
import sys
from collections import Counter
from pathlib import Path


def main() -> int:
    d = Path(sys.argv[1])
    key = json.loads((d / "key.json").read_text(encoding="utf-8"))["kavi_is"]
    rows = []
    for f in sorted(d.glob("judge-*.json")):
        rows += json.loads(f.read_text(encoding="utf-8"))
    seen = {str(r["verse"]) for r in rows}
    missing = [v for v in key if v not in seen]
    extra = [r["verse"] for r in rows if str(r["verse"]) not in key]
    side = lambda r, x: "kavi" if x == key[str(r["verse"])] else ("page" if x in ("A", "B") else "same")
    passes = Counter()
    comp = {k: Counter() for k in ("accuracy", "comprehensibility", "overall")}
    faults = {"kavi": Counter(), "page": Counter()}
    better = {"kavi": [], "page": []}
    for r in rows:
        v = str(r["verse"])
        if v not in key:
            continue
        k, p = (r["A"], r["B"]) if key[v] == "A" else (r["B"], r["A"])
        for name, g in (("kavi", k), ("page", p)):
            if all(g.get(x) == "pass" for x in ("accuracy", "comprehensibility", "conventions")):
                passes[name] += 1
            for x in ("accuracy", "comprehensibility", "conventions"):
                if g.get(x) != "pass":
                    faults[name][x] += 1
        for x in comp:
            comp[x][side(r, r.get(x, "same"))] += 1
        o = side(r, r.get("overall", "same"))
        if o in better:
            better[o].append(f"- {v}: {r.get('why', '')}")
    n = len([r for r in rows if str(r["verse"]) in key])
    ok1 = passes["kavi"] > passes["page"]
    ok2 = comp["comprehensibility"]["kavi"] >= comp["comprehensibility"]["page"]
    ok3 = comp["accuracy"]["kavi"] > comp["accuracy"]["page"]
    verdict = ok1 and ok2 and ok3
    out = ["# The verdict", "", f"{n} verses judged of {len(key)}; not judged: {missing}; judged but unknown: {extra}.", "",
           "| | kavi's version | the page's version | neither |", "| :--- | ---: | ---: | ---: |",
           f"| verses that pass all three | {passes['kavi']} | {passes['page']} | |"]
    for x in ("accuracy", "comprehensibility", "overall"):
        out.append(f"| the better on {x} | {comp[x]['kavi']} | {comp[x]['page']} | {comp[x]['same']} |")
    for x in ("accuracy", "comprehensibility", "conventions"):
        out.append(f"| verses failed on {x} | {faults['kavi'][x]} | {faults['page'][x]} | |")
    out += ["", "The rule (RULE.md): (1) more passing verses: " + ("yes" if ok1 else "no") + "; (2) no worse on comprehensibility: " + ("yes" if ok2 else "no")
            + "; (3) more verses the more accurate than the less: " + ("yes" if ok3 else "no") + ".", "",
            "**" + ("kavi's version is the better of the two." if verdict else "The page's version is the better of the two, or they are not told apart by the rule: the page stays as it is.") + "**", "",
            f"## Where kavi's is the better overall ({len(better['kavi'])})", ""] + better["kavi"] + ["", f"## Where the page's is the better overall ({len(better['page'])})", ""] + better["page"]
    Path(sys.argv[2]).write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out[:16]))
    return 0 if not missing else 1


if __name__ == "__main__":
    sys.exit(main())
