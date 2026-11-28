# The reference of the Heart Sūtra (dsbc, `Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā]`)

Made on 2026-11-14 by the method of `kavi-reference`: the pipeline's own approach run by subagents instead of the local model and code, always by the best
available model at maximum effort (Fable, `effort: max`), from the SAME prompts the model gets (`kavi prompt`), each stage reviewed by an independent
reviewer and frozen before the next that depends on it. Production kavi never reads these files (the self-sufficiency test). The author's own
reference translation is `data/reference_heart_sutra.md`; their corrected interlinear (buddhavacana, `Sanskrit Texts/heart.mdx`, tab Interlinear) is of ANOTHER
EDITION (Jayarava Attwood's revised text), so it serves only as a partial reference for Stage 2; see "G3" below.

## Files (all frozen unless a dated line below says otherwise)

| file | what | sha256 (first 16 characters) |
| --- | --- | --- |
| `stage1.txt` | the reference Stage 1: the free translation of the whole text (11 paragraphs) | `abc8e77d8177e183…` |
| `stage2.json` | the Stage 2 writer's answer as written (candidate numbers; 22 units, 139 words), keyed to the 22 units kavi cut BEFORE the segmenter was mended | `5338bb6bea2520dc…` |
| `stage2.reference.md` | the reference Stage 2: lines 2 and 3 of every word AS THEY SHOULD BE, after review (21 units, 140 words): the form the loops compare with | `b81d1832996e684e…` |
| `stage3.txt` | the reference Stage 3: 22 numbered lines, keyed to the same 22 units | `d248d7175eb0516d…` |
| `prompt1.txt` | the exact Stage 1 prompt (identical to the model's) | `2c50bf271141d7bb…` |
| `prompt2.1.txt` | the exact Stage 2 prompt (identical to the model's) | `831fccd59676e313…` |
| `prompt3.txt` | the Stage 3 prompt, built from the frozen Stage 1 and the writer's Stage 2 | `51f57c20bb4cb677…` |
| `stage3-appendix.md` | the corrections of the prompt's analysis that the Stage 3 writer was also given (verified by the Stage 2 review) | `44dc6d0558020f63…` |

Derived, not frozen inputs: `stage2-run/` (the writer's `stage2.json` resolved into lines 2 and 3 by kavi, no model; its `report.md` is what the reviewers read), `stage2.reference.notes.md` (every change from
that resolved form to the reference lines, with its reason), `stage3.units21.txt` and `stage2.units21.json` (the frozen files re-keyed to the 21 units kavi cuts now; `rekey_to_21_units.py`),
`interlinear.md` (the reference interlinear: source, reviewed lines 2 and 3, reference Stage 3's English; `build_reference_interlinear.py`), `docs/eval/Prajñāpāramitāhṛdayasūtra-ref.md` (the reference translation page: the
writer's lines as written, grouped into the source's paragraphs; `build_reference_page.py`), `final-run/` (the same stages built by `kavi translate --stage3-from`, with kavi's house conventions: the first-use
`term` (gloss) wrapping and the rest, as a model's final page has them), `briefs/` (every brief as sent), `reports/` (every reviewer's full report and every agent's final message, validation, and the G3 comparison).

## The process and its results

| step | agent / tool | time | tokens | result |
| --- | --- | ---: | ---: | --- |
| Stage 1 writer | fable, max | 20.2 min | 224,949 | `stage1.txt` |
| Stage 2 writer | fable, max | 15.1 min | 230,187 | `stage2.json`; validated against the prompt (22 units, 139 words, every parse in range); 12 lexicon gaps reported by the writer |
| Stage 1 review 1 | fable, max | 18.0 min | 244,689 | CLEAN, no error of any kind; no correction made; FROZEN |
| Stage 2 review 1 | fable, max | 24.1 min | 317,792 | NOT CLEAN: 15 errors (PARSE 12, GLOSS 1, CONV 1, COMPLETENESS 1) and 7 smaller points; none fixable by the writer (the right candidate was never offered, or kavi's own code replaced the writer's right choice) |
| Stage 2 correction | script `../Prajñāpāramitāhṛdayasūtra-loops/author-reference/build_stage2_reference.py` | seconds | none | the reviewed lines (`stage2.reference.md`), 22 changes listed in `stage2.reference.notes.md` |
| Stage 2 review 2 | the same reviewer, resumed | 8.9 min | 74,959 (the notice says 392,751 for both reviews) | one probable point (a double -tva), settled by the author's own token; "no third review needed"; FROZEN |
| Stage 3 writer | fable, max | 19.0 min | 229,339 | `stage3.txt` (22 lines); 15 places of doubt listed |
| Stage 3 review 1 | fable, max | 14.2 min | 218,758 | CLEAN; one doubtful point (the formal word order of 8.1 and 8.2, forced by the cut at the editor's query); no correction made; FROZEN |

## Decisions made while making it (the author may change any; a change is made openly, with a dated line below)

1. **`cittāvaraṇaḥ` follows the print** ("having obstruction of the mind" / "one whose mind is obstructed") in all three stages, as the writers' and reviewers' rule "no emendation, no commentary" gives. The author's own translation reads it as the sense requires ("dwells without mental hindrances", i.e. `acittāvaraṇaḥ`). The reviewers call this the author's ruling.
2. **The editor's query `(śca ?)`** (bodhisattvaśca for bodhisattvasya) is left out of Stage 2's analysis and kept in the English as a bracketed query, "(and the bodhisattva?)".
3. **The incantation's words are describing vocatives** (rule 3), written `word` (English); plain English would also be grammatical (review readings).
4. **Where the author's own interlinear decides a convention of line 2** (the same word in both editions) the author's token was taken over the reviewer's: niṣṭhā as first member of niṣṭhanirvāṇaḥ; no participle mark 🔽(ta) on pāragate, pārasaṃgate, tryadhvavyavasthitāḥ, viparyāsātikrānto; 🔽(ta) on paripūrṇāḥ; the whole token for cittāvaraṇanāstitvāt (it carries 🔽(tva) beside the member nāstitva). The second review accepted all six.
5. **The reference Stage 2 is kept as lines (symbols and gloss), not candidate numbers,** because for 10 word slots the right parse is not among the dictionary's candidates (a lexicon gap, to be mended in the Stage 2 loop) and candidate numbers change when the lexicon does.
6. **The units were re-keyed from 22 to 21** after the segmenter was mended (a sentence end inside a bracket that closes later is no sentence end: the editor's query had cut one sentence into old 8.1 and 8.2). The frozen files are untouched; the derived copies are `*.units21.*`.
7. **What the writers saw.** Each wrote from its prompt (and, for Stage 3, the appendix of verified corrections) and read no other file; but the project instructions (`CLAUDE.md`, which holds the author's glossary rulings) were loaded into each subagent's context automatically, so the Stage 1 writer's "intrinsic nature" (svabhāva) and "component" (dhātu) come from there, not from the prompt (whose glossary list lacked them because the lexicon cut svabhāvaśūnyān as sva+bhāva+śūnya). Each also knows published translations of the sūtra from training. Neither was shown any kavi output or the author's files; the author's files were moved out of this folder before the writers began.

## G3: the method's reference against the author's

See `reports/G3-comparison.md`.

## Corrections after the freeze

(none yet. A correction is made openly: edit the file, record the old hash, and add a dated line here saying what changed and why.)
