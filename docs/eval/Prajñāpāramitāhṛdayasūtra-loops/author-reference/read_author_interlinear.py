"""G1: read the author's corrected Heart Sūtra interlinear (the buddhavacana site's Heart page, tab "Interlinear") into JSON.

The page translates Jayarava Attwood's revised edition of the text, NOT the dsbc text kavi is calibrated on, so the units and some words
differ. The JSON keeps each unit's source line, each word's analysis token (the textbook's symbols with the lemma in brackets) and its
gloss, and the author's English line, so that a reviewer can use it as a partial reference for the words the two editions share.
Usage (from the repo root): python3 read_author_interlinear.py  (reads author-heart-page.mdx beside it; writes author-interlinear.json)
"""
import json
import re
from pathlib import Path

here = Path(__file__).resolve().parent
page = (here / "author-heart-page.mdx").read_text(encoding="utf-8")
tab = re.search(r'<TabItem label="Interlinear">\n(.*?)</TabItem>', page, re.S).group(1)
units = []
for block in re.split(r"\n\s*\n", tab.strip()):
    lines = [ln.rstrip() for ln in block.split("\n") if ln.strip()]
    m = re.match(r"^(\d+\.\d+) (.*?)\s*$", lines[0])
    if not m or len(lines) < 4:
        continue
    n, source = m.group(1), m.group(2)
    analysis = lines[1].split()
    glosses = [g.strip() for g in lines[2].split(" | ")]
    english = " ".join(lines[3:])
    words_src = source.replace("||", "").replace("|", "").split()
    words = []
    for i, tok in enumerate(analysis):
        lemma = re.findall(r"\(([^()]*)\)", tok)
        words.append({"n": i + 1,
                      "word": words_src[i] if len(words_src) == len(analysis) else None,
                      "analysis": tok,
                      "lemma": lemma[-1] if lemma else "",
                      "gloss": glosses[i] if len(glosses) == len(analysis) else None})
    units.append({"n": n, "source": source, "words": words, "english": english,
                  "tokens_match_glosses": len(glosses) == len(analysis), "source_words_match_tokens": len(words_src) == len(analysis)})
out = {"about": "the author's corrected interlinear of the Heart Sūtra (buddhavacana, src/content/docs/Sanskrit Texts/heart.mdx, tab Interlinear), "
                "on Jayarava Attwood's revised edition: a different edition from the dsbc text kavi is calibrated on",
       "units": units}
(here / "author-interlinear.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(units), "units;", sum(len(u["words"]) for u in units), "words;",
      "unit(s) whose symbol and gloss counts differ:", [u["n"] for u in units if not u["tokens_match_glosses"]],
      "; unit(s) whose source words and tokens differ in number:", [u["n"] for u in units if not u["source_words_match_tokens"]])
