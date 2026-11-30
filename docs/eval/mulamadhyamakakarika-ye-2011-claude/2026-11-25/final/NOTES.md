# The final version: kavi's Mūlamadhyamakakārikā compared with the author's page (begun 2026-11-29, 15:50)

The author, verbatim: **"compare translation to version in '/Users/christie/Repositories/Pali/buddhavacana/src/content/docs/Sanskrit
Texts/mulamadhyamakakarika.mdx' and look for opportunities to improve. Write out final version of translation to meobtis-en"**

This file is the working record of that step. Everything it names is in this folder (`final/`).

## What the author's page is

- The same edition, Ye Shaoyong 2011, with Ye's verse numbers; 28 sections (the benediction and 27 chapters), 449 verses: Ye's 447 (0.1, 0.2 and 445
  numbered) and two kept from outside his text (12.5\*, [23.20]), which kavi's source file does not have. Every one of the 447 has the same letters in the
  source file and on the page but 20.5 (`nirudhaṃ`, the page corrects to `niruddhaṃ`) and 27.13 (`dṛṣtir`, corrected to `dṛṣṭir`).
- Three tabs a chapter: Translation (one English line a half-verse), Sanskrit, Interlinear ("kavi's word-by-word analysis in the textbook's symbols,
  checked by hand"); 334 footnotes on Ye's readings against the DSBC's and on where Kalupahana and Garfield construe otherwise.
- How it was made is in `buddhavacana/tools/mmk/`: `BRIEF.md` (the house style and the glossary, "the author's rules"), `RECORD.md` (the conventions
  settled for the page), `REVIEW_BRIEF.md`.

## The author's house style for this text (from `BRIEF.md` and `RECORD.md`)

1. Literal, nothing added; one English line per half-verse; Australian spelling; no "he" for Nāgārjuna or the text.
2. **Two classes of ruled words.** "Kept in Sanskrit": written in backticks with its gloss in parentheses at its first occurrence **in each chapter**,
   and **in backticks alone** after that. "Plain English, always the same word": never shown in Sanskrit.
   - Kept: śūnyatā (emptiness), svabhāva (intrinsic nature), parabhāva (extrinsic nature), dharma (by context: phenomenon, or teaching),
     pratītyasamutpāda, nirvāṇa (extinguishment), saṃsāra (cycle of rebirth), tathāgata (thus-gone one), skandha (collection), dhātu (component),
     āyatana (sense base), karman (action), kleśa (defilement), saṃskṛta (constructed), asaṃskṛta (unconstructed), saṃskāra (mental construction),
     prapañca (proliferation), saṃvṛti (convention), paramārtha (ultimate), āryasatya (realisation), upādāna (fuel), prajñapti (designation), vyavahāra
     (convention), tattva (reality), dṛṣṭi (view), vijñāna (consciousness), nāmarūpa (phenomenal objects), avidyā (ignorance), tṛṣṇā (craving), bhava
     (existence), jāti (birth), jarāmaraṇa (ageing and death), duḥkha (suffering), prajñā (wisdom), madhyamā pratipad (middle way).
   - Plain: pratyaya cause, hetu primary cause, ālambana objective support, samanantara immediate antecedent, adhipati dominant cause, bhāva existent,
     abhāva non-existent, utpāda arising, sthiti enduring, bhaṅga dissolution, nirodha cessation, saṃbhava coming to be, vibhava passing away, gati going,
     gantṛ goer, gamana motion, gata gone, agata not gone, gamyamāna being gone, kartṛ / kāraka agent, phala fruit, kāla time, rāga passion, rakta the
     impassioned, dveṣa hatred, moha delusion, saṃsarga conjunction, upādātṛ taker of fuel, indhana firewood, agni fire, ākāśa space, nitya permanent,
     anitya impermanent, śāśvata eternal, uccheda annihilation, anta extreme, bandhana bondage, mokṣa release, vimukti liberation, viparyāsa distortion,
     sparśa contact, vedanā feeling, ṣaḍāyatana the six sense bases, jñāna knowledge, satya truth, lakṣaṇa characteristic, nimitta sign, sattva being,
     pudgala person, jīva life-force, ātman self, anātman not-self, loka world, sukha happiness, samudaya origin, mārga path, indriya faculty, rūpa form,
     citta mind, ārya liberated, buddha Buddha, dvādaśāṅga the twelve links.
3. Settled renderings of the recurring verbs: yujyate "is fitting", upapadyate "is possible", vidyate "is found", prasajyate "follows", sidhyati "is
   established", saṃbhavati "comes to be"; gamyate "is traversed"; kāraṇa "cause", kārya "effect"; bhagavān "the Bhagavān", śāstā "the Teacher",
   saṃbuddha "the fully awakened one", jina "the Conqueror".

## What kavi's page does otherwise (the first findings)

- kavi's glossary has one class: every line makes the word a technical term, written `term` (rendering) at its first use in the document and as the
  bare word, without backticks, after it. So `bhāva`, `pratyaya`, `hetu`, `phala`, `nirodha`, `gantṛ` … stand in Sanskrit in about 460 of the 922
  sentences, where the author's page has "existent", "cause", "primary cause", "fruit", "cessation", "goer".
- kavi counts a first use once for the whole document; the author's pages count it in each chapter.
- kavi writes a later use bare (svabhāva); the author's pages (this one, and the Heart Sūtra's) write it in backticks (`svabhāva`).
- Vocabulary: "tenable" where the page has "fitting" (yujyate), "object-support" for "objective support" (ārambaṇa), "immediately preceding" for
  "immediate antecedent", and so on (measured in `compare/`).

