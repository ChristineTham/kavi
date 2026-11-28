# Reading of this run (2026-11-28)

This is my own reading, with no reviewer. The text is Ye Shaoyong's edition of the Mūlamadhyamakakārikā (2011), the whole of it: the title, 27 chapter
titles, the dedication, 445 verses and the closing verse (922 units, 5,518 written words, 6,092 analysed words).

## What was run

kavi's three stages with Claude as the model of every call (skill `kavi-translate`: each call a fresh subagent, agent type `kavi-model`, effort high).

| stage | calls | answering time | subagent tokens | what came out |
| :--- | ---: | ---: | ---: | :--- |
| 1 | 1 | 15 min | 196,851 | the free translation of the whole text (`run-stage1/stage1.txt`) |
| 2 | 13 | 96 min | 2,686,129 | the analysis of every word in 12 passes, and 21 compound glosses asked again (`run-stage2/stage2.json`) |
| 3 | 17 | 38 min | 2,550,586 | 5 copy calls, 2 edit passes of 5 calls each, 2 judge calls |
| all | 31 | 2 h 29 min | 5,433,566 | |

On the clock it ran from 06:44 to 12:20, of which 08:00 to 11:11 was the session standing still at its usage limit. `timing.jsonl` has every step;
`log.md` the course of the run; `subagent-notes.md` what each subagent said it could not do as asked.

## The files

| file | what it is |
| :--- | :--- |
| `run-mended/english.md`, `run-mended/interlinear.md` | **the pages as kavi builds them now**, after the mend of the line-finishing conventions (the author, 2026-11-28: "Yes, mend them"; `checks/mend/README.md`) and of the gloss line (2026-11-29); built with no model call by `rebuild-mended.sh` from the code of `code-snapshot-4/` |
| `english.judged.md` | every sentence as Stage 3 left it, before the conventions (each term in English throughout), laid out as a page with the edition's verse numbers |
| `run-final/english.md`, `run-final/interlinear.md` | the pages as they were before the mend (the last step damaged them: see "The last step" below) |
| `run-stage2/interlinear.md` | lines 1 to 3 with the lexicon's first candidate on line 2, for comparison with `run-final/interlinear.md`, which has the model's choice |
| `run-final/stage3.pass2b.txt`, `stage3.json`, `stage3.passes.json`, `report.md` | Stage 3's lines, each edit's decision, kavi's own report |

`run-final` is this run's recorded replies put through the code as mended at 12:17 (`code-snapshot-2/`, `rebuild.sh`), with no model call; `run` is the live
Stage 3 run, stopped by me at its eighteenth call.

## Stage 1

Complete and literal, in sound English, with the glossary followed throughout (contingent coarising, cause and primary cause, existent, intrinsic and
extrinsic nature, fuel and taker of fuel, extinguishment, dissatisfaction, mental constructions, realisations, cycle of rebirth, appearing again). I read all
of it and found no sentence that says something other than the verse. Noted: 17.28 is one line of two sentences; titles are kept in the stem form the list
of names gives ("the Śāstṛ" 17.31 and 25.10, "the lokanāthas" 18.11, "deva" 27.15 and 27.16); the edition's verse numbers are not in the translation
(the prompt calls `||` layout).

## Stage 2

- Every word answered; no pass halved, none asked again. The model named another candidate than the lexicon's first for 620 of 6,092 words (10.2%): 155
  another word, 333 the same word in another form, 132 another gender only (`checks/stage2-departures.all.md`).
