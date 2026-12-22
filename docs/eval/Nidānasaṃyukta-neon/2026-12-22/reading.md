# Reading and Audit: Nidānasaṃyukta (Gemini Neon, 2026-12-22)

## Source & Preparation
- **Source:** `/Users/christie/Repositories/Sanskrit/gretil/texts/religious-literature/buddhist/n/Nidānasaṃyukta.md` (`gretil_id: sa_nidAnasaMyukta`; C. Tripāṭhī, *Fünfundzwanzig Sūtras des Nidānasaṃyukta*, Berlin 1962, Sanskrittexte aus den Turfanfunden VIII; 25 sūtras, 997 lines, ~10,200 body words).
- **Pre-run cleanup** (recorded in [manifest.json](manifest.json)):
  1. Stripped 2,930 inline `*` manuscript-restoration italics markers inside words so kavi does not split tokens mid-word.
  2. Stripped 3 inline German/editorial critical-apparatus notes in `{...}` (lines 343, 347, 424).
  3. Converted the 25 plain-text sūtra title lines into `##` Markdown headings, removed German parenthetical titles (`(Baum)`, `(Lampe)`, etc.), separated `Sūtra 3` and `Sūtra 4`, and split the mid-line `Sūtra 25` heading on line 951 onto its own heading line.
  4. Normalised `// //` on line 893 (`24.2a` verse) to `//`.
  5. Split cleanly at sūtra boundaries into 3 restartable parts:
     - `p01`: Sūtras 1–7 (`vṛkṣa I` – `markata`, 3,539 words)
     - `p02`: Sūtras 8–16 (`dvayaṃ kāṣṭhe` – `ādisūtra`, 3,058 words)
     - `p03`: Sūtras 17–25 (`bhikṣu` – `abhavya`, 3,601 words)

## Run Summary & Timings

All three parts ran sequentially through `kavi_agent.py` with fresh Gemini Neon subagents (`kavi-model`), zero errors, zero thinking overruns, and zero Stage 2 unanswered words or halvings.

| Part | Sūtras | Units | Calls (S1/S2/S3) | Stage 1 (s) | Stage 2 (s) | Stage 3 (s) | Wall Total (s) | S3 Edits Kept / Put Back |
|---|---|---:|---|---:|---:|---:|---:|---|
| `p01` | 1–7 | 522 | 25 (1 / 7 / 17) | 292.9 | 2,478.2 | 2,215.6 | 4,996.6 | 10 / 2 (1 written new) |
| `p02` | 8–16 | 365 | 22 (1 / 6 / 15) | 344.2 | 2,193.5 | 2,058.0 | 4,603.2 | 9 / 13 |
| `p03` | 17–25 | 483 | 25 (1 / 7 / 17) | 359.5 | 2,397.3 | 2,309.7 | 5,077.8 | 24 / 11 |
| **Total** | **1–25** | **1,370** | **72 (3 / 20 / 49)** | **996.6** | **7,069.0** | **6,583.3** | **14,677.6 (~4h 05m)** | **43 / 26** |

- **Merged outputs:**
  - [merged/english.md](merged/english.md): 999 lines, 18,910 words, 490 paragraphs (exact 1:1 match with the 490 non-title source paragraphs, zero length-ratio outliers).
  - [merged/interlinear.md](merged/interlinear.md): 6,785 lines, 63,800 words, zero first-token alignment mismatches.

## Quality Audit

### What went well
- **Glossary & style compliance (0 forbidden hits):** Zero occurrences of `dependent origination`, `dependently arisen`, `noble truth`, `enlightenment`, `Blessed One`, `venerable`, `Thus have I heard`, `suffering`, `aggregate(s)`, `clinging`, `monk(s)`, German leftovers, or US `-ize`/`-or` spellings (`practice` appears 26× strictly as a noun paired with verb `practises`, and `ageing` / `analyses` use Australian spelling).
- **Stage 3 self-correction:** In `p03`, `stage3.copy` initially confused internal segment numbers `17.1`–`19.2` with Tripāṭhī source paragraph numbers `17.1`–`19.2`, placing Sūtras 17–19.2 text onto Sūtra 19.5a–19.6. Stage 3's grounded edit loop and judge caught and repaired every one of those shifted units back to the true `19.5a`–`19.6` Sanskrit sentences.
- **Stage 2 parses:** Zero `bhaga+yuṣmad` misparses and zero unanswered tokens across 1,370 units.
- **Prose & doctrinal clarity:** The 25 sūtras—including the *Nagarasūtra* (Sūtra 5), *Naḍakalāpika* (Sūtra 6), *Kātyāyana* (Sūtra 19), *Acelakāśyapa* (Sūtra 20), *Dṛṣṭisampanna* (Sūtra 23), *Bhūtam idam* with the *Pārāyaṇa* Ajita verse (Sūtra 24), and *Abhavya* (Sūtra 25)—read clearly and preserve manuscript lacunae (`...`) accurately.

