# Reading & Audit — *Dharmaskandha* (`agent-neon`)

**Date:** 2026-12-29
**Source edition:** `gretil:sa_dharmaskandha` — Siglinde Dietz (1984), *Fragmente des Dharmaskandha*, supplemented by Kazunobu Matsuda (1986), *Newly Identified Sanskrit Fragments of the Dharmaskandha in the Gilgit manuscripts* (Gilgit folios 3–22, 26–27).
**Preprocessing:** Stripped editorial restoration italics `*` and escaped virāma `\*` (so `kavi` does not split words mid-stem), converted `/` → `|` and `//` → `||`, converted folio-edge `///`, `+ + +`, `.. ..`, and leading fragment hyphens `-` to `...`, stripped stray `(5)` on line 155, and promoted the 19 numbered section headers to Markdown `## N. ...` headings.
**Scope:** Complete surviving Sanskrit text in 4 restartable parts (`p01`–`p04`), 19+ topical sections (contingent coarising §§1–14, five dangers/enmities §15, *upāsaka* §16, five training rules §17, four immeasurables *maitrī*–*upekṣā* §§18–19+), 356 paragraphs, 9,558 source words → [merged/english.md](file:///Users/christie/Repositories/Pali/kavi/docs/eval/Dharmaskandha-neon/2026-12-29/merged/english.md) and [merged/interlinear.md](file:///Users/christie/Repositories/Pali/kavi/docs/eval/Dharmaskandha-neon/2026-12-29/merged/interlinear.md).

---

## 1. Run Metrics (All 4 Parts Combined)

| Metric | Value |
|---|---|
| Parts / sections | 4 parts (`p01`–`p04`), 19+ surviving topical sections |
| Source / English / Interlinear parity | **356 / 356 / 356 paragraphs** (0 mismatches) |
| Interlinear sentences & tokens | **1,295 uniform 4-line stanzas**, 10,201 tokens (106 `?()` unknown = 1.04%, 0 grouped paragraphs, **0 L2/L3 token mismatches**) |
| Model calls | **87 calls** (4 `stage1`, 24 `stage2`, 15 `stage3.copy`, 36 `stage3`, 8 `stage3.judge`) |
| Elapsed time | **15,559.3 s** (4h 19m total across `p01`–`p04`: 3,704.1 s + 3,605.3 s + 3,858.3 s + 4,391.6 s) |
| Tokens | **3,741,666** (3,349,697 prompt + 391,969 output) |
| Stage 2 coverage | 0 words unanswered; 26 compound glosses re-asked (4 changed); 1,670 model parse overrides vs lexicon candidate 1 |
| Stage 3 surgical loop | 1,317 units (1,277 unchanged, 35 edited, 5 written new, 0 glosses stood in); 71 edits proposed & applied (7 grammar-grounded, 59 meaning-grounded, 0 refused); 8 judge calls (**40 kept**, 24 put back); problems reduced 126 → 98; **4/4 parts converged** (0 backstops) |

---

## 2. Translation Quality & Stage 1 vs Stage 3 Assessment

- **Prose and Abhidharma precision:** Both the *pratītyasamutpāda* exposition with *sūtra* quotations and *uddāna* summaries (§§1–14) and the *upāsaka* / five training rules / four immeasurables sections (§§15–19+, including the fragmentary Matsuda folios) read crisply, preserving the technical Abhidharma distinctions (*cittacaitasikā dharmāḥ*, *cittaviprayuktāḥ saṃskārāḥ*, *karmabhava* vs *upapattibhava*, *parītta* vs *apramāṇa* *cetaḥsamādhi*) and faithful `...` markers at manuscript lacunae.
- **Stage 3 surgical accuracy:** Spot checks of `stage3.edits.json` show targeted grammatical and semantic fixes with zero degradation:
  - `p01` `21.2` (`āgamya`): `"coming upon"` → `"depending on"`.
  - `p01` `47.7` (`kumārakasya`, gen. sg.): restored genitive linkage `"the consciousness of a young, tender boy"` instead of `"in a young, tender boy"`.
  - `p03` `7.1` & `26.3` (`asati` = *na + sat*): `"is altogether absent"` → `"there is altogether no fuel"` / `"there is no existence whatsoever"` (restoring explicit negation).
  - `p04` `7.7` (`rudhirasya`, gen. sg.): restored genitive attachment onto the dative action nouns `"the raising, generating, producing, bringing forth, and manifesting of"`.
- **Clean baselines verified across the entire text:**
  - **0** US spellings; **0** curly quotes; **0** `a/an` mismatches; **0** `the of` / `of in` broken phrases; **0** doubled words; **0** MW/BHSD leaks in English; **0** L2/L3 token mismatches; **0** grouped interlinear paragraphs.
  - **0** occurrences of `enlightenment`, `noble truth`, `clinging`, `grasping`, `appropriation`, `fetter`, `element`, `aggregate`, `volitional formation`, `dependent origination`, `worldling`, `Blessed One`, `Venerable`, `monk`, `nun`, `mendicant`, `Dhamma`, `Nibbāna`, `Saṅgha`, `mindfulness`, `loving-kindness`, `holy life`, `concentration`, `trance`, `morality`, `precepts`, `faith`, `corruptions`, `afflictions`, `suffering`, `perception`, or `solitary Buddha`. *(The 2× `becoming` are ordinary English participle `"becoming delighted"`, not `bhava`.)*

---

## 3. Minor Items to Clean Up Before Delivery to `meobtis-en`

1. **Interlinear L3 BHSD dictionary leak (6×):** In `110.1`, `110.2`, `110.6`, `110.10`, `111.1`, `111.2`, `gṛhapate` leaked the raw BHSD entry `gṛhapati (= Pali gahapati), lit. householder, in ˚tiratna, as one of the 7 ‘jewels’ of a cakravartin: LV` into L3 → replace with `householder`.
2. **Interlinear L2 `bhaga+yuṣmad` (1×):** `169.1` (`bhagavāṃ`) → fix to `🚹⨀①(bhagavat)`.
3. **Interlinear L3 avoided glosses (12×):** `clinging` (10× → `fuel`) and `outflows` (2× → `defilements`).
4. **English `outflows` (2×, lines 351 & 353):** `exhaustion of the outflows` → `exhaustion of the \`āsrava\` (defilements)` / `exhaustion of the āsravas`.
5. **English `A bhikṣavo, bhikṣus,` (1×, line 29 / `4.2`):** `lint.py` vocative leak (`ahrīmān bhikṣavo bhikṣur`) → `A bhikṣu, bhikṣus,`.
6. **English sentence-initial lowercase (5×):** `. for, bhikṣus,` (L35), `? tṛṣṇā` / `? vedanā` / `? sparśa` (L355), `. "upādāna` (L415) → capitalise cleanly (leaving `... saṃskāras` at L745 lowercase after the folio lacuna).
7. **Missing terminal periods (2× in `p02`, lines 203 & 205):** `Feeling has contact as cause` → `Feeling has contact as cause.`
8. **Cross-part duplicate first-use glosses:** 56 glossary terms glossed across multiple parts (184 total → 83 unique); deduplicate to single first occurrence across the full merged text.
9. **Small lexical polish (`p04`):** `keepers of bandhana (bondage)` (`bandhanapālakāḥ`, line 17 of `p04`) → `jailers` (or `prison-keepers`), since this is an occupation list (butchers, fowlers, robbers, executioners, jailers, informers).

---

## 4. Post-Cleanup Verification

Raw merged outputs are preserved in `merged-raw/`, and [clean_merged.py](file:///Users/christie/Repositories/Pali/kavi/docs/eval/Dharmaskandha-neon/2026-12-29/clean_merged.py) resolved all 9 items cleanly across both [merged/english.md](file:///Users/christie/Repositories/Pali/kavi/docs/eval/Dharmaskandha-neon/2026-12-29/merged/english.md) and [merged/interlinear.md](file:///Users/christie/Repositories/Pali/kavi/docs/eval/Dharmaskandha-neon/2026-12-29/merged/interlinear.md): 356/356 paragraphs, 1,295/1,295 uniform 4-line interlinear stanzas, 0 L2/L3 token mismatches, 0 `bhaga+yuṣmad`, 0 BHSD leaks, 0 avoided words in English or L3, 0 `A bhikṣavo`, 0 sentence-initial lowercase glitches, 0 missing periods, and 101 cross-part duplicate first-use glosses deduplicated cleanly.
