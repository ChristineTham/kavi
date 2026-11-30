#!/usr/bin/env python3
"""Which of the author's kept terms stand in each unit, and how often: counted by kavi's own code from the words of the unit as Stage 2 read them.

  uv run python term_counts.py SOURCE.md STAGE2.json OUT.json

A word that is itself a ruled term stands for that term alone; any other word stands for the ruled terms among its compound members
(`Translator._term_counts`, with the shipped glossary, so that `sva + bhāva` is svabhāva and not bhāva). `dharma`, which the glossary leaves to the
context, is counted where a word is dharma or has it as a member."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kavi_api import translator, units_of             # noqa: E402
from kavi.interlinear import token_terms              # noqa: E402

CONTEXT = ("dharma", "adharma")


def main() -> int:
    tr = translator()
    text = Path(sys.argv[1]).read_text(encoding="utf-8")
    units = units_of(tr, text)
    tr.stage2(units, text, answers_from=Path(sys.argv[2]).read_text(encoding="utf-8"))
    glossary = tr.s.glossary_map
    out = []
    for u in units:
        counts = tr._term_counts(u, glossary) if u.tokens else {}
        for t in u.tokens:
            if t.punct:
                continue
            head = t.parse.headword
            stems = {head.stem.replace("ṁ", "ṃ")} if head is not None else set()
            stems |= token_terms(t, glossary)
            for s in CONTEXT:
                if s in stems and not (s == "dharma" and "adharma" in stems and head is not None and head.stem == "adharma"):
                    counts[s] = counts.get(s, 0) + 1
        words = [{"surface": t.surface, "lemma": t.parse.lemma, "members": list(t.parse.members), "gloss": t.gloss} for t in u.tokens if not t.punct]
        out.append({"n": u.number, "kind": u.block.kind, "source": u.source, "counts": counts, "words": words})
    Path(sys.argv[3]).write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    total = {}
    for u in out:
        for s, c in u["counts"].items():
            total[s] = total.get(s, 0) + c
    print(len(out), "units;", len(total), "ruled terms stand in the text:", dict(sorted(total.items(), key=lambda x: -x[1])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
