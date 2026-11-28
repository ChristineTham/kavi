#!/usr/bin/env python3
"""The words of a text that carry NO junction mark and that the lexicon nevertheless cuts into two or more words (a sandhi split with no reading of the whole).
In an edition that marks its vowel junctions, an unmarked word is one word or a compound: a cut at a vowel junction there contradicts the edition.

  uv run python unmarked_splits.py TEXT.md [--data-dir data] > report.txt"""
import re
import sys
from collections import Counter
from pathlib import Path

from kavi.language import junction_marked
from kavi.sanskrit import SanskritLexicon

V = "aāiīuūṛṝḷeo"


def main() -> int:
    text = Path(sys.argv[1]).read_text(encoding="utf-8")
    body = text.split("---", 2)[2] if text.startswith("---") else text
    words = re.findall(r"[A-Za-zĀāĪīŪūṂṃṀṁṄṅÑñṬṭḌḍṆṇḶḷṚṛṜṝḸḹŚśṢṣḤḥÂâÎîÛûÊêÔô’‘']+", body)
    count = Counter(w.lower() for w in words if not re.search("[âîûêôÂÎÛÊÔ]", w))
    lex = SanskritLexicon(Path(sys.argv[sys.argv.index("--data-dir") + 1]) if "--data-dir" in sys.argv else Path("data"))
    lex.junction_marks = junction_marked(text)
    rows = []
    for w, n in sorted(count.items()):
        a = lex.analyse(w)
        if a.headwords or not a.splits:
            if not a.headwords and not a.splits:
                rows.append(("NOT READ", n, w, ""))
            continue
        s = a.splits[0]
        if getattr(s, "source", "") != "sandhi":
            continue
        vowel = any(l[-1:] in V and r[:1] in V for l, r in zip(s.parts, s.parts[1:]))
        rows.append(("vowel junction" if vowel else "consonant junction", n, w, " + ".join(s.parts)))
    kinds = Counter(r[0] for r in rows)
    print(f"{len(count)} distinct unmarked words; cut into words by the lexicon: {dict(kinds)}")
    for kind, n, w, parts in sorted(rows):
        print(f"{kind:18} {n:3} {w:34} {parts}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
