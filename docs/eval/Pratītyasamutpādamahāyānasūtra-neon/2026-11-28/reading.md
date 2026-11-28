# Reading: Pratītyasamutpādamahāyānasūtra (kavi-translate with Gemini Neon)

*(This reading is my own audit of the `agent-neon` run on 2026-11-28, not an independent reviewer pass.)*

## Run summary

- **Source:** `/Users/christie/Repositories/Sanskrit/gretil/texts/religious-literature/buddhist/p/Pratītyasamutpādamahāyānasūtra.md` (145 source words, 15 units)
- **Model:** `agent-neon` (fresh Gemini 4 Neon subagent per call via `.agents/skills/kavi-translate`)
- **Total calls:** 9 (`stage1`: 1, `stage2`: 2, `stage3.copy`: 1, `stage3`: 4, `stage3.judge`: 1)
- **Wall time:** 828.1 s total across driver + 9 subagent calls
- **Kept run folder:** `docs/eval/Pratītyasamutpādamahāyānasūtra-neon/2026-11-28/run/`
- **Exchange folder:** `docs/eval/Pratītyasamutpādamahāyānasūtra-neon/2026-11-28/exchange/`
- **Timing log:** `docs/eval/Pratītyasamutpādamahāyānasūtra-neon/2026-11-28/timing.jsonl`

| Call | Stage | Subagent time (s) | Prompt tokens (est.) |
| :--- | :--- | ---: | ---: |
| 1 | `stage1` | 104 | 3,410 |
| 2 | `stage2` | 198 | 23,289 |
| 3 | `stage2 (compound glosses)` | 23 | 751 |
| 4 | `stage3.copy` | 38 | 2,029 |
| 5 | `stage3` (pass 1) | 103 | 11,363 |
| 6 | `stage3` (pass 2) | 78 | 12,323 |
| 7 | `stage3` (pass 3) | 65 | 11,789 |
| 8 | `stage3.judge` | 25 | 4,289 |
| 9 | `stage3` (pass 4) | 43 | 11,393 |

## Stage 1 vs Stage 3

- **14 of 15 units** remain Stage 1's own sentences unchanged; **1 unit (1.4)** was edited by Stage 3 (7 words replaced out of 401).
- In **1.4**, Stage 3 fixed two genuine compound misreadings in Stage 1:
  - `caityanamaskriyāmaṇḍanāḥ`: `"devoted to shrines, homage, ritual action, and adornment"` → `"having homage to shrines as their adornment"` (kept by judge).
  - `brahmacaryapuṇyaprasavāḥ`: `"generating the optimal life and merit"` → `"generating the merit of the optimal life"` (kept by judge).
- No sentence in Stage 3 is worse than Stage 1.
- Stage 3 also proposed `Ārya` → `Liberated` (1.1, 5.1) and `śramaṇa` → `wanderer` (2.2), which the judge reverted.

## Code, lexicon, and checker issues surfaced (for improving kavi)

1. **Glossary replacement double-word bug (`lint.py`):**
   - In **2.1**, Stage 1 correctly wrote `"from a primary cause ... their primary cause"`. Because `hetu` has glossary entry `primary cause | cause`, the checker replaced `cause` inside `primary cause` with `primary cause`, producing `"a primary `hetu` (primary cause) ... their primary primary cause"` (and `"primary primary cause"` in line 3 glosses).
2. **Article mismatch after technical-term wrapping (`lint.py`):**
   - In **3.3**, `"an awakening tree"` became `"an `bodhi` (awakening) tree"` instead of `"a `bodhi` (awakening) tree"`.
3. **Title bleed into Unit 1.1 (`stage3.copy` / `segment.py`):**
   - Stage 1 translated the H1 heading as paragraph 1 (`The Sūtra of the Great Vehicle on Contingent Coarising.`), and `stage3.copy` prepended it to Unit 1.1, duplicating the title in 1.1.
   - Also in 1.1, the GRETIL edition marker `*(**Vaidya 119**)*` was tokenised as a Sanskrit word `Vaidya` (`🚹⨀①(vaidya)`), producing the warning `source word left in the English: vaidya`.
4. **Long compound sandhi splitting (`sanskrit.py`):**
   - **1.3 `jitāśvādimahāśrāvakaiḥ`** split into `jitāśvādim` + `ahā` ("by speaking") + `aśrāvakaiḥ` ("with non-disciples") instead of `jitāśva + ādi + mahā + śrāvakaiḥ`.
   - **1.3 `āryamaitreyāvalokiteśvaravajrahastādibhirbodhisattvairmahāsattvaiḥ`** split at `ādibhiḥ` into `avalokiteśvaravajrahastāt` + `ibhiḥ` ("this").
   - **1.3 `mahābrahmasahāṃpatinārāyaṇamaheśvarādibhirdevaiḥ`** failed to split (`?`).
   - **4.2 `sarvāvatī`** split into `sarvā` + `āvatī`; **`sadevamanuṣyāsuragandharvalokaśca`** split into `sadevamanuṣyā` + `asuragandharvalokaḥ` + `ca`.
