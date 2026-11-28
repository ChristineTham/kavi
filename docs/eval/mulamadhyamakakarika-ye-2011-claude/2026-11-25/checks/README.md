# What had to change in kavi before this edition could be run (2026-11-25 to 2026-11-28)

The text is Ye Shaoyong's edition of the Mūlamadhyamakakārikā (2011),
`~/Repositories/Sanskrit/nagarjuna/texts/romanized/mulamadhyamakakarika-ye-2011.md` (27 chapters, 445 numbered verses and the two of the dedication;
922 units, 5,518 written words).

## The edition's conventions

- A vowel in which two **words** have met is printed with a circumflex: `nâpi` (na api), `itîme` (iti ime), `pratītyêmān` (pratītya imān), `nôtpadyate`
  (na utpadyate), `naîva` (na eva), `nirmimītârddhisaṃpadā` (nirmimīta ṛddhisaṃpadā). 526 places, 328 distinct words.
- The members of a compound are not marked (`pūrvāparasahakramāḥ`, `bhāvābhāvau`), and words that meet in a consonant are written apart (`tasmān na`),
  the avagraha too (`pratyayo ’rthasya`). So a word without a mark is one word or one compound.

kavi's tokeniser could not read the circumflexed vowels at all (`nâpi` came out as `n` and `pi`).

## The changes (general rules; no word of this text is named in the code)

1. **The circumflexed vowel is a letter** (`language.plain_sandhi`, `SANDHI_MARKS`; the word patterns of `interlinear.py`, `sanskrit.py`, `dpd.py`): a word
   is looked up with the plain vowel (â ā, î ī, û ū, ê e, ô o, aî or âi ai, aû or âu au); the page keeps the edition's spelling.
2. **A text that writes macrons and circumflexes marks its junctions** (`language.junction_marked`; set for each text in `Translator.build_units` and in
   `dpd.analyse_text` as `SanskritLexicon.junction_marks`). A text with circumflexes and no macrons is an old romanisation (â for ā): it is only read with
   the plain vowel.
3. **A marked word is cut at its marks** (`sanskrit.marked_cuts`, `SanskritLexicon._marked_parts`): each mark allows a few vowels on either side (â: a or ā
   + a or ā, and a or ā + ṛ before `r` and a consonant; ê: a/ā + i/ī; ô: a/ā + u/ū; î, û: the short or long vowel twice; aî: a/ā + e/ai; aû: a/ā + o/au),
   and the cut whose parts are the best words is taken by the ranking the lexicon already uses for unmarked chains (that ranking is now two methods,
   `_split_part` and `_split_score`, moved out of `_sandhi_splits` unchanged). The first of two fused words is never `sa` or `eṣa` (they stand in hiatus
   before a vowel: `saîva` is sā eva). A part between two marks is not cut again.
4. **A word without a mark is never cut into words** in such a text: it is read as one word or as a compound, and what the lexicon cannot read so is
   left unread.
5. **The Stage 1 prompt shows every marked word as its parts** (`Translator._fusions`): the cut is the edition's own.
6. Two faults of the lexicon that this text showed, mended by general rules and scanned on the author's pages:
   - a compound's last member is ranked by a reading a compound can end in (no finite verb, no particle): `darśanādi` was `darśana + adi` because the
     first loose reading of `ādi` is a chance aorist of ādyate; it is now `darśana + ādi`, as the author's page has it;
   - a name read only as a vocative gives way to a far better-known common word that the same letters spell in the nominative: `pakṣo` (2.10) was an
     address to the nāga king Pakṣu, and the Stage 1 prompt ordered the model to write "Pakṣu"; it is now pakṣa, the thesis.

7. **Stage 3: an edit may name its ground as the text writes it** (`stage3.grounds` now also takes `Token.src`): the analysis lists `na` and `api`, the
   text writes `nâpi` (or `nāpi` in an unmarked text), and an edit that named the written word was refused as having no ground in Stage 2. The docstring
   already said "the word as the text writes it". The Heart's three recorded Stage 3 runs give the same files through the changed code
   (`stage3-replays/`).

## What was measured

