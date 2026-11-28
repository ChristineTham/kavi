"""G3 (Stage 2 part): compare the method's reference Stage 2 (stage2.reference.md, the reviewed lines 2 and 3) with the author's own hand-corrected
interlinear of the Heart Sūtra (author-interlinear.json; another edition, so only words with the same lemma are compared).

Words are aligned as sequences over the whole text by their lemma (the member list of a compound, else the lemma in brackets); aligned words
are compared by their full symbols (line 2). Prints the counts and every difference. Run from the repository root.
"""
import difflib
import json
import re
from pathlib import Path

REF = Path("docs/eval/Prajñāpāramitāhṛdayasūtra-ref")
UNIT_RE = re.compile(r"^### Segment (\S+)\s*$")
WORD_RE = re.compile(r"^- (\d+)\. (.+?) → (.+?) “(.*)”\s*$")


def lemma(symbols: str) -> str:
    m = re.search(r"🆎\(([^()]*)\)|\(([^()]*)\)\s*$", symbols)
    return (m.group(1) or m.group(2) or "").strip() if m else symbols


mine, unit = [], None
for line in (REF / "stage2.reference.md").read_text(encoding="utf-8").splitlines():
    m = UNIT_RE.match(line)
    if m:
        unit = m.group(1)
    m = WORD_RE.match(line)
    if m and unit:
        mine.append({"unit": unit, "surface": m.group(2), "symbols": m.group(3), "gloss": m.group(4), "lemma": lemma(m.group(3))})
author = []
for u in json.loads(Path("docs/eval/Prajñāpāramitāhṛdayasūtra-loops/author-reference/author-interlinear.json").read_text(encoding="utf-8"))["units"]:
    for w in u["words"]:
        author.append({"unit": u["n"], "surface": w["word"] or "", "symbols": w["analysis"], "gloss": w["gloss"], "lemma": lemma(w["analysis"])})
sm = difflib.SequenceMatcher(None, [w["lemma"] for w in mine], [w["lemma"] for w in author], autojunk=False)
same = differ = 0
rows = []
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for x, y in zip(mine[i1:i2], author[j1:j2]):
            if x["symbols"] == y["symbols"]:
                same += 1
            else:
                differ += 1
                rows.append(f"- {x['unit']} `{x['surface']}`: reference {x['symbols']} “{x['gloss']}”; author's (unit {y['unit']}) {y['symbols']} “{y['gloss']}”")
print(f"reference words {len(mine)}, author's words {len(author)}; same lemma and aligned: {same + differ}; identical symbols: {same}; symbols differ: {differ}")
print("\n".join(rows))
