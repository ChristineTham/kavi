# Reading: Catuṣpariṣatsūtra (kavi-translate with Gemini Neon)

*(This reading is my own audit of the `agent-neon` run on 2026-11-28, not an independent reviewer pass.)*

## Run summary

- **Source:** `/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/mahāyānasūtra/catuṣpariṣat sūtram.md` (431 source words, 39 units)
- **Model:** `agent-neon` (fresh Gemini 4 Neon subagent per call via `.agents/skills/kavi-translate`)
- **Parse policy:** `model` (120 model departures from lexicon #1, **0 overridden**)
- **Total calls:** 6 (`stage1`: 1, `stage2`: 1, `stage3.copy`: 1, `stage3`: 2, `stage3.judge`: 1)
- **Wall time:** 713.4 s total
- **Kept run folder:** `docs/eval/Catuṣpariṣatsūtra-loops/neon-as-model/2026-11-28/run/`
- **Exchange folder:** `docs/eval/Catuṣpariṣatsūtra-loops/neon-as-model/2026-11-28/exchange/`
- **Timing log:** `docs/eval/Catuṣpariṣatsūtra-loops/neon-as-model/2026-11-28/timing.jsonl`
- **Previous `meobtis-en` pages backed up to:** `docs/eval/Catuṣpariṣatsūtra-loops/first-run/`
- **Delivered to (uncommitted, verified byte-for-byte):**
  - `/Users/christie/Repositories/Sanskrit/meobtis-en/en/sūtrapiṭaka/mahāyānasūtra/catuṣpariṣat sūtram.md`
  - `/Users/christie/Repositories/Sanskrit/meobtis-en/interlinear/sūtrapiṭaka/mahāyānasūtra/catuṣpariṣat sūtram.md`

| Call | Stage | Subagent time (s) |
| :--- | :--- | ---: |
| 1 | `stage1` | 109 |
| 2 | `stage2` | 232 |
| 3 | `stage3.copy` | 55 |
| 4 | `stage3` (pass 1) | 108 |
| 5 | `stage3.judge` | 26 |
| 6 | `stage3` (pass 2) | 56 |

## Stage 1 vs Stage 3

- **38 of 39 units** remain Stage 1's own sentences unchanged; **1 unit (2.3)** was edited by Stage 3 (5 words replaced out of 1,133).
- In **2.3**, Stage 3 caught and fixed a real compound misreading in Stage 1:
  - `tirobhāvaṃ`: `"the vanishing of an existent"` → `"disappearance"` (kept by judge).
- No sentence in Stage 3 is worse than Stage 1. Overall prose is natural, complete, and faithful across all 25 sections.

## Warnings in `report.md` (15 total — all benign / false positives)

- **2.8, 2.9, 2.12, 2.13, 2.15, 2.16, 3.12:** `source word left in the English: uruvilvāyāṃ` / `urubilvayāṃ` — proper place name (`Uruvilvā` / `Urubilvā`).
- **2.9, 2.13, 2.16 & 2.22, 3.3:** `the same line as ...` — legitimate repeated canonical refrains (`atha bodhisattvo bhagavān uruvilvāyāṃ viharaṃ pūrvavad yāvad anuyukto viharati`).
- **2.6 & 2.23:** `describing word of address not written as pakṣi / parya (English)` — false positives.
- **2.23:** `particle not rendered: ca (and)` — false positive from a compound split of `cetaḥparyāya`.

## What to check first (minor items in the delivered pages)

1. **Unit 2.19 (`15| ... mithyādṛṣṭayo ... taddhetostatpratyayaṃ`):**
   - `lint.py` wrapped `dṛṣṭi` in `"wrong view"` as `` `dṛṣṭi` (view) ``, dropping `"wrong"`, and replaced `"cause"` (rendering `tatpratyayaṃ`) with `"primary cause"` because `hetu` (`taddhetoḥ`) was also in the sentence (`"with that as primary cause and with that as primary cause"`).
2. **Unit 3.11 (`24| ... uṣitaṃ brahmacaryaṃ`):**
   - `"the `brahmacarya` (the optimal life)"` has a doubled `"the"`.
   - `jāti` at the start of a quoted sentence is lowercased (`'jāti is destroyed for me...'`).
3. **Unit 3.12 (`25|iti ...`):**
   - Keeps a literal `"25."` before `"Thus Bhagavān..."` (source had `25|iti` with no space after `|`).
4. **Unit 2.7 (`mahānubhāvau`) and Units 2.19–2.20 (`bhavantaḥ`):**
   - Kept bare as `mahānubhāvas` / `bhavats` by the honorific rule.
