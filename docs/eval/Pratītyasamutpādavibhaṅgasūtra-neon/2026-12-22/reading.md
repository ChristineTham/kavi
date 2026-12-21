# Reading: Pratītyasamutpādavibhaṅgasūtra (kavi-translate with Gemini Neon)

*(This reading is my own audit of the `agent-neon` run on 2026-12-22.)*

## Run summary

- **Source:** `/Users/christie/Repositories/Sanskrit/gretil/texts/religious-literature/buddhist/p/Pratītyasamutpādavibhaṅgasūtra.md` (`gretil:sa_pratItyasamutpAdavibhaGgasUtra` — Jin-il Chung's 2017 edition of Nālandā Brick Inscription B), cleaned to `pvs-clean.md` (457 words, 85 units; trailing `MS ...` paleographic notes, `*` markers, and alphanumeric section prefixes removed).
- **Model:** `agent-neon` (fresh Gemini Neon subagent per call via `.agents/skills/kavi-translate`, orchestrated by `run_pvs.py`)
- **Parse policy:** `model` (75 model departures from lexicon #1, 0 overridden; 0 compound re-asks)
- **Total calls:** 4 (`stage1`: 1, `stage2`: 1, `stage3.copy`: 1, `stage3`: 1 — converged on pass 1 with 0 edits needed)
- **Wall time:** 419.6 s (~7 min); 88,503 prompt tokens, 17,013 completion tokens, 0 failures
- **Outputs:**
  - `docs/eval/Pratītyasamutpādavibhaṅgasūtra-neon/2026-12-22/run/english.md` (123 lines)
  - `docs/eval/Pratītyasamutpādavibhaṅgasūtra-neon/2026-12-22/run/interlinear.md` (441 lines)
  - `docs/eval/Pratītyasamutpādavibhaṅgasūtra-neon/2026-12-22/run/report.md`
  - `docs/eval/Pratītyasamutpādavibhaṅgasūtra-neon/2026-12-22/timing.jsonl`
- **Delivery:** Not delivered to `meobtis-en` (awaiting author instruction).

## Stage 1 vs Stage 3

- **Stage 1** translated the entire sūtra cleanly in 1 pass (935 English words), adhering to every glossary ruling (`pratītyasamutpāda`, `pratyaya`, `saṃskāra`, `nāmarūpa`, `upādāna`, `bhava`, `duḥkha`, `saṃjñā`, `dhātu`, `hetu`, `evaṃ mayā śrutam`).
- **Stage 3** proposed 0 edits and converged immediately on pass 1 (all 85 units kept verbatim from Stage 1; problems 2 → 2).

## Warnings in `report.md` (7 total — all benign false positives)

- **2** `particle not rendered: sma (past)` — past tense already expressed by English past tense (`was staying`, `addressed`).
- **2** `particle not rendered: nāma (by name)` — `nāma` is the noun "name" (part of `nāmarūpa`), not the particle.
- **2** `describing word of address not written as ādiñ (English)` — `ādiñ` is acc. sg. of `ādi` before `ca`, not a vocative.
- **1** `source word left in the English: pratītyasamutpādavibhaṅgasūtra` — the sūtra's title.

## Minor items to check before delivery

1. **`english.md` line 87 (`tisro vedanāḥ sukhā duḥkhā aduḥkhāsukhā ca`):** Rendered as `"pleasant, painful, and neither painful nor pleasant"` (natural for feelings; can be adjusted to `"dissatisfying"` if you prefer strict `duḥkha` uniformity).
2. **`interlinear.md` line 39 (`ādiñ`) & line 44 (`manasikuruta`):** `ādiñ` was parsed as `🚹⨀⓪(ādin)` instead of `🚹⨀②(ādi)`, and `manasikuruta` as `🚻⨀①🔽(tā)🆎(manas+kuru)` instead of `🟢⨂🤘⏹(manasikaroti)`.
3. **Frontmatter `english_title`:** Add `english_title: "Teaching the Fundamental Exposition and Detailed Analysis of Contingent Coarising"` (matching `meobtis.github.io`'s intro) or `"The Discourse on the Analysis of Contingent Coarising"` if delivering to `meobtis-en`.
