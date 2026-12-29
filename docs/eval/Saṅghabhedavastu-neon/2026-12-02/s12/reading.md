# Audit reading: Saṅghabhedavastu s12 (Famine in Rājagṛha)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s12.md` (lines 2691–2873 of GRETIL `Saṅghabhedavastu.md`, 5,480 words, 73 blocks, 155 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py`
- **Wall time:** 11,390.7 s (~3 h 10 m), 55 model calls in one uninterrupted run (0 refusals, 0 halvings, 0 thinking overruns)
- **Token estimates (`run.json`):** ~3,025,427 prompt tokens, ~215,509 output tokens

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 | 1 | 377.7 | 73 blocks in 1 pass, 5,246 source → 9,892 English words, complete & matched |
| Stage 2 | 12 | 4,535.9 | 11 passes + 1 compound-gloss call (8 asked, 1 changed); `parse_policy: model`, 986 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 10 | 806.1 | 154 baselines extracted + 1 missing written |
| Stage 3 (`edit`) | 32 | 4,890.6 | 4 edit passes (backstop reached); 100 edits proposed/applied (27 grammar, 72 meaning, 1 written), 0 ungrounded, 36 sentences edited (37 kept, 38 reverted); problems 249 → 227 |
| Stage 3 (`judge`) | 4 | 750.2 | 4 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Smooth, faithful narrative and Vinaya legal prose across the famine in Rājagṛha, Devadatta's request for psychic powers and departure in indignation, the discourse on the five teachers, Devadatta's schism plot and formal `jñapticaturtha` admonitions of Devadatta and his four companions, Devadatta losing his psychic powers, the Buddha's illness, and Jīvaka's past-life riddle story.
2. **Interlinear (`interlinear.md`):** 829 lines; grammatical symbols and word-by-word glosses align cleanly with all 155 sentence units.
3. **Stage 1 vs Stage 3:** 118/155 sentences unchanged; 36 sentences kept surgical edits (37 kept, 38 reverted); problems reduced from 249 → 227.
4. **Issues spotted during audit (for downstream review / manual polish):**
   - **No dictionary-gloss leaks** detected (`Pāṇ.`, `Siddh`, `MW`, `fr. ` all absent).
   - **Compound prefix substitution (`4.1`):** `"self-sown"` was rewritten to `"ātman-sown"` by the first-use/glossary pass matching `"self"`.
   - **Untranslated narrative nouns:** `His amba asked him` (`amba` for narrative "mother", same pattern as `s03`/`s10`) and `weariness of the mārga` (`mārga` for literal road); `kāla` (5) and `citta` (13) occasionally left untranslated.