### Minor items to clean up before delivery to `meobtis-en`
1. **Six `Mahākoṣṭhila.<num>` numbering manglings in Sūtra 23 (`english.md` & `interlinear.md` line 4):**
   - Paragraphs `23.2`, `23.3`, `23.7a`, `23.7f`, `23.17f`, and `23.19` appear as `Mahākoṣṭhila.2`, `Mahākoṣṭhila.3`, `Mahākoṣṭhila.7a`, `Mahākoṣṭhila.7f`, `Mahākoṣṭhila.17f`, `Mahākoṣṭhila.19` (`stage3.pass2b.txt` had the correct `23.*`; kavi's post-pass rewrote `23` to `Mahākoṣṭhila`). Restore `23.`.
2. **Stray paragraph-boundary numbers / heading leaks from `stage3.copy` (`english.md` & `interlinear.md` line 4):**
   - Heading `## Sūtra 1: The Tree I 1.1` → `## Sūtra 1: The Tree I`, and restore `1.1 ` on paragraph `1.1`.
   - Trailing next-paragraph numbers / headings in `p03` (`17.1` starts with `Sūtra 17: bhikṣu 17.1` and ends with `17.2.`; `17.2` ends with `17.3.`; `17.5` ends with `Sūtra 18: brāhmaṇa 18.1.`; `18.1`–`18.3` end with `18.2.`–`18.4.`; `18.7` ends with `Sūtra 19: Kātyāyana 19.1.`; `19.1` ends with `19.2.`; `20.1` ends with `20.2.`; `20.2` ends with `20.3.`; `22.1` ends with `22.2.`).
   - Restore missing leading paragraph numbers on the corresponding paragraphs (`1.1`, `3.2`–`3.6`, `5.12`, `6.3`, `7.14`, `9.2`, `9.5`, `17.2`–`17.3`, `18.1`–`18.4`, `19.1`–`19.2`, `20.2`–`20.3`, `22.2`).
3. **28 interlinear line-3 dictionary-entry leaks (`interlinear.md` only):**
   - **24 occurrences** of Tripāṭhī sub-paragraph letter `a` (e.g. `6.7a`, `10.1a`, `20.7a`, `22.2a`) glossed as Edgerton BHS `1) prefixed to finite verbs, as rarely in` → replace with `a`.
   - **7 lines** in Sūtra 22 glossing the proper name `Bhūmika` with Edgerton BHS `bhūmika, ifc. (bhūmi 4 plus -ka), belonging to … stage, of Bodhisattvas, in eka-˚kāḥ, dvi-˚kāḥ, etc., down to daśa-˚kāḥ: Kv` → replace with `Bhūmika`.
4. **Small wording / heading polish (`english.md` & `interlinear.md` line 4):**
   - Sūtra headings left in Sanskrit (`## Sūtra 15: śūnyatā`, `## Sūtra 17: bhikṣu`, `## Sūtra 18: brāhmaṇa`, `## Sūtra 19: Kātyāyanaḥ` → drop nominative `-ḥ` on `Kātyāyana`, or keep consistent with the other translated headings).
   - `13.7`: `"to making an extreme of duḥkha"` (`duḥkhasyāntakriyāyai`) → `"to making an end of duḥkha"`.
   - `14.12`, `15.8c`: bare `prahīṇa` left untranslated in English → `"abandoned"` / `"given up"` (matching `15.10c`).
   - `25.10`–`25.11`: `"āryas"` / `"ārya Dharma"` → optional alignment to `"liberated ones"` / `"Dharma of the liberated"`.
   - First-use glossary glosses (`backtick (gloss)`) reset once at the start of `p02` and `p03`; optionally deduplicate across the merged file on delivery.
   - Note: `23.13f` is empty in the GRETIL source itself (a lacuna in Tripāṭhī's edition).

## Status
- Kept under `docs/eval/Nidānasaṃyukta-neon/2026-12-22/` (raw merged files in `merged/`, cleaned delivery files in `delivered/`).
- Cleaned and delivered to `meobtis-en/{en,interlinear}/Nidānasaṃyukta.md` and indexed in `meobtis.github.io` (along with the two Diamond Sūtra translations in `meobtis-en`: Schøyen and Gilgit).
