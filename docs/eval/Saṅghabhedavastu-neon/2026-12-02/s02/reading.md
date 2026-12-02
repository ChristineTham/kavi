# Audit reading: Saṅghabhedavastu s02 (Successors to Virūḍhaka)

- **Source:** `docs/eval/Saṅghabhedavastu-neon/2026-12-02/sections/s02.md` (lines 190–446 of GRETIL `Saṅghabhedavastu.md`, 5,215 words, 160 sentence units)
- **Model:** Gemini Neon (`agent-neon`) via `kavi_agent.py` (resumed from saved `stage1.txt` via `--stage1-from` after quota reset)
- **Wall time:** 261.7 s (Stage 1) + 6,989.1 s (Stages 2–3, ~1 h 56 m); 48 model calls total (1 Stage 1 + 47 Stages 2–3; 0 refusals, 0 halvings, 0 reasks, 0 thinking overruns)
- **Token estimates (`run.json`, Stages 2–3):** ~2,808,044 prompt tokens, ~192,017 output tokens

## Stage summary

| Stage | Calls | Seconds | Key metrics |
|---|---:|---:|---|
| Stage 1 (prior run, `--stage1-from`) | 1 | 261.7 | Saved cleanly in `run-prev-20261202-132838/stage1.txt` |
| Stage 2 | 12 | 3,190.9 | 11 passes + 1 compound-gloss call (10 asked, 5 changed); `parse_policy: model`, 959 departures from lexicon first candidate; 0 unanswered |
| Stage 3 (`copy`) | 7 | 511.3 | 160/160 baselines extracted, 0 missing |
| Stage 3 (`edit`) | 28 | 2,889.9 | 4 edit passes, converged; 72 edits proposed/applied (26 grammar, 46 meaning), 0 ungrounded, 39 sentences edited (41 kept, 14 reverted); problems 263 → 217 |
| Stage 3 (`judge`) | 4 | 364.3 | 4 judge calls |

## Audit findings

1. **Overall flow (`english.md`):** Fluent, faithful prose covering Virūḍhaka's successors, Siṃhahanu, Māyā and Mahāmāyā, the descent from Tuṣita, the birth and naming of the bodhisattva, Asita and Nālada, the archery and strength contests, Śuddhodana's efforts, and Yaśodharā's selection.
2. **Stage 1 vs Stage 3:** 121/160 sentences unchanged; 39 sentences kept surgical edits (14 reverted); problems reduced from 263 → 217; converged on pass 4.
3. **Issues spotted during audit (for downstream review / manual polish):**
   - **Dictionary gloss leak / dropped vocative (final paragraph):** `"putrī (ī), a daughter, it is not that we have none..."` leaked a dictionary gender marker `(ī)` + gloss, and the following reply begins `", if so, all the more must you go."` (vocative dropped before the comma).
   - **Source editorial markup:** Angle-bracketed readings from GRETIL (`<sūrī>`, `<pratiṣṭhāpitāḥ>`) were carried through verbatim.
   - **Untranslated common nouns & speech-initial capitalisation:** Similar to `s01`, `kāla` and `citta` occasionally remain untranslated (`At a later \`kāla\` (time)`, `at that kāla`), and vocatives at the start of quotes (`"deva,"`, `"bhavantaḥ,"`, `"tāta,"`) appear lowercased.
