#!/usr/bin/env python3
"""The word-by-word analysis of kavi's interlinear page against the author's (checked by hand), verse by verse.

  python3 words.py ALIGNED.json OUT.json SUMMARY.md

A verse's words are lined up by their lemma (the last bracket of a token: the lemma, or a compound's members). For each pair the symbols (line 2) and
the gloss (line 3) are compared. Writes every pair, and a summary: how many words agree in symbols, the differences by kind, and for each lemma the
glosses the two pages give it where they differ."""
import collections
import difflib
import json
import re
import sys
from pathlib import Path

LAST_RE = re.compile(r"\(([^()]*)\)(?!.*\()")


def lemma(tok: str) -> str:
    m = LAST_RE.search(tok)
    return (m.group(1) if m else tok).lower().replace("ṁ", "ṃ")


def split(tokens: str, glosses: str):
    t = tokens.split()
    g = [x.strip() for x in glosses.split(" | ")] if glosses.strip() else []
    return t, g


def plain(g: str) -> str:
    g = re.sub(r"`([^`]*)`\s*\(([^()]*)\)", r"\2", g.lower()).replace("`", "")
    g = re.sub(r"^(?:the|a|an)\s+", "", g.strip())
    return re.sub(r"\s+", " ", g).strip(" .,;:—-")


def main() -> int:
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    rows, uneven = [], []
    stat = collections.Counter()
    by_lemma = collections.defaultdict(lambda: [collections.Counter(), collections.Counter()])
    sym_diff = collections.Counter()
    for v in data["verses"]:
        if v["author"] is None:
            continue
        kt, kg = [], []
        for s, g in zip(v["symbols"], v["glosses"]):
            t, gg = split(s, g)
            if len(t) != len(gg):
                uneven.append((v["verse"], "kavi", len(t), len(gg)))
            kt += t
            kg += gg + [""] * (len(t) - len(gg))
        at, ag = split(v["author"]["il"]["tokens"], v["author"]["il"]["glosses"])
        if len(at) != len(ag):
            uneven.append((v["verse"], "author", len(at), len(ag)))
            ag += [""] * (len(at) - len(ag))
        stat["kavi words"] += len(kt)
        stat["author words"] += len(at)
        sm = difflib.SequenceMatcher(None, [lemma(x) for x in kt], [lemma(x) for x in at], autojunk=False)
        pairs = []
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                for i, j in zip(range(i1, i2), range(j1, j2)):
                    pairs.append((kt[i], kg[i], at[j], ag[j], "lemma"))
            elif i2 - i1 == j2 - j1:                           # as many words on both sides: the same words read otherwise
                for i, j in zip(range(i1, i2), range(j1, j2)):
                    pairs.append((kt[i], kg[i], at[j], ag[j], "other lemma"))
            else:
                pairs.append((" ".join(kt[i1:i2]), " | ".join(kg[i1:i2]), " ".join(at[j1:j2]), " | ".join(ag[j1:j2]), "other division"))
        for k_tok, k_gl, a_tok, a_gl, how in pairs:
            if how == "other division":
                stat["places divided otherwise"] += 1
            else:
                stat["words lined up"] += 1
                if how == "other lemma":
                    stat["another lemma"] += 1
                elif k_tok == a_tok:
                    stat["same symbols"] += 1
                else:
                    stat["same lemma, other symbols"] += 1
                    ks, as_ = k_tok[:k_tok.rfind("(")], a_tok[:a_tok.rfind("(")]
                    sym_diff[(ks, as_)] += 1
                if how == "lemma":
                    key = lemma(a_tok)
                    by_lemma[key][0][plain(k_gl)] += 1
                    by_lemma[key][1][plain(a_gl)] += 1
                    if plain(k_gl) == plain(a_gl):
                        stat["same gloss (same lemma)"] += 1
            rows.append({"verse": v["verse"], "kavi": k_tok, "kavi_gloss": k_gl, "author": a_tok, "author_gloss": a_gl, "how": how})
    Path(sys.argv[2]).write_text(json.dumps(rows, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    out = ["# kavi's word analysis against the author's corrected interlinear", "",
           "`words.py` on `aligned.json`. kavi's line 2 is the model's choice of the lexicon's candidates (`run-stage2-mended/`); the author's Interlinear tab is",
           "\"kavi's word-by-word analysis in the textbook's symbols, checked by hand\" (2026-11-03, on an earlier state of the lexicon). 447 verses.", "",
           "| measure | count |", "| :--- | ---: |"]
    for k in ("kavi words", "author words", "words lined up", "same symbols", "same lemma, other symbols", "another lemma", "places divided otherwise", "same gloss (same lemma)"):
        out.append(f"| {k} | {stat[k]:,} |")
    if uneven:
        out += ["", f"Verses in which a page has not one gloss for each token: {len(uneven)} ({', '.join(f'{v} ({who}: {a} tokens, {b} glosses)' for v, who, a, b in uneven[:12])})"]
    out += ["", "## The same lemma with other symbols: the commonest differences (kavi → the author)", "", "| kavi | the author | times |", "| :--- | :--- | ---: |"]
    for (a, b), n in sym_diff.most_common(60):
        out.append(f"| `{a or '(none)'}` | `{b or '(none)'}` | {n} |")
    out += ["", "## Glosses: lemmas whose commonest gloss differs between the two pages", "", "| lemma | times | kavi's glosses | the author's glosses |", "| :--- | ---: | :--- | :--- |"]
    diff = []
    for key, (k, a) in by_lemma.items():
        n = sum(a.values())
        if n >= 2 and k.most_common(1)[0][0] != a.most_common(1)[0][0]:
            diff.append((n, key, k, a))
    for n, key, k, a in sorted(diff, key=lambda x: -x[0]):
        show = lambda c: "; ".join(f"{g} ×{m}" for g, m in c.most_common(4))
        out.append(f"| {key} | {n} | {show(k)} | {show(a)} |")
    Path(sys.argv[3]).write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out[5:16]))
    print(len(diff), "lemmas whose commonest gloss differs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
