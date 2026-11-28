"""G2: build the frozen reference Stage 2 (lines 2 and 3 of the Heart Sūtra) from the writer's answer, as kavi resolves it, and the corrections
of the independent review (reports/review-stage2.1.md), plus the author's own tokens where the author's hand-corrected interlinear (another
edition of the same sūtra) decides a convention. Every change is listed in stage2.reference.notes.md with its reason.

Reads  docs/eval/Prajñāpāramitāhṛdayasūtra-ref/stage2-run/report.md   (the writer's stage2.json resolved by kavi: kavi translate --stage2-from)
Writes docs/eval/Prajñāpāramitāhṛdayasūtra-ref/stage2.reference.md   (in the report format, so compare_stage2.py reads it)
       docs/eval/Prajñāpāramitāhṛdayasūtra-ref/stage2.reference.notes.md
Run from the repository root with `uv run python`.
"""
import re
from pathlib import Path

from kavi.interlinear import Parse

REF = Path("docs/eval/Prajñāpāramitāhṛdayasūtra-ref")
UNIT_RE = re.compile(r"^### Segment (\S+)\s*$")
WORD_RE = re.compile(r"^- (\d+)\. (.+?) → (.+?) “(.*)”\s*$")


def sym(kind="noun", lemma="", **kw) -> str:
    return Parse(kind, lemma, **kw).symbols()


# ---- read the resolved report: units in order, each with its source line and tokens
units: list[dict] = []
for line in (REF / "stage2-run" / "report.md").read_text(encoding="utf-8").splitlines():
    m = UNIT_RE.match(line)
    if m:
        units.append({"n": m.group(1), "source": "", "words": []})
        continue
    if units and line.startswith("> ") and not units[-1]["source"]:
        units[-1]["source"] = line[2:]
    m = WORD_RE.match(line)
    if m and units:
        units[-1]["words"].append({"surface": m.group(2), "symbols": m.group(3), "gloss": m.group(4)})
by_label = {u["n"]: u for u in units}
notes: list[str] = []


def word(unit: str, surface: str) -> dict:
    hits = [w for w in by_label[unit]["words"] if w["surface"] == surface]
    assert len(hits) == 1, (unit, surface, [w["surface"] for w in by_label[unit]["words"]])
    return hits[0]


def replace(unit, surface, why, symbols=None, gloss=None, new_surface=None):
    w = word(unit, surface)
    before = f"{w['symbols']} “{w['gloss']}”"
    if symbols is not None:
        w["symbols"] = symbols
    if gloss is not None:
        w["gloss"] = gloss
    if new_surface:
        w["surface"] = new_surface
    notes.append(f"- {unit} `{surface}`: {before} → {w['symbols']} “{w['gloss']}” ({why})")


def split(unit, surface, parts, why):
    ws = by_label[unit]["words"]
    i = next(k for k, w in enumerate(ws) if w["surface"] == surface)
    before = f"{ws[i]['symbols']} “{ws[i]['gloss']}”"
    ws[i:i + 1] = [{"surface": s, "symbols": y, "gloss": g} for s, y, g in parts]
    notes.append(f"- {unit} `{surface}`: {before} → " + " + ".join(f"`{s}` {y} “{g}”" for s, y, g in parts) + f" ({why})")


def merge(unit, surfaces, new_surface, symbols, gloss, why):
    ws = by_label[unit]["words"]
    i = next(k for k, w in enumerate(ws) if w["surface"] == surfaces[0])
    old = ws[i:i + len(surfaces)]
    assert [w["surface"] for w in old] == surfaces, [w["surface"] for w in old]
    ws[i:i + len(surfaces)] = [{"surface": new_surface, "symbols": symbols, "gloss": gloss}]
    notes.append(f"- {unit} " + " + ".join(f"`{w['surface']}` {w['symbols']} “{w['gloss']}”" for w in old) + f" → `{new_surface}` {symbols} “{gloss}” ({why})")


