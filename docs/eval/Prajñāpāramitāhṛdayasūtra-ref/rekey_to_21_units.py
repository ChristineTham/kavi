"""The frozen reference Stage 2 (stage2.json) and Stage 3 (stage3.txt) are keyed to the 22 units that kavi's segmenter made when they were written:
it cut the sentence `bodhisattvasya(śca ?) prajñāpāramitāmāśritya viharati cittāvaraṇaḥ` in two at the question mark of the editor's query.
The segmenter is mended (a sentence end inside a bracket that closes later is no sentence end), so kavi now makes 21 units: old 8.1 and 8.2 are the
new 8.1, and old 8.3 and 8.4 are the new 8.2 and 8.3. This script writes DERIVED copies for the new numbering; the frozen files are not touched.
  stage3.units21.txt   the lines of old 8.1 and 8.2 joined as the new 8.1; old 8.3, 8.4 renumbered 8.2, 8.3
  stage2.units21.json  the writer's answers without the old 8.x units (those units fall back to the lexicon's first reading when read; the reviewed
                       reference lines of these units are in stage2.reference.md)
Run from the repository root.
"""
import json
from pathlib import Path

REF = Path("docs/eval/Prajñāpāramitāhṛdayasūtra-ref")
OLD_TO_NEW = {"8.3": "8.2", "8.4": "8.3"}
lines, joined = [], False
for line in (REF / "stage3.txt").read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    number, _, text = line.partition(" ")
    if number == "8.1":
        first = text
    elif number == "8.2":
        lines.append(f"8.1 {first} {text}")
    else:
        lines.append(f"{OLD_TO_NEW.get(number, number)} {text}")
(REF / "stage3.units21.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
data = json.loads((REF / "stage2.json").read_text(encoding="utf-8"))
data["units"] = [u for u in data["units"] if not str(u["n"]).startswith("8.")]
(REF / "stage2.units21.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(lines), "lines in stage3.units21.txt;", len(data["units"]), "units kept in stage2.units21.json")
