# The running log of this run

The author's command (2026-11-25): `/kavi-translate /Users/christie/Repositories/Sanskrit/nagarjuna/texts/romanized/mulamadhyamakakarika-ye-2011.md`.

The skill `kavi-translate`: kavi's three stages unchanged, every model call answered by a fresh subagent (agent type `kavi-model`, launched with
`effort: "high"` by the author's ruling of 2026-11-23) that is given that call's prompt and nothing else. A trial: the pages stay in this folder.

## 2026-11-25 to 2026-11-28: before any model call

- The text was measured (1,435 lines; 27 chapters; 922 units; 5,518 written words) and kavi's tokeniser was found unable to read the edition's
  circumflexed sandhi vowels. What was changed, measured and left is in `checks/README.md` (general rules for an edition's junction marks; two rules of
  the lexicon; the Stage 1 prompt's display of marked words; an edit's ground in Stage 3). 240 tests pass; the scan of the author's Heart, Diamond and
  MMK pages shows 3 improvements and no regression; the Heart's recorded Stage 3 runs replay identically.
- Four places in the source file look like slips (`checks/README.md`, the last table). The file is not changed.

## 2026-11-28: the run

Three kept runs (`commands.sh`): Stage 1 alone into `run-stage1`, Stage 2 alone into `run-stage2`, then Stage 3 and the pages into `run` from the two
recorded stages. The window is the skill's default (120,000 tokens): Stage 1 is one call, Stage 2 fourteen.

