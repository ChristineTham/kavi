#!/usr/bin/env python3
"""The author's house form for the terms kept in Sanskrit, put on the final lines.

  python3 terms.py TERM_COUNTS.json LINES.json UNIT_VERSE.json GLOSSARY.txt OUT.json REPORT.md [OVERRIDES.json]

`LINES.json` is the kept `stage3.json` of a page build in which the glossary ruled no term (every line plain English); `TERM_COUNTS.json` says which
ruled terms stand in each unit (kavi's own count); `UNIT_VERSE.json` gives each unit's verse and the gloss the author's page gives `dharma` there;
`GLOSSARY.txt` is kavi's Sanskrit glossary (a longer rendering that holds a kept term's rendering, "taker of fuel", is not that term).

The rules are the author's (buddhavacana `tools/mmk/BRIEF.md`, rule 3, and the page itself):

- each kept term that stands in a unit is written in place of its English rendering, in backticks: with the English in parentheses at its first
  occurrence in each chapter (a heading of the text starts a chapter) and in backticks alone after that; the plural with -s; a capital where the
  English had one;
- a rendering is replaced only as often as the term stands in the verse (the two half-verses together: a sentence often runs over the line, and a
  word of the second half is rendered in the first); where it occurs more often, nothing is replaced and the verse is listed for a decision by hand
  (`OVERRIDES.json`: unit -> the line as it is to stand, the terms written in backticks and no glosses);
- `dharma` and `adharma` ("non-dharma" in kavi's lines) stand in backticks wherever the line has the word, with the gloss the author's page gives in
  that verse (by context: phenomenon, teaching, merit …), at a chapter's first occurrence and wherever the page glosses it again;
- "the Tathāgata" is `tathāgata` (thus-gone one)."""
import json
import re
import sys
from pathlib import Path

KEPT = {"śūnyatā": "emptiness", "svabhāva": "intrinsic nature", "parabhāva": "extrinsic nature", "pratītyasamutpāda": "contingent coarising",
        "nirvāṇa": "extinguishment", "saṃsāra": "cycle of rebirth", "skandha": "collection", "dhātu": "component", "āyatana": "sense base",
        "karman": "action", "kleśa": "defilement", "saṃskṛta": "constructed", "asaṃskṛta": "unconstructed", "saṃskāra": "mental construction",
        "prapañca": "proliferation", "saṃvṛti": "convention", "paramārtha": "ultimate", "āryasatya": "realisation", "upādāna": "fuel",
        "prajñapti": "designation", "vyavahāra": "convention", "tattva": "reality", "dṛṣṭi": "view", "vijñāna": "consciousness",
        "nāmarūpa": "phenomenal objects", "avidyā": "ignorance", "tṛṣṇā": "craving", "bhava": "existence", "jāti": "birth",
        "jarāmaraṇa": "ageing and death", "duḥkha": "suffering", "prajñā": "wisdom"}
COMPOUNDS: dict[str, tuple[str, ...]] = {}                 # a ruled compound of kept terms that counts for each (none: duḥkhaskandha is the author's plain "mass of suffering")
NO_PLURAL = {"nāmarūpa", "āryasatya"}                       # written in the singular whatever the English: the author's page has "the four `āryasatya` (realisations)"
WITH_THE = {"saṃsāra"}                                      # "the cycle of rebirth" is `saṃsāra`, without the article
VOWELS = "aāiīuūṛṝeo"
MARK = re.compile(r"`([^`]+)`⟦([^⟧]*)⟧")


def phrase(gloss: str) -> str:
    return r"[\s-]+".join(re.escape(w) for w in gloss.split())


def spans(pattern: str, text: str) -> list[tuple[int, int]]:
    return [(m.start(), m.end()) for m in re.finditer(pattern, text, re.I)]


def inside(pos: int, where: list[tuple[int, int]]) -> bool:
    return any(a <= pos < b for a, b in where)


