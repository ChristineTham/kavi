#!/usr/bin/env python3
"""Do the units of the old and the new layout of the source file have the same words for Stage 2? (The recorded Stage 2 numbers a unit's words and
names each word's reading by its place in the lexicon's list, so both must be unchanged.)

  uv run python tokens_same.py OLD.md NEW.md"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kavi_api import translator, units_of             # noqa: E402
from kavi.interlinear import analyse_tokens           # noqa: E402


def words(tr, text):
    out = []
    for u in units_of(tr, text):
        if hasattr(tr.dpd, "junction_marks"):
            pass
        toks = u.tokens or analyse_tokens(tr.dpd, u.masked or u.source)
        out.append((u.number, [(t.surface, t.punct, [c.symbols() for c in t.candidates]) for t in toks]))
    return out


def main() -> int:
    a = words(translator(), Path(sys.argv[1]).read_text(encoding="utf-8"))
    b = words(translator(), Path(sys.argv[2]).read_text(encoding="utf-8"))
    bad = [(x[0], y[0]) for x, y in zip(a, b) if [w for w in x[1] if not w[1]] != [w for w in y[1] if not w[1]]]
    print(len(a), len(b), "units;", len(bad), "whose words or readings differ:", bad[:10])
    for x, y in zip(a, b):
        if (x[0], y[0]) in bad[:3]:
            print("  old", x[0], [(w[0], len(w[2])) for w in x[1]])
            print("  new", y[0], [(w[0], len(w[2])) for w in y[1]])
    return 1 if bad or len(a) != len(b) else 0


if __name__ == "__main__":
    sys.exit(main())