| check | file | result |
| :--- | :--- | :--- |
| the 328 marked words read in their plain spelling (rule 1 alone) | `marks-against-lexicon.fold-only.txt` | 288 cut where the edition marks; 10 cut elsewhere; 29 read as one word (`câpy` as cāpin, `nâpy` as a noun nāpi, `vâpy` as vājin, `nâsti` as the particle); 1 not read |
| the same with rule 3 | `marks-against-lexicon.marked-rule.txt` | all 328 cut at their marks |
| the 1,895 unmarked words before rule 4 | `unmarked-splits.before.txt` | 52 cut into several words (`buddhānuśāsanam` as buddhā + anuśāsanam, `nāstitvaṃ` as na + astitvaṃ), 8 not read |
| the same with rule 4 | `unmarked-splits.after.txt` | none cut; 9 not read |
| the author's Heart, Diamond and MMK pages, first candidates, before and after rules 1 to 4 and the compound rule | `lexicon-scan/diff.md` | 2 improvements (MMK 26.8, 9.2), 0 regressions, 1 neutral (22.12); the Heart and the Diamond unchanged |
| the same after the name rule | `lexicon-scan/diff-after-to-after-2.md` | 1 improvement (MMK 2.10.1 `pakṣo`), 0 regressions |
| the test suite | `tests/suite-3.txt` | 240 pass (two new tests in `tests/test_sanskrit.py`) |
| the Heart's recorded Stage 3 replies through the changed code, no model | `stage3-replays/` | the same files as before, for all three runs |
| the prompts on the edition, no model | `prompt-stage1.txt`, `prompt-stage2.w120000.txt` | Stage 1 one pass (79,826 bytes); Stage 2 fourteen passes at a window of 120,000 tokens (2.75 MB; 51 passes at 60,000) |

The scripts are `marks_against_lexicon.py`, `unmarked_splits.py` and `lexicon-scan/scan.sh` (the "before" source is the four files of
`.claude/snapshots/pre-sandhi-marks-2026-11-25/` laid over a copy of `src/kavi`).

## What is still wrong or unread in this text (not mended; each needs its own rule and scan)

- The mark does not say a or ā, and the lexicon's ranking picks the wrong one in six marked words: `aprāpyaîva` (aprāpyā for the absolutive aprāpya),
  `upādāyôbhayaṃ` (upādāyā for upādāya), `caîkatvaṃ` and `naîkatve` (aikatva for ekatva), `nâkāśaṃ` (akāśaṃ for ākāśaṃ), `nâlaṃ` (ālaṃ for alaṃ).
- Unmarked words read wrongly as one word: `karmavadhādayaḥ` (karmavat + hādi), `pratyayamayaṃ` three times (a verb form), `catvāry` twice
  (catu + ār), `kadācin` (kadā + na + cit), `śāśvatāśāśvatādy` (the members right, the form read as a dual).
- Not read (the model analyses them itself): `cen` five times, `kaścin` twice, `kaścic`, `kaścij`, `kāṃścin`, `trīṇy` twice (a final changed before the
  next word), `chrotṛśrotavyakādi` and `chāśvatādayaḥ` (ś written ch after a final c), `dṛṣtir`.
- In the Stage 1 prompt: the list of possible words of address is 38 words long and nearly all are locatives in -e (`sati`, `niruddhe`, `gamyamāne`);
  `deva` is kept as a title (27.15 and 27.16); `Gautama` (27.30) is not on the list of names.

## Five places in the source file that look like slips

They are reported to the author, not changed (the file is theirs).

| line | as it stands | what one expects |
| ---: | :--- | :--- |
| 435 | `draṣṭânya eva śrotānyo` | `śrotânyo` (śrotā anyo: the junction is marked in `draṣṭânya` beside it); kavi now reads `śrotānyo` as one compound |
| 720 | `tathaârṇam` | `tathârṇam` (tathā ṛṇam), as line 771 writes `nirmimītârddhisaṃpadā`; kavi cuts it as `tathaa` + `ṛṇam` |
| 856 | `yan nirudhaṃ ca` | `niruddhaṃ` (20.5; found by the Stage 2 model, call 7) |
| 1383 | `dṛṣtir` | `dṛṣṭir` |
| 820, 916 | `nāmâikonaviṃśatitamaṃ`, `nāmâikaviṃśatitamaṃ` | `nāmaîko…`, as line 499 writes `nāmaîkādaśamaṃ` (both spellings are read) |
