# Reading: Satyasūtra (kavi-translate with Gemini Neon)

*(This reading is my own audit of the `agent-neon` run on 2026-11-28, not an independent reviewer pass.)*

## Run summary

- **Source:** `/Users/christie/Repositories/Sanskrit/gretil/texts/religious-literature/buddhist/s/Satyasūtra.md` (90 source words, 7 units)
- **Model:** `agent-neon` (fresh Gemini 4 Neon subagent per call via `.agents/skills/kavi-translate`)
- **Parse policy:** `model` (new `auto` rule for `agent-*` models: 19 model departures from lexicon #1, **0 overridden**)
- **Total calls:** 6 (`stage1`: 1, `stage2`: 1, `stage3.copy`: 1, `stage3`: 2, `stage3.judge`: 1)
- **Wall time:** 527.5 s total
- **Kept run folder:** `docs/eval/Satyasūtra-neon/2026-11-28/run/`
- **Exchange folder:** `docs/eval/Satyasūtra-neon/2026-11-28/exchange/`
- **Timing log:** `docs/eval/Satyasūtra-neon/2026-11-28/timing.jsonl`

| Call | Stage | Subagent time (s) |
| :--- | :--- | ---: |
| 1 | `stage1` | 86 |
| 2 | `stage2` | 111 |
| 3 | `stage3.copy` | 24 |
| 4 | `stage3` (pass 1) | 91 |
| 5 | `stage3.judge` | 32 |
| 6 | `stage3` (pass 2) | 69 |

## Stage 1 vs Stage 3

- **Stage 1 (`stage1.txt`) is complete and accurate** — it translated all 9 numbered sections cleanly, including sections 3–5 and the four realisations.
- **Stage 3 (`english.md` / `interlinear.md`) DROPPED sections 3, 4, and 5** (from `3 katameṣāṃ caturṇām /` through `5 tasmāt tarhi ... yogaḥ karaṇīyaḥ /` and the MS note) — **making Stage 3 much worse than Stage 1** due to a pipeline segmentation/copy bug (below). Do **not** deliver this output as-is.

## Pipeline bugs surfaced by `Satyasūtra.md` (Turfan manuscript format)

1. **CRITICAL — `/` and `//` daṇḍas not split in `segment.py`, causing `stage3.copy` + `cover()` to drop sections 3–5:**
   - GRETIL Waldschmidt/Turfan texts use `/` and `//` as daṇḍas instead of `|` and `||`. Because `split_sentences()` did not split on `/`, lines 28–33 (`1 ... / 2 ... / 3 ... / 4 ... / 5 ... / MS ...?`) were merged into a single Unit `2.1`.
   - `stage3.copy` then matched `3.1` (`6 katameṣāṃ caturṇām /`) to the *earlier* `"Of which four?"` inside `2.1`, so `cover()` truncated `2.1` at `"four realisations."` and moved sections 3–5 into `3.1`.
   - Stage 3 then surgically trimmed sections 3–5 out of `3.1` (kept by judge) and attempted twice to restore them into `2.1` (reverted both times), deleting 78 words of the translation.
2. **CRITICAL — Mid-word editorial italics (`*...*`) shatter Sanskrit words in `tokenise()` (`interlinear.py`):**
   - Turfan editions mark restored akṣaras in italics inside words: `ā*rya*satyānāṃ`, `duḥkha*n*i*r*odhagāminī`, `tīvra*ccha*ndo`, `*sa*tyasūtraṃ`, `i*ti*`.
   - `tokenise()` splits on `*`, shattering them into `ā | rya | satyānāṃ`, `duḥkha | n | i | r | odhagāminī`, `tīvra | ccha | ndo`, `sa | tyasūtraṃ`, `i | ti` — producing broken `?` parses and a false vocative warning (`describing word of address not written as duḥkha (English)`).
3. **`format_mantra()` mangled Unit 3.4 (`9 rakṣaṃ bhavatu // + + + syasya svāhā //`):**
   - Produced `of this svāhā (May there be protection.... Hail).` instead of `May there be protection. ... of this, svāhā (hail).`
4. **Apparatus note & lacuna fragments tokenised as Sanskrit:**
   - Line 33 (`MS "..." for "..."?`) and lacuna fragments (`+ + .o + .ai .r. +`) were analysed as Sanskrit words (`?(MS)`, `?(for)`, `⏏️(o)`, `⏏️(ai)`, `🚹⨀①(r)`).

## What worked well (verifying our earlier fixes)

- **`--parse-policy auto` → `model` for `agent-neon`:** Worked as intended — all 19 model parse choices stood with 0 lexicon overrides.
- **No heading bleed:** `Satyasūtra` stayed cleanly in Unit 1.1 and did not bleed into Unit 2.1.
- **No glossary double-replacement or article mismatch.**

## Warnings in `report.md` (5 total)

1. **0.1 & 1.1:** `source word left in the English: satyasūtra` (title kept in Sanskrit).
2. **2.1:** `particle not rendered: ca (and) ×5` — caused by sections 3–5 (containing all 5 `ca`s) being dropped from Unit 2.1.
3. **2.1:** `describing word of address not written as duḥkha (English)` — false positive from `duḥkha*n*i*r*odhagāminī` shattering into bare `duḥkha`.
4. **3.4:** `source word left in the English: svāhā`.