5. **Raw dictionary snippet leaked in Stage 2 gloss (`3.1`):**
   - In **3.1**, `avalokiteśvara` got gloss `"avalokita, (1) nt., and once ˚tā, (= Pali ˚ta, oftener ap"` after `--parse-policy auto` overrode the model's candidate 2 (`Avalokiteśvara`, masc voc sg) with candidate 3 (`🚻⨀⓪🆎(avalokita+īśvara)`).
6. **GRETIL source typos (not kavi bugs):**
   - **1.4 `bhaganān`** (for `bhagavān`); **4.2 `sa rve`** (space inside `sarve`, causing `?(rve)`).

## `--parse-policy auto` vs `--parse-policy model` (30 words overridden)

With `--parse-policy auto` (default), kavi kept the lexicon's first candidate for all 30 words where Gemini Neon selected a different candidate. Spot-checking the 30 overrides shows Gemini Neon was right on almost every one:

- **2.1 `ye`**: Neon chose candidate 2 (masc nom pl `yad`); lexicon #1 was `🚺⨀⓪(yad)` (fem voc sg), which also caused the false warning `describing word of address not written as ye (English)`.
- **2.1 `dharmā`**: Neon chose candidate 2 (`dharma` nom pl); lexicon #1 was `dharman` (nom sg).
- **2.1 `avadat`**: Neon chose candidate 8 (imperfect verb `vadati`); lexicon #1 was `na+vadat` ("not speaking").
- **3.1 `avalokiteśvara`**: Neon chose candidate 2 (`Avalokiteśvara` masc voc sg); lexicon override produced neuter compound + leaked dictionary snippet + false vocative epithet warning.
- **1.4 `dakṣiṇaṃ`, `jānuṃ`, `etat`; 3.3 `āmalakamātraṃ`, `caityaṃ`, `sūcīmātraṃ`, `bakulapuṣpamātraṃ`, `chatraṃ`, `brāhmaṃ`, `puṇyaṃ`; 3.4 `maraṇakālaṃ`; 3.5 `kālaṃ`; 4.2 `bhāṣitam`**: Neon chose accusative singular; lexicon #1 was nominative singular.
- **1.4 & 4.2 `bhagavato`**: Neon chose genitive singular; lexicon #1 was ablative singular.
- **1.4 `avocat`, 1.5 `avocat`, 4.1 `avocat`, 4.2 `abhyanandan`**: Neon chose active finite past/plural; lexicon #1 differed.
- **Recommendation:** For Gemini Neon runs, consider testing `--parse-policy model` on a follow-up run.

## Warnings in `report.md` (6 total)

1. **1.1:** `source word left in the English: vaidya` — from edition marker `*(**Vaidya 119**)*`.
2. **1.3:** `source word left in the English: pañcaśikhena, trāyastriṃśānāṃ` — proper names `Pañcaśikha` and `Trāyastriṃśa`.
3. **1.3:** `particle not rendered: sma (past)` — false positive (`was dwelling` already renders past tense).
4. **2.1:** `describing word of address not written as ye (English)` — false positive from lexicon #1 parsing `ye` as vocative.
5. **3.1:** `source word left in the English: avalokiteśvara` — proper name in vocative.
6. **3.1:** `describing word of address not written as avalokiteśvara (English)` — false positive from lexicon override parsing `avalokiteśvara` as a compound vocative epithet.

## What to check first

1. **Unit 2.1 (`english.md` & `interlinear.md`):** `"a primary `hetu` (primary cause) ... their primary primary cause"` (caused by `lint.py` double-replacing `cause` inside `primary cause`).
2. **Unit 1.1 (`english.md` & `interlinear.md`):** duplicated title sentence prepended before `(Vaidya 119)`.
3. **Unit 3.1 (`interlinear.md`):** leaked Edgerton dictionary snippet on `avalokiteśvara` line 3.
4. **Unit 1.3 (`interlinear.md`):** mis-split compounds `jitāśvādimahāśrāvakaiḥ` and `...vajrahastādibhir...`, and unsplit `mahābrahmasahāṃpatinārāyaṇamaheśvarādibhirdevaiḥ`.