| time | what |
| :--- | :--- |
| 06:44 | the Stage 1 run and the Stage 2 run started; call 1 of each handed to a subagent |
| 06:52 | Stage 2 call 1 answered (units 0.1 to 37.1, 518 words; 463 s; 222,784 subagent tokens); call 2 handed out (units 37.2 to 77.1) |
| 06:59 | the Stage 1 run ended: one call, answered after 910 s (196,851 subagent tokens); `run-stage1/stage1.txt`, 66,949 bytes, every verse there |
| 07:01 | Stage 2 call 2 answered (units 37.2 to 77.1, 533 words; taken after 552 s; 263,987 subagent tokens); 49 departures, `checks/stage2-departures.call-2.md`; call 3 handed out (units 77.2 to 118.1) |
| 07:10 | Stage 2 call 3 answered (units 77.2 to 118.1; 505 s; 227,752 subagent tokens); call 4 handed out (units 118.2 to 157.2) |
| 07:19 | Stage 2 call 4 answered (units 118.2 to 157.2; 539 s; 230,144 subagent tokens); call 5 handed out (units 158.1 to 194.1) |
| 07:29 | Stage 2 call 5 answered (units 158.1 to 194.1; 615 s; 240,880 subagent tokens); call 6 handed out (units 194.2 to 234.1) |
| 07:36 | Stage 2 call 6 answered (units 194.2 to 234.1; 423 s; 218,560 subagent tokens); call 7 handed out (units 234.2 to 275.1) |
| 07:43 | Stage 2 call 7 answered (units 234.2 to 275.1; 448 s; 218,953 subagent tokens); call 8 handed out (units 275.2 to 316.1) |
| 07:51 | Stage 2 call 8 answered (units 275.2 to 316.1; 479 s; 221,985 subagent tokens); call 9 handed out (units 316.2 to 356.1) |
| 08:00 | Stage 2 call 9 answered (units 316.2 to 356.1; 495 s; 229,070 subagent tokens) |
| 08:00 to 11:11 | the session stood still at its usage limit; the Stage 2 run went on waiting for call 10 |
| 11:13 | call 10 handed out (units 356.2 to 395.2) |
| 11:21 | Stage 2 call 10 answered (units 356.2 to 395.2; 522 s of answering; 230,167 subagent tokens); call 11 handed out (units 396.1 to 436.2) |
| 11:29 | Stage 2 call 11 answered (units 396.1 to 436.2; 469 s; 221,578 subagent tokens); call 12 handed out (units 437.1 to 446.2, the last of the text) |
| 11:31 | Stage 2 call 12 answered (units 437.1 to 446.2; 144 s; 113,198 subagent tokens): every unit of the text is answered; call 13 handed out (21 compound glosses asked again) |
| 11:32 | Stage 2 call 13 answered (39 s; 47,071 subagent tokens) and the Stage 2 run ended: 922 units in 12 passes, no pass halved, none asked again, no word unanswered; 21 compound glosses asked again, 10 changed; `run-stage2/stage2.json` (the lexicon's first candidate, by the code of 06:44) and `run-stage2/interlinear.md` |
| 11:33 | the model's own numbers put back for 619 words: `run-stage2/stage2.model-choice.json` |
| 11:34 | the Stage 3 run started on `code-snapshot/` with `--parse-policy model`; its copy call is cut into passes of about 196 sentences; pass 1 handed out |
| 11:41 | Stage 3's copy done in five calls (80 to 113 s each; 84,204 + 86,558 + 89,614 + 88,806 + 84,466 subagent tokens): each of the 922 sentences has its own words of the free translation (`run/stage3.baselines.txt`), none written anew; edit pass 1 begins: its first call (188 sentences, 0.1 to 93.2; the checks raise 14 problems there) handed out |
| 12:00 | edit pass 1 done in five calls (151 to 359 s each; 195,679 + 188,346 + 209,423 + 196,514 + 181,103 subagent tokens): 16 edits in 15 sentences (17.1, 60.1, 75.1, 148.1, 148.2, 169.1, 185.1, 188.1, 264.2, 275.1 twice, 275.2, 277.1, 303.1, 362.1, 364.1); the model left 25 of the checks' Problem lines without an edit and said why (`subagent-notes.md`); the judge call handed out |
| 12:01 | pass 1 decided: the code's checks put back 10 of the 15 edited sentences before the judge (a meaning 'said twice', or the analysis's wording written where the sentence had words of its own: 17.1, 75.1, 148.1, 148.2, 169.1, 264.2, 275.1, 275.2, 303.1, 364.1); the judge (58 s; 101,611 subagent tokens) was asked about five and found all sound: 185.1 and 362.1 say more, 60.1, 188.1 and 277.1 the same; kept after pass 1: 60.1, 185.1, 188.1, 362.1; edit pass 2 begins (the model is told of each put-back once) |
| 12:18 | edit pass 2 done in five calls (188,277 + 193,220 + 198,418 + 191,608 + 171,328 subagent tokens): 8 edits in 7 sentences; its judge (65 s; 101,411 tokens): 169.1 and 148.1 with 148.2 say more, 17.1 and 264.1 the same; kept after pass 2: 60.1, 148.2, 169.1, 185.1, 188.1, 362.1; the run asked a third edit pass (call 18) |
| 12:20 | **stopped by me after the second pass**: the live run left waiting at call 18, then stopped (ABORT) at 12:35; a third pass (and by the code's count a fourth) would each send the whole text five times again, about a million tokens, to ask once more about problem lines the model had twice declined |
| 12:17 to 12:25 | a fault of the copy step found (a subagent's remark in call 15) and mended: a sentence's copied words were looked for from the start of the whole translation, so two repeated clauses stood twice (23.6a after 23.5, 24.30b after 24.30a); `stage3.own_words(..., start)`, a test, the Heart's replays the same |
| 12:25 | the final pages built from the seventeen recorded replies through the mended code with no model call (`rebuild.sh`, `run-final/`, `code-snapshot-2/`): the four sentences mended, everything else the same as the live run after pass 2 |
| 12:30 | found on reading the pages: kavi's line-finishing conventions change 555 of the 922 sentences after Stage 3 and damage a number of them; `english.judged.md` is Stage 3's judged text laid out as a page; `reading.md` |
| 12:32 | the same judged lines built once more with `--plain-terms` (`run-final-plain-terms/`, no model call): the damage of the last step is the same, so it is in the line-finishing conventions and not in the first-use pass alone |

### Stage 2, call 1: the model's choice of candidate against the lexicon's first

`checks/stage2-departures.call-1.md` lists them: the model named another candidate than the lexicon's first for 65 of 518 words (12.5%). Read by me, one by
one (my own reading, no reviewer): in none of the 65 is the lexicon's first candidate the better reading.

- 17 are another word or another kind of word, and the lexicon's first is plainly wrong: `vadatāṃ` (an imperative, for "of speakers"), `kecana` (a feminine
  vocative, for the masculine nominative plural), `pratyayāś` (an imperfect of pratiyāti, for "causes"), `gantārau` (a periphrastic future, for "two goers"),
  `gantur` five times (a nominative of gantu, for the ablative or genitive of gantṛ), `icchataḥ` (a dual verb, for the genitive participle), `gamane` (a
  locative, for the nominative dual with `dve`), `gantuṃ` and `gantum` three times (an accusative of gantu, for the infinitive), `no` (the pronoun, for
  "nor"), `gatān` (an accusative plural, for the ablative before n-), `sattā` (a stem satta).
- 22 are the same word in another case, where the sentence decides for the model's: the accusatives of the dedication that agree with
  `pratītyasamutpādaṃ` (`aśāśvatam`, `anekārtham`, `anānārtham`, `anāgamam`, `śivam`), the ablatives `pratyayebhyaḥ`, `tebhyaḥ`, `apratyayebhyo`,
  `asvamayebhyo`, `dvābhyāṃ` (the lexicon's first is the dative or the instrumental), the genitives `asato`, `sataḥ`, `kartuḥ`, `karmaṇa`, `gateḥ`.
- The rest are the same word and case in another gender (a neuter locative absolute `sati`, `gate`, `gamyamāne`) or the same form under another entry
  (`saṃbuddhas` as the participle, `kasmān` as the particle).

The default of this skill takes line 2 from the lexicon's first candidate (`--parse-policy auto`: `lexicon` for Sanskrit), which was measured on gemma and
qwen. On this evidence the model's choice (`--parse-policy model`) is the better line 2 when Claude is the model. That is the author's to rule: the skill
says to keep the default and report.

### Stage 1, read by me in full against my knowledge of the text (2026-11-28; my own reading, no reviewer)

Complete (the title, 27 chapter titles, the dedication, 445 verses, the closing verse), literal, in sound English; the glossary is followed throughout
(contingent coarising, cause and primary cause, existent and non-existent, intrinsic and extrinsic nature, fuel and taker of fuel, extinguishment,
dissatisfaction, mental constructions, realisations, the cycle of rebirth, appearing again). `pakṣo` (2.10) is "thesis". Noted for the reading:

- 17.28 is written as one line of two sentences where the verse has two lines.
- The edition's verse numbers are not in the translation (the prompt calls `||` layout); the asterisk of a reconstructed chapter title is kept.
- Titles kept in their stem form by the list of names: "the Śāstṛ" (17.31, 25.10), "the lokanāthas" (18.11), "deva" (27.15, 27.16).
- `tathaârṇam` (17.14) was read as tathā ṛṇam: "the action is like a debt".

### 11:11 to 11:25: another session had changed kavi's source while this run stood still

Found on resuming: between 09:18 and 09:55 another session working in this repository (its runs are `docs/eval/*-neon/`, its skills `.agents/skills/`)
changed `config.py`, `pipeline.py`, `stage3.py`, `lint.py`, `interlinear.py` and `segment.py`, and added three tests. Nothing of it was reverted or edited
by this run. What it changed, read from a diff against the copy made this morning:

- `config.py`: the parse policy `auto` now gives `model` for a Sanskrit text when the Stage 2 model's name begins with `agent-` (it gave `lexicon` for every
  Sanskrit run).
- `stage3.py`: `cover` leaves a kept-source heading that was translated as the first paragraph out of sentence 1.1. `pipeline.py`: a guard at line 490.
- `interlinear.py`: an edition's page marker and an asterisk inside a word are no words; a short line ending in svāhā is no mantra.
- `segment.py`: ` / ` and ` // ` end a sentence. `lint.py`: a glossary phrase is not replaced inside itself; a or an before a replaced word.

Checked for this run: this run's own edits are all still in the files; both prompts of this text are byte for byte what they were at 06:42
(`checks/after-other-session/`), so the units, the words, their candidates and the hints are unchanged; 243 tests pass on the working tree
(`checks/tests/suite-4.txt`). The Stage 2 run goes on with the code it loaded at 06:44.

Decided for Stage 3:

- It runs on a copy of the code as it stood at 11:20 (`code-snapshot/`), so that a later edit by the other session cannot shift it under the run. The copy
  gives the same Stage 2 prompt.
- It takes the model's own choice of candidate (`--parse-policy model`): that is now the code's default for an agent model, and this run's measurement on
  the first three calls says the same (175 departures, the lexicon's first the better reading in none). The Stage 2 run, on the earlier code, will record the
  lexicon's first candidate; `checks/model_choice_stage2.py` puts the model's numbers back from its replies (`run-stage2/stage2.model-choice.json`).
  `run-stage2/interlinear.md` stays as the page with the lexicon's first candidate on line 2, for comparison.

### Stage 2 as a whole: the model's choice against the lexicon's first

`checks/stage2-departures.all.md`: 922 units, 6,092 words; the model named another candidate than the lexicon's first for 620 words (10.2%): 155 another word,
333 the same word in another form, 132 the same word and form in another gender. Eleven words have no candidate at all (`cen`, `trīṇy`, `kaścin`, `kaścic`,
`kaścij`, `kāṃścin`, `chrotṛśrotavyakādi`, `chāśvatādayaḥ`, `namasyāmi` as a verb). What the subagents said they could not do as asked is in
`subagent-notes.md`: it is a list of words for which the lexicon offers no fitting reading.

A note for whoever edits `commands.sh`: it was edited at 11:20 while the Stage 2 branch was still running from it; when that branch ended, the shell read on
from the changed file and reported a syntax error (exit 2). The Stage 2 run itself had ended with exit 0 (`exchange-stage2/DONE`).

### 16:12 to 17:00: the line-finishing conventions mended, the pages rebuilt

The author's answer to the question put at 12:40 ("Mend the line-finishing conventions and rebuild the pages, with no new model call?"): **"Yes, mend
them"**. Then: "I hit my usage limit while you were working, but it has reset now. Please continue from where you left off." Nothing of the mend had been
begun before the limit (no file had changed since 12:27).

| time | what |
| :--- | :--- |
| 16:12 | the working tree checked: no file changed since 12:27 by this or another session |
| 16:15 to 16:30 | each damaged sentence traced to its rule (`checks/mend/README.md`); the checker and the gloss step mended; 245 tests |
| 16:35 | the Heart's three recorded Stage 3 runs and the Heart page delivered on 2026-11-23 rebuilt from their records: all the same |
| 16:40 | first rebuild of this text (`rebuild-mended.sh`): Stage 2 again from its thirteen recorded replies, then the pages from the judged lines; the tally of every change the conventions make (`checks/conventions_changes.py`) showed two more kinds of damage ("a of a goer", "other than a and a non-goer") |
| 16:45 to 16:55 | their cause mended (a ruled term in its house form taken for a leftover source word; a unit's terms made from the lexicon's first reading before Stage 2 chose); 246 tests; the Heart's replays and delivered page the same again; second and third rebuild |
| 17:00 | `run-mended/` read: every change of the conventions is a house form; no insertion, deletion, doubled word or stranded article in the 922 lines |

### 2026-11-28, 12:30, and 2026-11-29, 07:53: the author's two commits

`de363fb` (2026-11-28 12:30, pushed) holds the redesign, the run folders and everything of this run up to its first report. `57fe4ab` (2026-11-29 07:53,
pushed: "fix(lint): restrict kulaputra untranslated rule to vocatives only") holds, with another session's change, the checker's part of the mend
(`src/kavi/lint.py`, `tests/test_lint.py`). The pipeline's part and this folder's later files were still uncommitted.

### 2026-11-29, 07:56 to 08:45: "Commit the working tree changes with a sensible message."

The author's words. A commit of source is preceded by the `simplify` skill (the repository's rule), so:

| time | what |
| :--- | :--- |
| 07:56 | the working tree looked at: `main` level with `origin/main` at `57fe4ab`; uncommitted `src/kavi/pipeline.py`, `tests/test_pipeline.py`, the build log and this folder's files |
| 07:58 to 08:16 | the `simplify` pass: four reviewing subagents on the mend's diff (`checks/mend/simplify/`: the diff and the four reports, which came back at 08:07, 08:10, 08:10 and 08:16) |
| 08:16 | the altitude review found the mend incomplete: line 3 still had damaged glosses ("existent existent together" 11 times, "primary cause and primary causes"), because the gloss step has its own way through the glossary and had only one of the checker's rules |
| 08:20 to 08:29 | the gloss line mended (a gloss that has the term as ruled keeps its other words; one member's rendering is no alternative of another; a rendering is not counted inside another term's longer rendering) and the reviews' other findings applied (`checks/mend/README.md`); 249 tests (`checks/tests/suite-6.txt`) |
| 08:30 | the Heart's three recorded Stage 3 runs (18 files of 18 the same) and the Heart page delivered on 2026-11-23 (five files byte for byte) through the new code |
| 08:32 | this text's Stage 2 rebuilt from its record: 29 glosses changed, ten of them wrongly ("being existent together" as the gloss of `sadbhūtaḥ`, `mahāmuniḥ` …): the code now asks eleven compound glosses again where the live run asked 21, and the recorded reply numbers its answers by the list of 21 |
| 08:35 | `checks/answer_stage2_by_word.py`: each recorded answer to the word it was given for; every other call checked to be the recorded call word for word. Rebuilt: 19 glosses change, each to what the model wrote (`checks/mend/gloss-changes.md`); `english.md` and `stage3.txt` the same |
| 08:36 | the build of 2026-11-28 set aside whole (`checks/mend/before-gloss-mend/`); the code pinned (`code-snapshot-4/`); `rebuild-mended.sh` run: `run-stage2-mended/` and `run-mended/` |
| 08:37 to 08:45 | the records corrected (`checks/mend/README.md`: the wrong reason given for 1.3's "four causes" on 2026-11-28; what is left); the commit |

Not done, and the author's to say: a push; the form of a term after its first use and of its first use in the plural; Stage 3's misfiring checks; the
lexicon's gaps; a third edit pass; any delivery.

### 2026-11-29 15:50 to 2026-11-30 10:40: the comparison with the author's page and the final version in meobtis-en

The author, verbatim: "compare translation to version in '/Users/christie/Repositories/Pali/buddhavacana/src/content/docs/Sanskrit
Texts/mulamadhyamakakarika.mdx' and look for opportunities to improve. Write out final version of translation to meobtis-en". Everything is in
`final/` (`NOTES.md` the working record, `COMPARISON.md` the findings). In short: the same edition verse for verse; the largest difference is the form
(the author keeps 34 terms in Sanskrit and writes about 65 ruled words in English; kavi writes every glossary word in Sanskrit after its first use);
seven reviewers compared every verse, 195 proposals, 205 lines corrected; the pages built with no model call and written to
`meobtis-en/{en,interlinear}/mulamadhyamakakarika-ye-2011.md` (new files, not committed). On the way: the source file was re-laid out by the author on
2026-11-29 at 15:47 (the words unchanged; the recorded stages re-keyed, `final/rekey/`), and a fault of kavi's was mended in its source (17.28 was
laid out as prose: `interlinear.units_pieces` counted a line's bar and verse number as words; 250 tests; the Heart's recorded runs and its delivered
page byte for byte on their pinned sources). That change is not committed.
