# The mend of the line-finishing conventions (2026-11-28, 16:12 to 17:00; completed 2026-11-29, 08:20 to 09:45)

The author, to "Mend the line-finishing conventions and rebuild the pages, with no new model call?": **"Yes, mend them"**. On 2026-11-29: "Commit the
working tree changes with a sensible message." The `simplify` pass that goes before a commit of source found the mend incomplete on line 3 (the second
part below); it was completed, the pages rebuilt and the whole committed.

What was wrong is in `reading.md` ("The last step"): after Stage 3, the checker and the form rules changed 555 of this text's 922 sentences and damaged
about thirty of them, and the glosses of line 3 read "primary primary primary cause". Stage 3's own judged lines were sound.

## What each fault came from, and the rule that mends it

All are general rules; none names a word of this text. The house form itself is unchanged: a ruled term is `term` (rendering) at its first use and the
bare Sanskrit term afterwards.

| what the page said | where it came from | the rule now |
| :--- | :--- | :--- |
| "primary primary primary cause" as the gloss of `hetu` (43 times) | `Translator._apply_tokens` replaced the forbidden alternative "cause" inside the ruled rendering "primary cause", once at Stage 2 and again each time the kept file was read | `pipeline.give_way`: an alternative inside the rendering where that already stands is no alternative |
| "There are four primary causes: the `hetu` (primary cause), the object-primary cause …" (1.3) | `lint`: hetu stands in the verse, so every "cause" gave way, though "causes" is the rendering of pratyaya, which stands there too; "support" in "object-support" gave way as an alternative of pratyaya | another ruled term's rendering in the sentence is that term's English (`taken`, `skip_phrases`); a term that already stands as ruled as often as the sentence has it is rendered, and what else the sentence says renders another word (`term_counts`, `_rendered`); nothing is replaced as the second half of a hyphened word |
| "extrinsic svabhāva", "non-bhāva", "the bhāva otherwise of a bhāva", "the bhāva of bhāvas" for the existence of existents | `lint` counted bhāva as present in every svabhāva, parabhāva and abhāva (their member), and replaced the dictionary's meanings of a term ("nature", "existing", "existence") wherever they stood | a word that is itself a ruled term stands for that term alone, and members that spell a ruled term are that term (`_headword_terms`; the pipeline counts with `Translator._term_counts`); for a ruled term only its rendering and, while it is not yet rendered, its forbidden alternatives are looked for, never the dictionary's meanings |
| "object-objective support", "object-ārambaṇa" | `lint` treated a word that is no glossary entry (ārambaṇa is in the lexicon's list of terms) as a technical term and put the dictionary's first meaning or the bare word in place of the translation's English | a word the glossary has no line for keeps the translation's English (the five words lint itself rules on stay: sūtra, bodhisattva, mahāsattva, buddha, tathatā) |
| "now, when a in a phenomenon is without …" (1.8); `dharma` written "phenomenon" | `fold_source_words` took the word `dharma`, which the translation keeps and the glossary leaves to the context (`dharma:`), for a source word left over and pasted the word's gloss with its case word | a term the glossary leaves to the context stands where the translation keeps it (`_prepare_forms` allows it) |
| "there is a of a goer without gamana" (2.10), "other than a and a non-goer" (2.8), "When there is no with the primary cause" (8.4), "nor of what is not exhausted" (21.7) | the same step took a ruled term in its house form (gantṛ, hetu, vibhava) for a leftover source word: the unit's list of terms was made from the lexicon's first reading before Stage 2 chose, and the model had chosen gantṛ where the lexicon's first is gantu | a form that is itself an allowed word is never folded; `stage2` prepares the unit's forms again from the readings chosen (`_prepare_forms` reads the reading in force, `Token.parse`) |

## The gloss line (2026-11-29)

The gloss of a word (line 3) goes its own way through the glossary (`Translator._apply_tokens`), and on 2026-11-28 it got only the first rule of the table.
Nineteen glosses of the rebuilt page were still damaged, each a gloss the model had written right (`gloss-changes.md` lists them):

| what line 3 said | what the model wrote | where it came from | the rule now |
| :--- | :--- | :--- | :--- |
| "existent existent together" (`sahabhāva`, 11 times), "by existent different existents" (`nānābhāvena`) | "being existent together", "by being different existents" | bhāva is a member, "being" is a forbidden word for bhāva, and it gave way although "existent" stood beside it | a gloss that has the term as ruled keeps its other words: they are its other members' English (`lint.renderings`) |
| "by primary cause and primary causes" (`pratyayahetubhiḥ`; six such glosses) | "by causes and primary causes" | "cause" is forbidden for hetu and is the ruled rendering of pratyaya, the other member | one member's ruled rendering is no forbidden alternative of another member, and nothing is replaced inside it (`taken`, `give_way(…, beside)`) |
| "great fuel of fuel" (`upādānamahāgrahaḥ`) | "great grasping of fuel" | "grasping" is forbidden for upādāna, which the gloss already has as "fuel" | the first rule |

One rule was sharpened for the sentence and the word alike: a rendering is not counted inside a longer rendering of another term that stands there
(`renderings(…, beside)`: the "cause" of "primary cause" does not render pratyaya). Without it a pratyaya written "condition" beside "the primary cause"
counted as rendered, and "condition" stayed. No sentence of this text or of the Heart changes by it.

**The compound question of the original run was caused by the same damage.** The live Stage 2 run asked 21 compound glosses again (its thirteenth call); ten
of them were `sahabhāva`, shown to the model as "existent existent together", which it answered "being existent together" each time, and the code damaged
again. With the gloss left as written, the code asks eleven; the recorded reply numbers its answers by the old list of 21, so a plain replay gave
"being existent together" to ten other words (`sadbhūtaḥ`, `mahāmuniḥ`, `nirmitakaṃ` …). `../answer_stage2_by_word.py` gives each recorded answer to the
word it was given for, and checks that every other call is the recorded call word for word. All eleven words asked now were asked then.

## The `simplify` pass (2026-11-29)

Four reviewing subagents read the mend's diff (`simplify/mend.diff`); their reports are `simplify/reuse.md`, `simplification.md`, `efficiency.md` and
`altitude.md`.

Applied, with no change of behaviour: one `fold_runs` for the members that spell a glossary term (lint's `_headword_terms` and the tokeniser's
`token_terms` each had the loop); the reading in force is `Token.parse` in `_prepare_forms` and `_term_counts` (a word chosen otherwise than the lexicon's
first no longer counts for both readings); the checker's two loops over the ruled terms written once (`ruled`, `held`, `taken`); the dead parameter
`skip_phrase` and three guards that could not fire removed; the five words the checker itself rules on are known by a flag set where their rendering is
given, not by the rendering's English (`HOUSE_GLOSSES` is gone); `_finish_line` reads the glossary once; two tests that did not test the mend replaced.

Not applied, each because it would change what kavi writes on other pages:

- the gloss line taken through the checker's `_replace_english` (it would keep "object-support", write "a collection" for "an aggregate", leave a bare
  "being");