R1 = "review 1"
# 1. Śāriputra: the writer's candidate (the name, masculine vocative) is right; kavi's `_unname` rule turned it into the compound in the readable form
for u in ("4.1", "6.1", "6.2"):
    replace(u, "śāriputra", f"{R1} items 1-3, certain: the writer chose the name; kavi's `_apply_tokens` replaced it (a code fault for the Stage 2 loop)",
            symbols=sym("noun", "śāriputra", gender="masc", case="voc", number="sg"), gloss="Śāriputra")
# 2. words the dictionary offers no right candidate for: the correct reading is written in by hand
split("4.3", "tadrūpam", [("tat", sym("pron", "tad", gender="nt", case="nom", number="sg", person="3rd"), "that"),
                          ("rūpam", sym("noun", "rūpa", gender="nt", case="nom", number="sg"), "form")],
      f"{R1} item 4, certain, lexicon gap: two words, as yadrūpaṃ is two in the same sentence")
replace("6.1", "ihaṃ", f"{R1} item 5, certain, lexicon gap: a misprint of iha", symbols=sym("ind", "iha"), gloss="here")
merge("6.3", ["cakṣuḥ", "śrotraghrāṇajihvākāyamanāṃsi"], "cakṣuḥśrotraghrāṇajihvākāyamanāṃsi",
      sym("noun", "", gender="nt", case="nom", number="pl", members=["cakṣus", "śrotra", "ghrāṇa", "jihvā", "kāya", "manas"]),
      "eye, ear, nose, tongue, body and mind", f"{R1} item 6, certain, lexicon gap: one word, the compound of six")
split("6.4", "cakṣurdhāturyāvanna", [("cakṣurdhātuḥ", sym("noun", "", gender="masc", case="nom", number="sg", members=["cakṣus", "dhātu"]), "eye component"),
                                     ("yāvat", sym("ind", "yāvat"), "up to"), ("na", sym("ind", "na"), "no")],
      f"{R1} items 7-8, certain, lexicon gap: three words (the lexicon took the fused string for a woman's name)")
replace("6.4", "manodhātuḥ", f"{R1} item 16, probable: a compound is expanded, as cakṣurdhātu is in the same sentence",
        symbols=sym("noun", "", gender="masc", case="nom", number="sg", members=["manas", "dhātu"]))
replace("7.1", "jarāmaraṇakṣayo", f"{R1} item 9, certain, lexicon gap: singular, jarā+maraṇa+kṣaya (the author's own token agrees)",
        symbols=sym("noun", "", gender="masc", case="nom", number="sg", members=["jarā", "maraṇa", "kṣaya"]))
replace("7.1", "prāptitvam", f"{R1} item 17, probable: -tva is set apart once", symbols=sym("noun", "prāpti", gender="nt", case="nom", number="sg", affix="tva"))
# 3. unit 8.1 and 8.2 are one sentence cut at the question mark of the editor's query; `śca` is that query, not a word of the sūtra
w = by_label["8.1"]["words"]
assert [x["surface"] for x in w] == ["bodhisattvasya", "śca"]
notes.append(f"- 8.1 `śca` ?(śca) “and”: left out of the analysis ({R1} item 12, probable: not a word of the sūtra, the editor's query bodhisattvaśca)")
by_label["8.1"]["words"] = w[:1] + by_label["8.2"]["words"]
by_label["8.1"]["source"] = "bodhisattvasya(śca ?) prajñāpāramitāmāśritya viharati cittāvaraṇaḥ|"
units.remove(by_label["8.2"])
notes.append(f"- units 8.1 and 8.2 are one unit ({R1} item 8, certain: one sentence, cut by kavi's segmenter at the question mark of the editor's query); the later units of block 8 are renumbered 8.2 and 8.3, as kavi will label them when the segmenter is mended")
for old, new in (("8.3", "8.2"), ("8.4", "8.3")):
    by_label[old]["n"] = new
by_label = {u["n"]: u for u in units}
notes.append("- `cittāvaraṇaḥ` (old 8.2.4) stays as printed, 🚹⨀①🆎(citta+āvaraṇa) “having obstruction of mind”: right for the word as printed. The reading the sentence needs, "
             "`viharaty acittāvaraṇaḥ`, is an emendation of the edition (review item 13 and READINGS 3: the author's ruling); Stage 1 of the reference also follows the print, so the three reference stages agree.")