- I read the 175 departures of the first three calls one by one: the lexicon's first candidate is the better reading in none. The lexicon's first is
  often plainly wrong where the model is right: `vadatāṃ` an imperative (for "of speakers"), `kecana` and `ye` a feminine vocative singular (for the
  masculine nominative plural), `gantur` a nominative of gantu (for the ablative of gantṛ), `gantuṃ` an accusative (for the infinitive), `te` tad (for "for
  you"), `tamaḥ` a masculine tama, `māyā` an instrumental of mā, `pratyayāś` an imperfect of pratiyāti.
- **Line 2 of the final pages is the model's choice.** That is the code's default for an agent model since 09:18 today (another session changed
  `Settings.parse_policy_for`), and the measurement above agrees. The Stage 2 run itself, on the code of 06:44, recorded the lexicon's first; the model's
  numbers were put back from its replies for 619 words (`checks/model_choice_stage2.py`).
- The subagents named, call by call, the words for which the lexicon offers no fitting reading (`subagent-notes.md`). The kinds: a masculine a-stem's
  nominative missing (`arthaḥ`, `artho`, `arthā`: artha is taken as a neuter only; `ucchedaḥ`, `ucchedo`: only a root noun ucched); a final changed before
  the next word that the lexicon does not undo (`cen`, `tan`, `yan`, `kaścin`, `kaścic`, `kaścij`, `kāṃścin`, `kathaṃcic`, `trīṇy`, `catvāry`, `dhi` for
  hi, `punā` for punar, `eka`, `sarva`, `dharma`, `nirvāṇa` for a form in -e before a vowel, `san`, `tasmāc`); ś written ch after a final c
  (`chrotṛśrotavyakādi`, `chāśvatādayaḥ`); a negated absolutive (`aprāpya`); middle forms (`prāpnute`, `vimṛśasva`); `namasyāmi` offered only as a noun;
  compounds cut wrongly (`vedanādīni` as veda + nādin, `karmavadhādayaḥ`, `pratyayamayaṃ` as a verb, `antādyāḥ`).
- **A fault in the glosses of line 3:** the gloss of `hetu` reads "primary primary primary cause" 43 times. The step that replaces a forbidden alternative
  ("cause", for hetu) by the ruled rendering ("primary cause") also replaces it inside the rendering, and does so once at Stage 2 and again when the recorded
  file is read (`Translator._apply_tokens`). Mended on 2026-11-28. Nineteen more glosses were damaged by the same step in another way ("existent existent
  together" for `sahabhāva`, "by primary cause and primary causes" for `pratyayahetubhiḥ`); they were found by the review before the commit and mended on
  2026-11-29: line 3 of `run-mended/interlinear.md` now has each of them as the model wrote it (`checks/mend/gloss-changes.md`).

## Stage 3

- The copy gave each of the 922 sentences its own words of the free translation; none was written anew.
- Two edit passes: 24 edits proposed (20 on a word's grammar, 4 on its meaning), every one naming a word of the sentence's analysis; none refused.
- **Six sentences are edited in the end, 14 of the translation's 11,442 words replaced; 916 sentences are the free translation's own words.** None of the
  six is worse than Stage 1's, by my reading:

  | verse | Stage 1 | Stage 3 | |
  | :--- | :--- | :--- | :--- |
  | 13.2 | what is there that deceives? | what is there to be deceived? | `muṣyate` is passive: a mend |
  | 24.22 | What that is found intrinsically will originate again? | How will what is found intrinsically originate again? | `kiṃ` is "how": a mend |
  | 15.2 | How, again, could there be an intrinsic nature … | How, again, will there be an intrinsic nature … | `bhaviṣyati` is future: a mend |
  | 10.14 | firewood is not in fire, nor is it in firewood. | firewood is not in it, nor is fire in firewood. | `saḥ` is the fire: clearer in its second half |
  | 5.3 | A characteristic does not occur in what is without a characteristic … | There is no occurrence of a characteristic in what is without … | the same sense, stiffer; kept because a check's problem line went away |
  | 15.5 | If the existent is not established … | If there is no establishment of an existent … | the same |

- **The code's checks put back good mends.** After pass 1 ten of fifteen edited sentences were put back before the judge saw them, most of them for
  "writing the analysis's wording where the sentence had words of its own" or for "saying a meaning twice": among them 10.14a ("nor is fire elsewhere than
  firewood": `indhanāt` is an ablative with anyatra), 24.24 ("If there is intrinsic nature, the cultivation of the path is not possible") and 22.3. With
  Claude writing both the glosses and the edits, a right mend is often the gloss's own wording.
- **The checks raise many false problems.** The first pass carried 71 Problem lines; the model answered about ten with an edit and declined the rest,
  saying why each time: "genitive written as the subject" where the sentence already has "of …" (11 of the first 14); "word of address" for `dhi`,
  `nirvāṇa`, `parijñāvan`, `ājavaṃjavībhāva`; "negation missing" where it stands in the joined half-verse. Because such sentences count as having a problem, every further pass asks about them again, and each
  pass costs about a million tokens here (each of its five calls carries the whole text and translation, about 290 KB).
- **I stopped Stage 3 after its second pass.** By the code's count (`--stage3-passes` 3 means up to four edit passes) two more passes could have followed.
  The live run was stopped at its eighteenth call and the pages were built from the recorded seventeen. A third pass can still be run from the record.

## The last step: kavi's line-finishing conventions damaged the page (mended the same day)

**Mended on 2026-11-28 at the author's word ("Yes, mend them").** `checks/mend/README.md` has each fault with the rule that mends it and the checks; the
pages rebuilt with the mended code and no model call are `run-mended/`. In them the conventions change 551 sentences, every change a house form (a
rendering wrapped as `term` (rendering) at its first use, or written as the bare Sanskrit term after it): none of the faults listed below is left, the
gloss of `hetu` reads "primary cause", and the Heart's recorded runs and its delivered page come out byte for byte as before. On 2026-11-29 the gloss
line was mended in the same way (nineteen glosses of line 3; the English page did not change) and the pages rebuilt once more; the build of 2026-11-28 is
kept in `checks/mend/before-gloss-mend/`. What follows is the state before the mend, kept as found.

After Stage 3, `Translator._finish_line` and the first-use pass changed 555 of the 922 sentences. `english.judged.md` has the text before them.

- By the house convention as the code has it, a glossary term is `term` (gloss) at its first use (87 sentences) and the **bare Sanskrit word** afterwards
  (about 460 sentences): "When svabhāva is abhāva, whence will there be extrinsic svabhāva?" (15.3), "That which is pratītyasamutpāda we declare to be śūnyatā"
  (24.18), "When avidyā has ceased, there is no coming to be of saṃskāras" (26.11). In a text with about a hundred ruled terms the English page is half
  Sanskrit. Which form a term takes after its first use is a ruling of yours that is still open.
- Plain faults, about thirty sentences by the patterns I counted:
  - one term's forbidden alternative is another term's ruled rendering in the same verse: "There are four primary causes: the `hetu` (primary cause), the
    object-primary cause …" (1.3: "causes" is pratyaya's rendering, and it is replaced because "cause" may not stand for hetu); "Since the bhāva of bhāvas
    …" (1.10: "existence", for sattā, replaced because it may not stand for bhāva);
  - "extrinsic svabhāva" for extrinsic nature (6 times), "non-bhāva" for the non-existent (10), "the bhāva otherwise of a bhāva" (15.5);
  - a source word left in the English is replaced by the word's gloss with its case word: "now, when a in a phenomenon is without an object-objective
    support, whence again an object-ārambaṇa?" (1.8); `dharma` written "phenomenon" (5 times).
- kavi's own report counts 164 warnings in 155 units: a particle not rendered (`nāma` 35 times, `eva` about 30, `ca` 20, `api` 20), "the same line as"
  another (26: the text repeats lines), a word of address not written (9, all false).

## Form

- The front matter is kept; every unit is there; no placeholder or hint mark is left.
- The interlinear page numbers its units by paragraph and line (`2.1`, `2.2`) beside the edition's verse numbers (`|| 1.1`): `2.1` is the first line of
  verse 1.1, which reads like a verse number.
- A marked word shows whole on line 1 and as its words on lines 2 and 3 (`nâpi`: `⏏️(na) ⏏️(api)`).
- The asterisk of a reconstructed chapter title is on the source heading and not on its English.

## Faults of kavi that this run found

Mended (general rules, tested, scanned or replayed; `checks/README.md`): the edition's junction marks; the last member of a compound ranked by a reading a
compound can end in; an obscure name's vocative against a well-known nominative; an edit's ground named as the text writes a fused word; a sentence's copied
words looked for from the place of the sentence before (two clauses stood twice on the page: 23.6a after 23.5, 24.30b after 24.30a).

Mended afterwards, at the author's word (`checks/mend/README.md`):

1. The line-finishing conventions (above): a forbidden alternative replaced although it renders another ruled word of the same sentence; a source word
   replaced by a gloss with its case word; a term's rendering inside another term's.
2. `_apply_tokens` replaces an alternative inside the ruled rendering itself ("primary primary primary cause"), beside the rendering where that already
   stands ("existent existent together") and where it is another member's ruled rendering ("primary cause and primary causes").

Found and not mended:

3. Stage 3's check "genitive written as the subject" fires on sentences that already write "of …"; the checks for a pasted meaning and a meaning said
   twice put back right mends.
4. A sentence with an unanswerable problem line is asked again in every pass, and each pass of an agent run sends the whole text five times.
5. The lexicon's gaps listed under Stage 2.
6. The Stage 1 prompt's list of possible words of address (38 words here, nearly all locatives).

Five places in the source file look like slips (`checks/README.md`, the last table): lines 435, 720, 856, 1383, and 820 with 916.

## What I would check first

1. `run-mended/english.md` against your own page of the text, a chapter you know well (2, 15, 24 or 25), with `english.judged.md` beside it where the
   Sanskrit terms get in the way.
2. `run-mended/interlinear.md` beside `run-stage2/interlinear.md` for the same verses: which line 2 is right.
3. The form of a term after its first use, on `run-mended/english.md`: it is the bare Sanskrit term, in about 460 of the 922 sentences here (458 before the mend and 461 after, counted by a list of 57 terms; my first count of 408 used a shorter list).
