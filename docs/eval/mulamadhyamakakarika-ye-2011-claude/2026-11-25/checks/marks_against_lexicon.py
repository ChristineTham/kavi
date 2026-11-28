#!/usr/bin/env python3
"""Every word of a text that carries a circumflexed sandhi vowel: does the lexicon, reading the word in its plain spelling, cut it where the edition marks the junction?

  uv run python marks_against_lexicon.py TEXT.md [--data-dir data] [--marked] > report.txt

For each distinct marked word: the cuts the marks allow (each mark: what the first word may end in, what the second may begin with), the lexicon's own reading,
and whether that reading is one of the allowed cuts. No model runs."""
import itertools
import re
import sys
from collections import Counter
from pathlib import Path

from kavi.sanskrit import SanskritLexicon

MARK = re.compile(r"(aî|âi|âî|aû|âu|âû|[âîûêô])")
ENDS = {"â": (("a", "ā"), ("a", "ā")), "î": (("i", "ī"), ("i", "ī")), "û": (("u", "ū"), ("u", "ū")), "ê": (("a", "ā"), ("i", "ī")), "ô": (("a", "ā"), ("u", "ū")),
        "ai": (("a", "ā"), ("e", "ai")), "au": (("a", "ā"), ("o", "au"))}


def kind(mark: str) -> str:
    return "ai" if mark in ("aî", "âi", "âî") else "au" if mark in ("aû", "âu", "âû") else mark


def cuts(word: str) -> list[list[str]]:
    bits = MARK.split(word)
    segs, marks = bits[0::2], [kind(m) for m in bits[1::2]]
    options = []
    for k, m in enumerate(marks):
        lefts, rights = ENDS[m]
        opts = [(l, r, 0) for l in lefts for r in rights]
        nxt = segs[k + 1]
        if m == "â" and nxt[:1] == "r" and nxt[1:2] and nxt[1] not in "aāiīuūṛeo":
            opts += [(l, "ṛ", 1) for l in lefts]                    # a + ṛ -> ar
        options.append(opts)
    out = []
    for combo in itertools.product(*options):
        parts, carry = [], ""
        for k, seg in enumerate(segs):
            skip = combo[k - 1][2] if k else 0
            left = combo[k][0] if k < len(combo) else ""
            parts.append(carry + seg[skip:] + left)
            carry = combo[k][1] if k < len(combo) else ""
        out.append(parts)
    return out


def main() -> int:
    src = Path(sys.argv[1])
    data = Path(sys.argv[sys.argv.index("--data-dir") + 1]) if "--data-dir" in sys.argv else Path("data")
    text = src.read_text(encoding="utf-8")
    body = text.split("---", 2)[2] if text.startswith("---") else text
    words = re.findall(r"[A-Za-zĀāĪīŪūṂṃṀṁṄṅÑñṬṭḌḍṆṇḶḷṚṛṜṝḸḹŚśṢṣḤḥÂâÎîÛûÊêÔô’‘']+", body)
    count = Counter(w.lower().strip("’‘'") if not w.startswith("’") else "a" + w.lower().strip("’‘'") for w in words if re.search("[âîûêôÂÎÛÊÔ]", w))
    lex = SanskritLexicon(data)
    lex.junction_marks = "--marked" in sys.argv          # the lexicon obeys the marks (the rule of 2026-11-28); without it, it reads the plain spelling
    agree = differ = one = unknown = 0
    lines = []
    for w, n in sorted(count.items(), key=lambda x: (-x[1], x[0])):
        allowed = cuts(w)
        a = lex.analyse(w)
        if a.headwords:
            h = a.headwords[0]
            reading, verdict = f"ONE WORD {h.stem} [{h.pos}] {h.compound_construction or h.construction or ''}".strip(), "one-word"
            one += 1
        elif a.splits:
            parts = lex._flatten(a.splits[0].parts) if hasattr(lex, "_flatten") else a.splits[0].parts
            reading = " + ".join(a.splits[0].parts) + f" ({a.splits[0].kind if hasattr(a.splits[0], 'kind') else ''})"
            if a.splits[0].parts in allowed or parts in allowed:
                verdict = "agree"
                agree += 1
            else:
                verdict = "DIFFER"
                differ += 1
        else:
            reading, verdict = "not read", "UNKNOWN"
            unknown += 1
        lines.append(f"{verdict:9} {n:3} {w:34} lexicon: {reading}")
    print(f"{len(count)} distinct marked words ({sum(count.values())} places): agree {agree}, differ {differ}, read as one word {one}, not read {unknown}")
    print("\n".join(sorted(lines, key=lambda s: (s.startswith('agree'), s))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
