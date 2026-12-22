# Reading and Audit: Dhvajāgrasūtra (Gemini Neon, 2026-12-23)

## Source & Preparation
- **Source:** `/Users/christie/Repositories/Sanskrit/gretil/texts/religious-literature/buddhist/d/Dhvajāgrasūtra.md` (`gretil_id: sa_dhvajAgrasUtra`; E. Waldschmidt, *"Kleine Brāhmī-Schriftrolle"*, Göttingen 1959 / 1967, pp. 8–13 / 379–383; 20 numbered sections).
- **Pre-run cleanup** (recorded in [manifest.json](manifest.json)):
  1. Removed duplicate plain-text `Dhvajāgrasūtra` title line.
  2. Stripped 16 inline `*` manuscript-restoration italics markers (`saṃpanna*ḥ*`, `puruṣadamyasārathi*ḥ*`, `bhikṣava*ḥ*`, `eka*d*ā`, `uttrās*a*ty`).
  3. Removed 3 inline English editorial notes recording SHT/BLSF manuscript variants (`SHT III 504 only *śrāvastyām*`, `SHT III 504: *āmantrayati /*`, and the BLSF/SHT note on paragraph 5).
  4. Formatted the 20 Waldschmidt sections as plain paragraphs in `Dhvajāgrasūtra.paras.md` (an initial run `run/` used Markdown ordered-list `1.`–`20.` prefixes, which caused kavi to treat the units as list items and omit the four-line interlinear stanzas; `run-paras/` reused `run/stage1.txt` and re-ran Stages 2–3 cleanly so `interlinear.md` renders all 27 four-line stanzas).

## Run Summary & Timings

All calls ran through `kavi_agent.py` with fresh Gemini Neon subagents (`kavi-model`), zero errors, zero thinking overruns, and zero Stage 2 unanswered words.

| Stage | Calls | Seconds | Prompt / Output Tokens | Notes |
|---|---:|---:|---|---|
| Stage 1 (`run/stage1.txt`) | 1 | 226.9 | 3,760 / 753 | 1 pass, 248 source words → 496 English words |
| Stage 2 (`run-paras`) | 1 | 305.0 | 33,222 / 8,086 | 27 units asked, 0 unanswered, 45 model parse departures |
| Stage 3 (`run-paras`: copy + edit + judge) | 3 | 235.8 | 20,972 / 1,205 | 4 edits proposed/applied, 3/3 kept, 0 put back; problems 3 → 0; converged |
| **Active Pipeline Total** | **5** | **771.1 (~12m 51s)** | **57,954 / 10,044** | *(Initial list-format run `run/` took 8 calls / 876.7 s; both runs preserved)* |

- **Outputs (`run-paras/`):**
  - [run-paras/english.md](run-paras/english.md): 20 paragraphs, 507 words (exact 1:1 match with Waldschmidt's 20 sections).
  - [run-paras/interlinear.md](run-paras/interlinear.md): 136 lines, 27 four-line interlinear stanzas (`1.1`–`20.2`).
  - [run-paras/report.md](run-paras/report.md): full per-unit report and warnings.

## Quality Audit

### What went well
- **Zero Victorian / avoided words & Australian spelling:** Zero hits for `enlightenment`, `noble truth`, `clinging`, `element`, `fetter`, `effluent`, `canker`, `taint`, `influx`, `aggregate`, `volitional formation`, `dependent origination`, `Blessed One`, `Venerable`, `monk`, or US spellings.
- **Zero line-3 dictionary-entry leaks:** All 27 line-3 gloss rows in `run-paras/interlinear.md` are clean, concise contextual glosses.
- **Stage 3 vs Stage 1:** Stage 3 fixed Stage 1's misspelling `Śakru` → `Śakra` in both `7.1` and `13.2`, rendered `trāyastriṃśān` as `Thirty-three` (`7.1`), and reduced check problems from `3` to `0` in a single pass.
- **Doctrinal & invariant accuracy:** `evaṃ mayā śrutam` → `Thus heard by me`; `yāvad` → `and so forth up to`; complete ten-epithet Buddha recollection formula (`5.1`, `15.1`) and Śakra vs Tathāgata contrast (`13.2`–`17.1`) read clearly and accurately.

### Minor items to clean up before delivery to `meobtis-en`
1. **Article & glossary consistency (`english.md` & `interlinear.md` L4):**
   - `3.1`: `an `śūnya` (empty) dwelling` → `a `śūnya` (empty) dwelling`.
   - `10.1`: `an empty dwelling` (from BHS short-u spelling `śunyāgāragatānāṃ`) → `a śūnya dwelling`.
   - `13.2` & `16.1`: introduce `` `dveṣa` (hatred) `` and `` `moha` (delusion) `` at their first occurrence in `13.2` (`with `rāga` (passion), with `dveṣa` (hatred), and with `moha` (delusion)`) and use bare `dveṣa` and `moha` in `16.1` (`free from rāga, free from dveṣa, and free from moha`).
2. **Vocative `māriṣā` (`8.1`, `english.md` & `interlinear.md` L4):**
   - `It may happen, good friends,` → `Māriṣāḥ, it may happen` (or `It may happen, māriṣāḥ,`), keeping the customary Buddhist Sanskrit form of address untranslated (matching Stage 1 and L3 `māriṣāḥ`).
3. **Interlinear Line 2 parses (`interlinear.md` only):**
   - **7× `*️⃣🤟🚹⨁①🆎(bhaga+yuṣmad)`** (`1.2`, `2.1`, `5.1`, `11.2` [2×], `15.1`, `19.1`, from anusvāra `bhagavāṃ`) → `🚹⨀①(bhagavat)`.
   - **BHS compound/word splits in L2:** tidy `13.2` `sadveṣaḥ` (`sat+veṣa` → `sa+dveṣa`), `samoha` (`sam` + `ūha` → `sa+moha`), `aparimukto` (2× `ap+na` + `ukta` → `na+parimukta`), `13.2`/`16.1` `jātijarāvyādhimaraṇaśokaparidevaduḥkhadaurmanasyopāyāsebhyaḥ` (split at `vyādhi`/`na+raṇa` → single ablative plural compound), `8.1` `samabhirūḍhāṇām`, `14.1` `uttrāsaty`/`palāyaty`, and `17.1`/`18.1` `anuttrāsī`/`apalāyinaḥ`.

## Status
- Kept under `docs/eval/Dhvajāgrasūtra-neon/2026-12-23/` (`run/` preserves the initial list-format run; `run-paras/` holds the raw 4-line interlinear run; `delivered/` holds the cleaned delivery files).
- All listed minor items cleaned into `delivered/{english,interlinear}.md`, written to `meobtis-en/{en,interlinear}/Dhvajāgrasūtra.md`, and indexed in `meobtis.github.io` (`/translations/dhvajagrasutra/`).
