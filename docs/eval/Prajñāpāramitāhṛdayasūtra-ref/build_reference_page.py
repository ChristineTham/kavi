"""Build the reference translation page of the Heart Sūtra: the frozen reference Stage 3's lines (stage3.units21.txt: the writer's words) grouped into the
source's paragraphs (unit N.k belongs to paragraph N), with no convention applied after the model's words: the standard for accuracy and comprehensibility.
`final-run/plain.md` is the same lines after kavi's house conventions (first-use `term` (gloss) wrapping and the rest), as a model's final page has them.
Run from the repository root; writes docs/eval/Prajñāpāramitāhṛdayasūtra-ref.md
"""
from pathlib import Path

REF = Path("docs/eval/Prajñāpāramitāhṛdayasūtra-ref")
paragraphs: dict[str, list[str]] = {}
for line in (REF / "stage3.units21.txt").read_text(encoding="utf-8").splitlines():
    if line.strip():
        number, _, text = line.partition(" ")
        paragraphs.setdefault(number.split(".")[0], []).append(text.strip())
out = ["---", "title: Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā]", "---", "",
       "<!-- The reference translation (Stage 3 of the reference, reviewed and frozen 2026-11-14): the writer's lines as written, grouped into the paragraphs of the source. -->", ""]
for key in sorted(paragraphs, key=int):
    lines = paragraphs[key]
    out.append("  \n".join(lines) if key in ("1",) else " ".join(lines))     # block 1 is the two title lines, kept on two lines
    out.append("")
Path("docs/eval/Prajñāpāramitāhṛdayasūtra-ref.md").write_text("\n".join(out), encoding="utf-8")
print(len(paragraphs), "paragraphs written")
