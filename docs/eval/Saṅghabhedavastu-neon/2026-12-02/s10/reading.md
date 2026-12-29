# Audit reading: Saṅghabhedavastu s10 (The story of Maitrabala)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s10.md` (lines 2339–2505 of GRETIL `Saṅghabhedavastu.md`, 5,038 words, 70 blocks, 120 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py`
- **Wall time:** 9,704.7 s (~2 h 42 m), 50 model calls in one uninterrupted run (0 refusals, 0 halvings, 0 thinking overruns)
- **Token estimates (`run.json`):** ~2,584,716 prompt tokens, ~193,336 output tokens

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 | 1 | 499.4 | 70 blocks in 1 pass, 4,962 source → 9,638 English words, complete & matched |
| Stage 2 | 12 | 4,414.9 | 11 passes + 1 compound-gloss call (6 asked, 1 changed); `parse_policy: model`, 879 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 9 | 608.5 | 119 baselines extracted + 1 missing written |
| Stage 3 (`edit`) | 32 | 3,634.3 | 4 edit passes (backstop reached); 62 edits proposed/applied (8 grammar, 53 meaning, 1 written), 0 ungrounded, 26 sentences edited (29 kept, 10 reverted); problems 128 → 120 |
| Stage 3 (`judge`) | 4 | 515.3 | 4 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Smooth, faithful narrative prose across the stories of King Maitrabala, the great thief, the kinnara and kinnarī, the conversion of Yaśodharā, and the two Ābhīrī cowherd women explaining Rāhula's six-year gestation.
2. **Interlinear (`interlinear.md`):** 642 lines; grammatical symbols and word-by-word glosses align cleanly with all 120 sentence units.
3. **Stage 1 vs Stage 3:** 93/120 sentences unchanged; 26 sentences kept surgical edits (29 kept, 10 reverted); problems reduced from 128 → 120.
4. **Issues spotted during audit (for downstream review / manual polish):**
   - **No dictionary-gloss leaks** detected (`Pāṇ.`, `Siddh`, `MW`, `fr. ` all absent).
   - **Untranslated kinship noun in narrative:** In the two Ābhīrīs story, `amba` is left untranslated in narrative prose (`an amba and a daughter`, `Taking it, the amba set out`, `that amba`) where "mother" is meant (same vocative-rule over-application seen in `s03`).
   - **Recurring untranslated terms & quote-initial casing:** `kāla` (31 occurrences, e.g. `at that kāla`, `in kāla`), `saṃbhava`, `phala`, and lowercased quote-initial `"maitrī..."` / `"deva,"`.