merge("8.2", ["cittāvaraṇana", "astitvāt"], "cittāvaraṇanāstitvāt",
      sym("noun", "", gender="nt", case="abl", number="sg", affix="tva", members=["citta", "āvaraṇa", "nāstitva"]),
      "because of non-existence of obstruction of mind", f"{R1} item 10, certain, lexicon gap: one word; the WHOLE token is the author's own (it carries 🔽(tva) beside the member nāstitva); review 2 asked about the double -tva and the author's page confirms it")
replace("8.3", "abhisaṃbuddhāḥ", f"{R1} item 14, probable: a past participle (the author's own token agrees)",
        symbols=sym("noun", "abhisaṃbuddha", gender="masc", case="nom", number="pl", affix="ta"))
split("9.1", "satyamamithyatvāt", [("satyam", sym("noun", "satya", gender="nt", case="nom", number="sg"), "true"),
                                   ("amithyatvāt", sym("noun", "", gender="nt", case="abl", number="sg", affix="tva", members=["na", "mithyā"]), "because of non-falsity")],
      f"{R1} item 11, certain, lexicon gap: two words")
# 4. convention-level tokens where the author's own hand-corrected interlinear (the same sūtra, another edition) speaks: the author's token is the standard
replace("8.2", "niṣṭhanirvāṇaḥ", "the author's own token: the first member is niṣṭhā (not the adjective niṣṭha)",
        symbols=sym("noun", "", gender="masc", case="nom", number="sg", members=["niṣṭhā", "nirvāṇa"]))
replace("8.3", "tryadhvavyavasthitāḥ", f"{R1} item (doubtful) expands tryadhva; the author's own token has tri+adhvan+vyavasthita, without a participle mark",
        symbols=sym("noun", "", gender="masc", case="nom", number="pl", members=["tri", "adhvan", "vyavasthita"]))
replace("8.2", "viparyāsātikrānto", "the author's own token has no participle mark on this compound",
        symbols=sym("noun", "", gender="masc", case="nom", number="sg", members=["viparyāsa", "atikrānta"]))
replace("6.1", "paripūrṇāḥ", "the author's own token for aparipūrṇāḥ marks paripūrṇa as a participle (the review's doubtful smaller point)",
        symbols=sym("noun", "paripūrṇa", gender="masc", case="nom", number="pl", affix="ta"))
replace("9.2", "pāragate", "the author's own token: no participle mark (the review proposed one, to match pārasaṃgate; the author's page has none on either)",
        symbols=sym("noun", "", gender="fem", case="voc", number="sg", members=["pāra", "gata"]))
replace("9.2", "pārasaṃgate", "the author's own token: no participle mark",
        symbols=sym("noun", "", gender="fem", case="voc", number="sg", members=["pāra", "saṃgata"]))

# ---- write
out = ["# Reference Stage 2 for Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā]: lines 2 and 3 as they should be", "",
       "Built by `docs/eval/Prajñāpāramitāhṛdayasūtra-loops/author-reference/build_stage2_reference.py` from the writer's answer (`stage2.json`, as kavi resolves it in `stage2-run/`), "
       "the corrections of review 1 and the author's own tokens (`stage2.reference.notes.md` lists every change and why). Format: that of kavi's `report.md`, so `compare_stage2.py` reads it. "
       "Word numbers are this file's own; compare by the word, not the number.", ""]
for u in units:
    out += [f"### Segment {u['n']}", "", f"> {u['source']}", "", "**Analysis:**"]
    out += [f"- {i}. {w['surface']} → {w['symbols']} “{w['gloss']}”" for i, w in enumerate(u["words"], 1)]
    out.append("")
(REF / "stage2.reference.md").write_text("\n".join(out), encoding="utf-8")
(REF / "stage2.reference.notes.md").write_text(
    "# Changes made to the writer's Stage 2 to make the reference (each with its reason)\n\n"
    "Source of the corrections: `reports/review-stage2.1.md` (the independent review, fable at max effort), and the author's hand-corrected interlinear for the conventions.\n\n"
    + "\n".join(notes) + "\n", encoding="utf-8")
print(f"{len(units)} units, {sum(len(u['words']) for u in units)} words, {len(notes)} changes")