def article(text: str) -> str:
    """a / an before a term in backticks, by the term's first letter."""
    def fix(m: re.Match) -> str:
        want = "an" if m.group(2)[0].lower() in VOWELS else "a"
        return (want.capitalize() if m.group(1)[0].isupper() else want) + " `" + m.group(2)
    return re.sub(r"\b([Aa]n?) `([^`])", fix, text)


def read_glossary(path: str) -> dict[str, str]:
    out = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            stem, _, rest = line.partition(":")
            gloss = rest.split("#")[0].partition("|")[0].strip()
            if gloss:
                out[stem.strip().strip("`")] = gloss
    return out


def main() -> int:
    counts = {u["n"]: u for u in json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))}
    lines = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    verse_of = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
    glossary = read_glossary(sys.argv[4])
    overrides = json.loads(Path(sys.argv[7]).read_text(encoding="utf-8")) if len(sys.argv) > 7 else {}
    dharma_by_verse: dict[str, dict[str, str]] = {}
    for info in verse_of.values():
        dharma_by_verse.setdefault(info["verse"], {}).update(info["dharma_gloss"])
    out, more, none, firsts = [], [], [], 0
    seen: set[str] = set()
    para_counts: dict[str, dict[str, int]] = {}             # a verse's count of each ruled term: its half-verses together
    para_text: dict[str, str] = {}
    for u in lines:
        n = u["n"]
        if counts[n]["kind"] == "heading":
            continue
        p = n.split(".")[0]
        tally = para_counts.setdefault(p, {})
        for stem, k in counts[n]["counts"].items():
            tally[stem] = tally.get(stem, 0) + k
        para_text[p] = (para_text.get(p, "") + " ¦ " + (overrides.get(n) or u["final"])).strip(" ¦")
    for tally in para_counts.values():
        for comp, parts in COMPOUNDS.items():
            for part in parts:
                if comp in tally:
                    tally[part] = tally.get(part, 0) + tally[comp]
    reported: set[tuple[str, str]] = set()
    for u in lines:
        n, text = u["n"], u["final"]
        info = counts[n]
        if info["kind"] == "heading":
            if n != "0.1":
                seen = set()                                 # a chapter begins: every kept term is glossed again at its first occurrence
            out.append({"n": n, "final": text})
            continue
        para = n.split(".")[0]
        c = para_counts[para]
        whole = para_text[para]
        verse = verse_of.get(n, {}).get("verse", "")

        def found(gloss: str, stem: str, where: str) -> list[re.Match]:
            held = [s for other, g in glossary.items() if other != stem and c.get(other) and gloss.lower() in g.lower() and g.lower() != gloss.lower()
                    and other not in COMPOUNDS for s in spans(r"(?<![\w-])" + phrase(g) + r"(?:e?s)?(?![\w-])", where)]
            held += spans(r"`[^`]+`(?:⟦[^⟧]*⟧)?", where)
            return [m for m in re.finditer(r"(?<![\w`-])(" + phrase(gloss) + r")(s|es)?(?![\w`-])", where, re.I) if not inside(m.start(), held)]
        if n in overrides:
            def default(m: re.Match) -> str:
                term = m.group(1)
                stem = term[0].lower() + term[1:]
                plural = stem not in KEPT and stem.endswith("s") and stem[:-1] in KEPT
                stem = stem[:-1] if plural else stem
                if stem in KEPT:
                    return f"`{term}`⟦{KEPT[stem] + ('s' if plural and stem not in NO_PLURAL else '')}⟧"
                return m.group(0)
            text = re.sub(r"`([^`]+)`(?!⟦)", default, overrides[n])
        else:
            for stem, gloss in KEPT.items():
                want = c.get(stem, 0)
                if not want:
                    continue
                in_verse = len(found(gloss, stem, whole))
                if not in_verse:
                    if (para, stem) not in reported:
                        none.append((para, verse, stem, gloss, whole))
                        reported.add((para, stem))
                    continue
                if in_verse > want:
                    if (para, stem) not in reported:
                        more.append((para, verse, stem, gloss, want, in_verse, whole))
                        reported.add((para, stem))
                    continue
                hits = found(gloss, stem, text)
                for m in reversed(hits):
                    term = stem + ("s" if m.group(2) and stem not in NO_PLURAL else "")
                    start, english, capital = m.start(), m.group(0).lower(), m.group(1)[0].isupper()
                    the = re.search(r"\b([Tt]he) $", text[:start]) if stem in WITH_THE else None
                    if the:
                        start, capital = the.start(), the.group(1)[0].isupper()      # "the cycle of rebirth" is `saṃsāra` (cycle of rebirth)
                    if capital:
                        term = term[0].upper() + term[1:]
                    text = text[:start] + f"`{term}`⟦{english}⟧" + text[m.end():]
            if any("tathāgata" in (w["lemma"].lower(), *[x.lower() for x in w["members"]]) for w in info["words"]):
                text = re.sub(r"(?<![\w`-])Tathāgata(s)?(?![\w`-])", lambda m: f"`tathāgata{m.group(1) or ''}`⟦thus-gone one{m.group(1) or ''}⟧", text)
        if c.get("dharma") or c.get("adharma") or c.get("saddharma"):
            text = re.sub(r"(?<![\w`-])non-dharma(s)?(?![\w`-])", lambda m: f"`adharma{m.group(1) or ''}`⟦?⟧", text, flags=re.I)
            text = re.sub(r"(?<![\w`-])dharma(s)?(?![\w`-])", lambda m: f"`dharma{m.group(1) or ''}`⟦?⟧", text, flags=re.I)
            text = re.sub(r"(?<=\w )True (?=`dharma)", "true ", text)          # "the True Dharma" is the author's "the true `dharma`"

        def gloss_once(m: re.Match) -> str:
            nonlocal firsts
            term, english = m.group(1), m.group(2)
            low = term.lower()
            if low.rstrip("s") in ("dharma", "adharma"):
                key = low.rstrip("s")
                page = dharma_by_verse.get(verse, {})
                said = page.get(low) or page.get(key) or page.get(key + "s")
                if said and (key not in seen or (key, said) not in seen):       # a first occurrence in the chapter, or the page glosses it again in another sense
                    seen.update({key, (key, said)})
                    firsts += 1
                    return f"`{low}` ({said})"
                if key not in seen:
                    seen.add(key)
                    firsts += 1
                    return f"`{low}` ({ {'dharma': 'phenomenon', 'adharma': 'demerit'}[key] if not low.endswith('s') else {'dharma': 'phenomena', 'adharma': 'demerits'}[key] })"
                return f"`{low}`"
            key = low[:-1] if low not in KEPT and low != "tathāgata" and low.endswith("s") else low
            if key in seen:
                return f"`{term}`"
            seen.add(key)
            firsts += 1
            return f"`{term}` ({english})"
        text = MARK.sub(gloss_once, text)
        out.append({"n": n, "final": article(text)})
    Path(sys.argv[5]).write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    rep = ["# The kept terms put in their house form: what could not be done by rule", "",
           f"{len(more)} places where a rendering occurs more often in the line than its term stands in the unit (nothing replaced there: decided by hand in `overrides.json`):", ""]
    rep += [f"- {n} ({v}) `{stem}` ({gloss}): stands {want}, the English {have} times: {text}" for n, v, stem, gloss, want, have, text in more]
    rep += ["", f"{len(none)} places where a kept term stands in the unit and its rendering is not in the line (the term is said otherwise there):", ""]
    rep += [f"- {n} ({v}) `{stem}` ({gloss}): {text}" for n, v, stem, gloss, text in none]
    Path(sys.argv[6]).write_text("\n".join(rep) + "\n", encoding="utf-8")
    print(len(more), "ambiguous;", len(none), "without the rendering;", "glossed first uses:", firsts)
    return 0


if __name__ == "__main__":
    sys.exit(main())
