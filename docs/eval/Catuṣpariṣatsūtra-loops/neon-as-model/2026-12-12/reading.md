# Reading: Catuṣpariṣatsūtra Sections 1–21 (kavi-translate with Gemini Neon)

*(This reading is my own audit of the `agent-neon` run on 2026-12-12, continuing from the existing translation of the introduction / Varga E in `meobtis-en` and `docs/eval/Catuṣpariṣatsūtra-loops/neon-as-model/2026-11-28/`.)*

## Run summary

- **Source:** `/Users/christie/Repositories/Sanskrit/titus/texts/romanized/cps.md` (Sections 1–21, lines 117–1310), prepared as `cps-sections-1-21.md` with Section E omitted and Waldschmidt/TITUS manuscript-restoration parentheses `(` `)` removed so Sanskrit words remain intact for vidyut/Cologne lookup (4,597 source words, 446 units, 270 blocks).
- **Model:** `agent-neon` (fresh Gemini Neon subagent per call via `.agents/skills/kavi-translate`, orchestrated by `run_cps.py`)
- **Parse policy:** `model` (1,049 model departures from lexicon #1, 0 overridden; 12 compound gloss re-asks, 3 changed)
- **Total calls:** 40 (`stage1`: 1, `stage2`: 10, `stage2 (compound glosses)`: 1, `stage3.copy`: 8, `stage3`: 18 across 3 passes, `stage3.judge`: 2)
- **Wall time:** 5,397.3 s total (~90 min); 2,205,901 prompt tokens, 186,591 completion tokens, 0 failures, 0 thinking overruns
- **Kept run folder:** `docs/eval/Catuṣpariṣatsūtra-loops/neon-as-model/2026-12-12/run/`
- **Exchange folder:** `docs/eval/Catuṣpariṣatsūtra-loops/neon-as-model/2026-12-12/exchange/`
- **Timing log:** `docs/eval/Catuṣpariṣatsūtra-loops/neon-as-model/2026-12-12/timing.jsonl`
- **Delivery:** Not delivered to `meobtis-en` (awaiting author instruction).

## Stage 1 vs Stage 3

- **Stage 1** completed the entire 21-section continuation in **1 whole-text pass** (0 continuations, 0 tails, `complete: True`, `paragraphs matched to blocks: True`, 9,226 English words).
- **Stage 3** converged cleanly in 3 edit passes (`converged: True`, `backstop: False`, `oscillation: 2`):
  - **418 of 446 units** remain Stage 1's own sentences unchanged.
  - **28 units** were edited by Stage 3 (54 edits proposed and applied, 0 refused/ungrounded, 6 grammar / 48 meaning; 28 kept and 18 reverted by judge; 30 words replaced out of 9,271).
  - Code-detected problems dropped from **148 at the start to 111 at the end**.
- **Notable surgical improvements in Stage 3 (no sentence degraded):**
  - **Proper name fix (243.1, 245.1, 246.1, 251.1, 252.2):** `vimalo` was rendered as `"Pure,"` in Stage 1; Stage 3 fixed all 5 occurrences to `"Vimala,"` (one of Yaśa's four friends).
  - **Dangling participle grammar fix (217.1, 237.1):** Stage 1 had `"Seated to one side, the Bhagavān instructed..."` where `antaniṣaṇṇam` / `antaniṣaṇṇe` modifies the householder / aged mother and former wife, not the Bhagavān; Stage 3 corrected both to `"who was seated to one side"` / `"who were seated to one side"`.
  - **Glossary / doctrinal alignment (128.2):** `anāryaḥ` `"ignoble"` → `"not of the liberated"` (consistent with `ārya` = liberated).
  - **Untranslated Sanskrit compounds resolved:** `Brahmakāyika deities` → `deities of Brahmā's retinue` (1.1, 3.1, 4.1, 6.1, 8.1); `mahārājāno` → `great rulers` (26.1, 28.1); deva-realm list in 155.1 (`Cāturmahārājakāyika`, `Trayastriṃśa`, `Tuṣita`, `Nirmāṇarati`, `Paranirmitavaśavartin`) translated into natural English; `brahman` → `Brahmā` (81.2, 87.4); `pravaktā` `"a self-proclaimed teacher"` → `"myself a proclaimer"` (107.2).

## Warnings in `report.md` (196 total — overwhelmingly benign / canonical refrains)

- **51** `the same line as ...` — legitimate canonical refrains and repeated verses across sections.
- **44** `source word left in the English` — proper place/person names (`Urubilvā`, `Nairaṃjanā`, `Bārāṇasī`, `Ṛṣivadana`, `Senāyana`, `Tripusa`, `Bhallika`, `Mucalinda`, `Yaśa`, `Sabhāpati`, etc.) and untranslated honorifics/vocatives (`Bhagavān`, `Bhadanta`, `bhikṣus`, `āyuṣman`).
- **36** `particle not rendered` — mostly `eva`, `ca`, `api` absorbed naturally into idiomatic English phrasing or compound splits.
- **24** `describing word of address` — false positives on ordinary vocatives (`vaṇijau`, etc.).
- **3** `a negation of the analysis is not in the sentence` and **2** `dictionary-entry text in a word gloss: gṛhapati` — minor items to glance at during final editing.

## Minor items to check before delivery to `meobtis-en`

1. **Section 4.5 (`*[Nur in den Parallelen]*`):** Carried over verbatim from the TITUS edition (Waldschmidt's German note meaning *"Only in the parallels"*). Worth rendering in English (e.g. `*[Only in the parallels]*`) or footnoting when merging with Varga E.
2. **Unit 2.7 (`arhataḥ`):** Rendered as `"to that Tathāgata, arhataḥ, Samyaksaṃbuddha"` (genitive `arhataḥ` left inflected instead of `arhat`).
3. **Unit 20.7 (`jāti` at start of quote):** Lowercased `'jāti is destroyed for us...'` (same minor quirk seen in Varga E's E.24).
4. **Verse line breaks and interlinear layout:** Verse sections (e.g. 1.5, 1.7, 1.10–1.12, 21.4–21.5) preserve poetic line breaks cleanly in both `english.md` and `interlinear.md`.
5. **Merging with Varga E:** When you decide to deliver to `meobtis-en`, Sections 1–21 can be appended cleanly after Varga E (and the intro note in `meobtis-en/en/catuṣpariṣat sūtram.md` updated to reflect the full text).