- the rule "a word that is itself a ruled term stands for that term alone" made part of `token_terms` for the gloss line, a unit's members and the Stage 1
  prompt's list of rulings;
- `fold_source_words` and `adverb_only` reading the reading in force (they read the lexicon's first).

## Checks

| check | result |
| :--- | :--- |
| the test suite (`../tests/suite-6.txt`) | 249 pass; `tests/test_lint.py` (two ruled terms in one sentence; a forbidden word beside the longer rendering), `tests/test_pipeline.py` (`give_way`; a word gloss that follows the glossary is left as written; a ruled term in its house form is no leftover; the conventions on three sentences of chapter 1) |
| the Heart's three recorded Stage 3 runs through the code (`../stage3-replays/`, `replays.after-simplify.txt`) | the same files, 18 of 18 |
| the Heart page delivered on 2026-11-23, rebuilt from its recorded replies (`../heart-claude-rebuild.sh`, `../heart-claude-rebuild.result.txt`) | `interlinear.md`, `english.md`, `stage3.txt`, `stage2.json`, `stage1.txt` byte for byte the same |
| every change the conventions make to this text's judged lines, tallied (`conventions-changes.before.md`, `conventions-changes.after.md`; `../conventions_changes.py`) | before: 555 sentences, 262 kinds of change; after: 551 sentences, 238 kinds, each a house form (a rendering wrapped at first use or written as the bare term) but the two below |
| insertions and deletions that are no house form; doubled words; stranded articles | none in the 922 final lines |
| this text's pages with the code of 2026-11-29 against those of 2026-11-28 (`before-gloss-mend/`) | `english.md`, `stage3.txt`, `stage3.json`, `out.md` the same; `interlinear.md` differs in the 19 gloss lines |
| "primary primary", "existent existent", "primary cause(s) and (or) primary cause", "fuel of fuel", "existent different existents" in the interlinear page | 55, 11, 5, 2 and 1 places before the mend (`run-final/`); 0, 11, 6, 1 and 1 on 2026-11-28; none now |
| the pages built with the pinned copy (`code-snapshot-4/`) against a build with the working tree | the same |

## The rebuild (no model call)

`rebuild-mended.sh`, with the code of `code-snapshot-4/`: Stage 2 again from its thirteen recorded replies (`run-stage2-mended/`: the glosses as the model
wrote them, the model's own choice of candidate for 619 words), then the pages from Stage 1's recorded text, that Stage 2 and Stage 3's judged lines
(`run-mended/`). The judged lines are the same 922 as before. The build of 2026-11-28 (`code-snapshot-3/`) is kept whole in `before-gloss-mend/`.

## Left as it is

- **The house form after the first use is the bare Sanskrit term** ("When svabhāva is abhāva, whence will there be parabhāva?", 15.3). That is the
  convention as the code and its tests have it; which form a term takes after its first use is the author's ruling.
- **"thing" gives way to "existent" in four sentences** (6.4, 13.5, 13.6: "of that very existent") where bhāva stands only as a member of sahabhāva or
  anyathābhāva and the word "thing" renders a pronoun. The glossary rules "thing" out for bhāva, and the checker applies it to the sentence.
- **A term's first use in the plural stays English.** The checker writes `` `pratyayas` (causes) `` for the "four causes" of 1.3; the form rules then take
  the backticks and the word away, because the plural `pratyayas` is not one of the unit's allowed forms (`clean_ticks`). So 1.3 reads "four causes" where
  later verses have "pratyayas"; fourteen of this text's ninety first uses go so (counted from `run-mended/report.md` against the page), and the Heart's
  "no mental constructions" (6.2) reads the same way. A rendering left in English, not a damaged sentence. Allowing the plural would change the Heart page, so it is the author's ruling. (An earlier version of this file blamed the lexicon's
  first reading; the checker is given the reading Stage 2 chose, `Unit.analyses`.)
- **A forbidden word that the checker cannot tell from another term's rendering stays.** Where hetu and pratyaya stand together and the English is
  "causes and conditions", "causes" counts as pratyaya's ruled rendering and "conditions" is left; before the mend the gloss came out as "primary cause and
  primary cause". Telling them apart needs each English word matched to one term of the sentence. Not in this text: its translation and its glosses follow
  the glossary, and no "condition" stands on either page.
- `phala` is wrapped at two first uses (1.11 and 1.12): the checker and the first-use pass each count a first use.
- Stage 3's own checks (the false "genitive written as the subject", the two checks that put back right mends) were not part of this mend.

## The code

`src/kavi/lint.py` (`lint`, `_replace_english`, `_headword_terms`, `fold_runs`, `renderings`, `_rendered`), `src/kavi/pipeline.py` (`give_way`,
`_apply_tokens`, `_term_counts`, `_finish_line`, `_prepare_forms`, `fold_source_words`, `stage2`), `src/kavi/interlinear.py` (`token_terms`). Copies of
the files as they were before the mend are in `.claude/snapshots/pre-conventions-mend-2026-11-28/`.
