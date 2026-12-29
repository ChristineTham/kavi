# Audit reading: Saṅghabhedavastu s07 (Obstruction by the Tīrthyas)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s07.md` (lines 1567–1929 of GRETIL `Saṅghabhedavastu.md`, 5,049 words, 116 blocks, 229 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py`
- **Wall time:** 5,150.9 s (~1 h 26 m), 43 model calls in one uninterrupted run (0 refusals, 0 halvings, 0 thinking overruns)
- **Token estimates (`run.json`):** ~2,353,231 prompt tokens, ~197,808 output tokens

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 | 1 | 183.3 | 116 blocks in 1 pass, 4,835 source → 9,421 English words, complete & matched |
| Stage 2 | 12 | 2,575.1 | 11 passes + 1 compound-gloss call (11 asked, 5 changed); `parse_policy: model`, 896 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 9 | 465.4 | 229/229 baselines extracted, 0 missing |
| Stage 3 (`edit`) | 21 | 1,678.6 | 3 edit passes, converged; 61 edits proposed/applied (13 grammar, 48 meaning), 0 ungrounded, 39 sentences edited (39 kept, 12 reverted); problems 223 → 174 |
| Stage 3 (`judge`) | 3 | 217.7 | 3 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Smooth, faithful narrative and verse translation covering the Tīrthyas' obstruction and Śāriputra's miraculous contest with Raktākṣa, the Jetavana arrival, King Prasenajit and the Four Small Ones, the return to Kapilavastu, magical exploits, Śuddhodana's questions and conversion to stream-entry, and the consecration of Śākya prince Bhadrika.
2. **Interlinear (`interlinear.md`):** 1,250 lines; grammatical symbols and word-by-word glosses align cleanly with all 229 sentence units.
3. **Stage 1 vs Stage 3:** 190/229 sentences unchanged; 39 sentences kept surgical edits (12 reverted); problems reduced from 223 → 174; converged cleanly on pass 3 with 0 oscillation.
4. **Issues spotted during audit (for downstream review / manual polish):**
   - **Dictionary gloss leak (1 occurrence):** In the Vaiśravaṇa gatekeeper exchange near the end, `bhadramukha` leaked a raw Monier-Williams entry: `"Who are you, bhadra—mukha one whose face (or whose look) confers prosperity, Kālid?"`.
   - **Dropped noun in `7.1`:** `"By him a seven-headed nāga was conjured up"` lost `nāga` (`"By him a seven-headed was conjured up"`).
   - **Minor untranslated compound / recurring terms:** `śramaṇabrāhmaṇa` left unsplit in Śuddhodana's utterance; `kāla` (3), `citta` (14), `satyas` left untranslated in places, and lowercased `"prince,"` at quote start.
