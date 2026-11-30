#!/usr/bin/env python3
"""The corrected lines checked against the author's rulings, verse by verse (an aid for reading; it decides nothing).

  python3 check_rulings.py TERM_COUNTS.json LINES.txt UNIT_VERSE.json GLOSSARY.txt OUT.md

For every verse: each ruled noun that stands in it (kavi's count) whose rendering is in neither line; each ruled verb likewise; and the words the
author's rules forbid wherever they stand. A miss is often sound (a pronoun for the noun, a compound rendered as a whole): each is to be read."""
import json
import re
import sys
from pathlib import Path

VERBS = {"yujyate": r"\bfitting\b", "yukta": r"\bfitting\b", "upapadyate": r"\bpossible\b", "upapanna": r"\bpossible\b", "vidyate": r"\bfound\b",
         "prasajyate": r"\bfollows?\b|\bfollowed\b|\bwould follow\b", "prasakta": r"\bfollow", "sidhyati": r"\bestablish", "saṃbhavati": r"\bc[ao]mes? to be\b|\bcoming to be\b|\bcame to be\b",
         "gamyate": r"\btravers"}
SURFACE = {r"^an?upādāya$|^upādāya$": r"\btak(?:ing|es?|en) up\b|\btook up\b"}
FORBIDDEN = ["tenable", "dissatisfaction", "condition", "entail", "enlighten", "noble", "aggregate", "clinging", "perception", "element", "without an extreme",
             "having an end", "intrinsically", "Śāstṛ", "Jina"]
OVERRIDE = {"duḥkha": "suffering", "duḥkhaskandha": "collection of suffering"}


def read_glossary(path: str) -> dict[str, str]:
    out = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            stem, _, rest = line.partition(":")
            gloss = rest.split("#")[0].partition("|")[0].strip()
            if gloss:
                out[stem.strip().strip("`")] = gloss
    out.update(OVERRIDE)
    return out


def main() -> int:
    counts = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    lines = dict(re.match(r"^(\d+\.\d+) (.*)$", l).groups() for l in Path(sys.argv[2]).read_text(encoding="utf-8").split("\n") if l.strip())
    verse_of = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
    glossary = read_glossary(sys.argv[4])
    paras = {}
    for u in counts:
        if u["kind"] == "heading":
            continue
        p = paras.setdefault(u["n"].split(".")[0], {"units": [], "counts": {}, "words": []})
        p["units"].append(u["n"])
        p["words"] += u["words"]
        for s, k in u["counts"].items():
            p["counts"][s] = p["counts"].get(s, 0) + k
    nouns, verbs, forb = [], [], []
    for p in paras.values():
        text = " ¦ ".join(lines[n] for n in p["units"])
        verse = verse_of.get(p["units"][0], {}).get("verse", "")
        for stem in p["counts"]:
            g = glossary.get(stem)
            if g and not re.search(r"(?<![\w])" + r"[\s-]+".join(map(re.escape, g.split())), text, re.I):
                nouns.append(f"- {verse} `{stem}` ({g}): {text}")
        for w in p["words"]:
            want = VERBS.get(w["lemma"])
            for pat, rx in SURFACE.items():
                if re.search(pat, w["surface"].lower().replace("â", "ā").replace("ô", "o")):
                    want = rx
            if want and not re.search(want, text, re.I):
                verbs.append(f"- {verse} `{w['surface']}` ({w['lemma']}): {text}")
        for bad in FORBIDDEN:
            if re.search(r"\b" + re.escape(bad), text, re.I):
                forb.append(f"- {verse} \"{bad}\": {text}")
    out = ["# The corrected lines against the author's rulings", "", f"## A ruled noun stands in the verse and its rendering is in neither line ({len(nouns)})", ""] + nouns
    out += ["", f"## A ruled verb stands in the verse and its rendering is in neither line ({len(verbs)})", ""] + verbs
    out += ["", f"## A word the rules forbid or replace ({len(forb)})", ""] + forb
    Path(sys.argv[5]).write_text("\n".join(out) + "\n", encoding="utf-8")
    print(len(nouns), "nouns;", len(verbs), "verbs;", len(forb), "forbidden words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
