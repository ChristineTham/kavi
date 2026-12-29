# Audit reading: Saṅghabhedavastu s16 (Jīvaka prescribes gośīrṣacandana)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s16.md` (lines 3771–4039 of GRETIL `Saṅghabhedavastu.md`, 5,125 words, 90 blocks, 170 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py`
- **Wall time:** 9,839.5 s (~2 h 44 m), 51 model calls in one uninterrupted run (0 refusals, 0 halvings, 0 thinking overruns)
- **Token estimates (`run.json`):** ~2,633,197 prompt tokens, ~189,845 output tokens

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 | 1 | 475.2 | 90 blocks in 1 pass, 4,864 source → 9,217 English words, complete & matched |
| Stage 2 | 11 | 4,216.6 | 10 passes + 1 compound-gloss call (6 asked, 1 changed); `parse_policy: model`, 836 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 9 | 666.2 | 168 baselines extracted + 2 missing written |
| Stage 3 (`edit`) | 32 | 3,965.5 | 4 edit passes (backstop reached); 51 edits proposed/applied (23 grammar, 26 meaning, 2 written), 0 ungrounded, 21 sentences edited (23 kept, 22 reverted); problems 209 → 201 |
| Stage 3 (`judge`) | 4 | 486.0 | 4 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Smooth, faithful narrative and verse translation covering Jīvaka's `gośīrṣacandana` prescription, Daśabalakāśyapa stopping the hemorrhage, the story of Dharmakāma, Devadatta's disappointment and associated past-life tales (jackal and crow, Dharma and Adharma, Sūryanemi the poet, two jewellers, elder son, girl and astrologer), and the taming and rebirth of the fierce elephant Dhanapālaka.
2. **Interlinear (`interlinear.md`):** 920 lines; grammatical symbols and word-by-word glosses align cleanly with all 170 sentence units.
3. **Stage 1 vs Stage 3:** 147/170 sentences unchanged; 21 sentences kept surgical edits (23 kept, 22 reverted); problems reduced from 209 → 201.
4. **Issues spotted during audit (for downstream review / manual polish):**
   - **No dictionary-gloss leaks** detected (`Pāṇ.`, `Siddh`, `MW`, `fr. ` all absent).
   - **Glossary sense mismatch (`6.2`):** `"make an end of dissatisfaction"` became `"make an \`anta\` (extreme) of duḥkha"`.
   - **Epithet over-substitution (final paragraph):** `"Śakra Bhagavān of devas"` (same "lord" → `Bhagavān` rewrite seen in `s08`; the reply immediately after renders it cleanly as `"Śakra Indra of the devas"`).
   - **Minor casing & recurring terms:** One sentence-initial lowercased `karmans performed and accumulated...`; `kāla` (24, e.g. `three kāla (times) a day`, `from kāla to kāla`) and `citta` (17).