## The source file changed on the day

`nagarjuna/texts/romanized/mulamadhyamakakarika-ye-2011.md` was re-laid out at 15:47 on 2026-11-29 (uncommitted in that repository; its `README.md`
describes the layout and `scripts/format_texts.py`): the front matter lost `edition:` and `plain: true`; a verse's first line ends in two spaces; the two
verses of the benediction are two paragraphs (they were one); a starred chapter title is written `\*`. The words are the same. The final version is built on the present file, so the recorded Stage 2 and Stage 3 files, which are keyed by unit number, are re-keyed by
the order of the units (`rekey/`).

## Decisions (mine; each is said in the report)

- **Where the pages go:** `meobtis-en/en/mulamadhyamakakarika-ye-2011.md` and `meobtis-en/interlinear/mulamadhyamakakarika-ye-2011.md`: the repository
  is flat since its commit `4d93cb7` (2026-11-29), each page under its source file's name.
- **kavi's source is changed in one place only** (below, "A fault of kavi mended on the way"); its conventions are not. The conventions of the author's house style that kavi's code does not have (the plain-English class,
  the first use in each chapter, backticks on a later use) are applied to this text by scripts in this folder, as the site's own page was finished by
  `tools/mmk/postfix_mmk.py`; each is listed as an opportunity for kavi itself, for the author's word.
- **The final version is kavi's translation, corrected.** A sentence is changed only where the comparison shows it wrong, or where a settled rendering
  of the author's is not used; every change is listed with its reason. The author's sentences are not copied in.

## Steps (each timed in `../timing.jsonl`)

1. `compare/parse_author.py`, `compare/align.py`: the page parsed, the verses lined up (`compare/author.json`, `compare/aligned.json`).
2. The source file's old and new layouts, and the re-keying of the recorded stage files.
3. The vocabulary of the two interlinears compared word by word.
4. Every verse compared by reviewing subagents (one per group of chapters), each proposal then checked by me against the Sanskrit.
5. The corrected lines, the conventions, the pages.
6. The delivery to `meobtis-en` (backup, write, verify), and the stop for the author to read.

## A fault of kavi mended on the way (17.28)

The second half of 17.28, `sa bhoktā sa ca no kartur anyo na ca sa eva saḥ || 17.28`, has twelve words. kavi takes a paragraph for verse when each of
its lines has at most twelve "words", and it counted the closing bar and the verse number as words (fourteen): so this one verse was prose in every
build of this run. Its two lines stood as one paragraph line on the English page, each had its translation under its own words on the interlinear page,
and the verse number, a piece with no letter in it, was dropped. `interlinear.units_pieces` now counts only what has a letter in it
(`tests/test_pipeline.py`: `test_a_verse_line_of_twelve_words_with_its_bar_and_number_is_still_verse`). Checked: 250 tests; the Heart Sūtra's three
recorded Stage 3 runs (18 files of 18) and its delivered page (five files) come out byte for byte, on their pinned sources (`checks/`). **Not committed.**

## The Heart's source file changed too

`dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md` was re-laid out at 15:39 on 2026-11-29 (uncommitted in
that repository). The replay check of the Heart's recorded runs reads that file, so it now reports differences that are the file's, not the code's;
`checks/replays-pinned.sh` and `checks/heart-page-pinned.sh` run the same checks on the text the runs had (`checks/heart-source-at-dsbc-HEAD/`, from
the dsbc repository's HEAD) and write into `checks/`, leaving the committed outputs of the earlier checks as they are.

## Where it ended (2026-11-30, 10:40)

All six steps are done; `COMPARISON.md` is the write-up. The reviews: seven subagents on `fable` (one pilot, chapter 25, then six), 1,515,261 tokens for the six
whose usage was reported and 6,731 s of agent time in all, the six run side by side (`../timing.jsonl`); the reviewer of chapters 21 to 23 and 26 wrote its output and then stopped on the Fable usage limit
(it resets on 2026-12-05), so its time is taken from its files and its tokens are not known. The session's model was then changed to Opus 5.5 by the
author; no step after that used a subagent. The decisions on the 195 proposals are `corrections/decisions.md`, the 205 changed lines
`corrections/corrections.md`, the build `build.sh` (no model call), the checks `checks/page-checks.md` and `build/rulings-check.md`, the delivery
`delivery/`. The pages in `meobtis-en` are new files there, not committed.
