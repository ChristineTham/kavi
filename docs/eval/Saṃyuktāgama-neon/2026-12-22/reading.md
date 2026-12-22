# Reading and Audit: Saṃyuktāgama (966–972) (Gemini Neon, 2026-12-22)

## Source & Preparation
- **Source:** `/Users/christie/Repositories/Sanskrit/gretil/texts/religious-literature/buddhist/s/Saṃyuktāgama (966-972 according to the Chinese canon).md` (`gretil_id: sa_saMyuktAgama-966-972-according-to-the-chinese-canon`; N. Hosoda 1989–1991, *Sanskrit Fragments from the Parivrājakasaṃyukta of the Saṃyuktāgama*, 7 discourses corresponding to Chinese SĀ 966–972, 2,763 words).
- **Pre-run cleanup** ([sa966-972-clean.md](sa966-972-clean.md)):
  1. Stripped 545 inline `*` manuscript-restoration italics markers and Markdown escapes (`\*`, `\.`, `\+`).
  2. Stripped 1 inline German editorial note (`–hier immer puṣkaraṇyās erg.–` on line 79).
  3. Converted the 7 Hosoda discourse headers (stripping `V2:`/`V1:`/`R5:`/`V3:` and `SĀ(Hos1–3)` sigla) into `## Sūtra 966: Pūrṇika` through `## Sūtra 972: Brāhmaṇasatyāni`, and split numbered sections into 73 distinct paragraphs (`966.4`–`972.8`).

## Run Summary & Timings
Single-pass run through `kavi_agent.py` with fresh Gemini Neon subagents (`kavi-model`), zero errors, zero thinking overruns, zero Stage 2 unanswered words or halvings:

| Stage | Calls | Seconds | Notes |
|---|---:|---:|---|
| Stage 1 | 1 | 296.0 | 1 pass, 81 blocks, 2,581 → 5,043 words, complete & matched |
| Stage 2 | 6 (5 + 1 compound) | 2,280.9 | 333 units asked, 0 unanswered, 0 halvings |
| Stage 3 | 10 (3 copy, 6 edit, 1 judge) | 1,281.1 | 7 edits kept, 4 put back, converged cleanly |
| **Total** | **17** | **4,364.8 (~72m 45s)** | Exit 0 |

## Quality Audit

### What went well
- **Zero Victorian / forbidden terms & zero US spellings:** Confirmed 0 occurrences of `enlightenment`, `noble truth`, `clinging`, `fetters`/`fettered`, `effluents`, `cankers`, `taints`, `influxes`, `aggregates`, `volitional formations`, `dependent origination`, `worldling`, `Blessed One`, `venerable`, `monks`, `element(s)`, `Thus have I heard`, or US spellings across all 80 paragraphs.
- **Strong compound-term consistency:** Our new `_enforce_first_use_conventions()` fix kept `dṛṣṭi`, `saṃskṛta`, `anitya`, `duḥkha`, `upādāna`, `vedanā`, `sparśa`, `samudaya`, `nirodha`, `satya`, `citta`, `loka`, `gāthā`, `brahmacarya` consistent across compounds and repeated refrains.
- **Exact paragraph alignment:** 80/80 blocks aligned cleanly between source and English.

### Minor items to clean up before delivery to `meobtis-en`
1. **Participle false positive on `vedanā` in `969.15` & `969.16` (`english.md` & `interlinear.md` line 4):**
   - The new compound harmoniser replaced the English participle `"feeling"` (`vedayānaḥ`) with `vedanā`, producing `"When vedanā a vedanā bounded by the body, he discerns as it really is: 'I am vedanā a vedanā bounded by the body'"` (6 occurrences across `969.15`–`969.16`). Restore `"feeling"` for the participle (`When feeling a vedanā...`, `I am feeling a vedanā...`, `Even when feeling a vedanā...`), and add a participle guard for `feeling` (`vedanā`) in `pipeline.py`.
2. **`969.12`: `cāturmahābhūtika` rendered as `"consists of the four great primaries"`:**
   - Update to `"consists of the four great components"` (matching `mahābhūta → great components`).
3. **Interlinear line-2/line-3 fixes (`interlinear.md` only):**
   - **7 lines** of `gṛhapate` have Edgerton dictionary text (`gṛhapati (= Pali gahapati), lit. householder, in ˚tiratna, as one of the 7 ‘jewels’ of a cakravartin: LV`) → `gṛhapati`.
   - **10 lines** of `agnivaiśyāyana` (Dīrghanakha's gotra name) have dictionary text (`agni (√ ag, Uṇ.) fire...`) → `Agnivaiśyāyana`.
   - **5 lines** (`L335`, `L622`, `L1134`, `L1416`, `L1461`) misparse `bhagavāṃ` as `*️⃣🤟🚹⨁①🆎(bhaga+yuṣmad)` → `🚹⨀①(bhagavat)`.
4. **3 missing leading paragraph numbers (`967.6`, `968.8`, `968.9`)** where the source paragraph begins with a `........` lacuna.
5. **Minor wording / consistency polish:**
   - Replace Pāḷi `Dhamma` → Sanskrit `Dharma` in `966.5`, `966.6`, `969.18`, `970.1`, `970.5`.
   - Harmonise remaining bare English glossary terms: `968.5` `"My view is"` → `"My dṛṣṭi is"`, `968.7` `"is constructed"` → `"is saṃskṛta"`, `"is impermanent"` → `"is anitya"`, `969.7` `"non-fuel"` → `"non-upādāna"`, `969.12` `"A disciple of the liberated"` → `"An āryaśrāvaka"`, `969.17` `"without fuel"` → `"without upādāna"`, `972.6` `"mind accompanied by friendliness"` → `"citta accompanied by `maitrī` (goodwill)"`.
   - `971.6`: `"parivrājakāḥ Pīṭha"` → `"parivrājaka Pīṭha"` (singular).
   - `971.9`: `"in your well-expounded teaching"` → `"in this well-expounded teaching"`.

## Status
- Kept under `docs/eval/Saṃyuktāgama-neon/2026-12-22/` (raw run in `run/`, cleaned delivery files in `delivered/`).
- Cleaned and delivered to `meobtis-en/{en,interlinear}/Saṃyuktāgama (966-972 according to the Chinese canon).md`, indexed in `meobtis.github.io` (`/translations/samyuktagama/`), and added the `vedanā`/participle guard to `src/kavi/pipeline.py`.
