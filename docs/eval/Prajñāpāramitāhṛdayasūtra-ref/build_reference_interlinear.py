"""Build the reference interlinear of the Heart Sūtra: for each unit its source line, line 2 and line 3 as they should be (stage2.reference.md) and
line 4, the reference Stage 3's English (stage3.txt). Units 8.1 and 8.2 of kavi's segmentation are one sentence (the reference Stage 2 has them
as one unit), so the reference unit 8.1 takes the English of lines 8.1 and 8.2 of stage3.txt, 8.2 takes 8.3 and 8.3 takes 8.4.
Run from the repository root:  python3 docs/eval/Prajñāpāramitāhṛdayasūtra-ref/build_reference_interlinear.py
Writes docs/eval/Prajñāpāramitāhṛdayasūtra-ref/interlinear.md
"""
import re
from pathlib import Path

REF = Path("docs/eval/Prajñāpāramitāhṛdayasūtra-ref")
UNIT_RE = re.compile(r"^### Segment (\S+)\s*$")
WORD_RE = re.compile(r"^- (\d+)\. (.+?) → (.+?) “(.*)”\s*$")
LINES_OF = {"8.1": ["8.1", "8.2"], "8.2": ["8.3"], "8.3": ["8.4"]}           # reference unit -> lines of stage3.txt

units, current = [], None
for line in (REF / "stage2.reference.md").read_text(encoding="utf-8").splitlines():
    m = UNIT_RE.match(line)
    if m:
        current = {"n": m.group(1), "source": "", "words": []}
        units.append(current)
    elif current is not None and line.startswith("> ") and not current["source"]:
        current["source"] = line[2:]
    else:
        m = WORD_RE.match(line)
        if m and current is not None:
            current["words"].append((m.group(3), m.group(4)))
english = {}
for line in (REF / "stage3.txt").read_text(encoding="utf-8").splitlines():
    if line.strip():
        number, _, text = line.partition(" ")
        english[number] = text.strip()
out = ["# Reference interlinear: Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā]", "",
       "Line 1 the source, line 2 the grammar and line 3 the glosses as the reviewed reference Stage 2 has them (`stage2.reference.md`), line 4 the reference "
       "Stage 3's English (`stage3.txt`). Built by `build_reference_interlinear.py`.", ""]
for u in units:
    parts = [english[k] for k in LINES_OF.get(u["n"], [u["n"]])]
    out += [f"{u['n']} {u['source']}  ", " ".join(s for s, _ in u["words"]) + "  ", " | ".join(g for _, g in u["words"]) + "  ", " ".join(parts), ""]
(REF / "interlinear.md").write_text("\n".join(out), encoding="utf-8")
print(len(units), "units written to", REF / "interlinear.md")
