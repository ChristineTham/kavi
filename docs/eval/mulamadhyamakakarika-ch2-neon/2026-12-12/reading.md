# Audit: Mūlamadhyamakakārikā Chapter 2 (`agent-neon`, 2026-12-12)

- **Source:** `docs/eval/mulamadhyamakakarika-ch2-neon/2026-12-12/source.md` (52 segments: title + Chapter 2 title + verses 2.1–2.25; 324 source words).
- **Glossary:** `docs/eval/mulamadhyamakakarika-ch2-neon/2026-12-12/glossary.txt` (Sanskrit glossary updated with Chapter 2 path-metaphor rulings: `gata` = path completed, `agata` = path not started, `gamyamāna` = in progress along the path, `gati` = path, `gamana` = going along the path, `gantṛ` = one on the path, `agantṛ` = one not on the path, `gantavya` = goal on the path, `ceṣṭā` = behaviour).
- **Run stats:** 6 model calls, 621.2 s (`0` refusals, `0` unanswered words; Stage 1 = 902 words; Stage 3 converged in 2 edit passes + 1 judge pass: 3 edits proposed/applied/kept, 5 words changed).

## Strengths

1. **Consistent path metaphor across all 25 verses:** Replacing the earlier `"motion"` / `"transition"` vocabulary cleanly aligns the entire chapter (`2.1`–`2.25`) around the Eightfold Path metaphor (`gata` = path completed, `agata` = path not started, `gamyamāna` = in progress along the path, `gati` = path, `gamana` = going along the path, `gantṛ` = one on the path, `agantṛ` = one not on the path, `gantavya` = goal on the path, `ceṣṭā` = behaviour).
2. **Syntax and Stage 2 parses:** Stage 2 corrected 43/324 lexicon first-candidate parses (`parse policy: model`). Verse `2.2` preserves the opponent's inference (`Where there is ceṣṭā (behaviour), there is the gati (path)...`), and the refutations in `2.3`–`2.25` track agent (`kartṛ`), action (`karman`), locus, beginning, cessation, identity/difference (`ekībhāva`/`nānābhāva`), and existent/non-existent/both (`sadbhūta`/`asadbhūta`/`sadasadbhūta`) accurately.
3. **First-use glossing:** Mechanical first-use glossing triggered properly for `gata` (1.1), `agata` (1.1), `gamyamāna` (1.2), `ceṣṭā` (2.1), `gati` (2.1), `gamana` (3.1), `gantṛ` (6.2), `agantṛ` (8.1), `kartṛ` and `karman` (19.2), and `gantavya` (25.2).

## Findings & Mechanical Bugs to Fix on Site Integration

1. **Duplicate phrase stutter from partial `"goings"` replacement (`5.1`, `6.1`, `11.1`):**
   - Stage 1 wrote `"goings along the path"` (plural of `gamana` = `"going along the path"`).
   - The Stage 3 checker flagged `'gamana': glossary term rendered as 'goings' — replaced by 'going along the path'` / `'gamana'`, producing:
     - `5.1`: `"a pair of gamanas along the path"` (should be `"a pair of gamana"` or `"two gamanas"`).
     - `6.1`: `"when a pair of going along the paths along the path follows"` (corrupted duplication of `"along the path"`, and should be `"when a pair of gamana follows"` / `"twofold gamana"`).
     - `11.1`: `"Two gamanas along the path follow"` (should be `"Two gamanas follow"`).
2. **Un-termed inflected forms in Stage 3 / Stage 2:**
   - `6.1` `dvau gantārau`: Stage 1 rendered `"Two ones on the path"`, which missed the singular matcher `"one on the path"` (plus `gantṛ` was first glossed in `6.2` rather than `6.1`). When porting to the page, gloss `` `gantṛ` (one on the path) `` at `6.1` (`two gantṛs`) and leave `6.2` as `` `gantṛ` ``.
   - `8.2` and `15.2` `agantuś`: Stage 2 analyzed this ablative of `agantṛ` using stem `na+gantu` (since `agantṛ`'s ablative wasn't in the candidate list), so Stage 3 left `"one not on the path"` instead of `` `agantṛ` ``.
   - `2.2`, `12.1`, `13.2`, `14.1`, `17.1`, etc.: Mixed English (`"the path not started"`, `"in what is gamyamāna"`, `"prior to the path"`) and bare technical terms (`ceṣṭā`, `gati`, `gamyamāna`). For the site edition (`mulamadhyamakakarika.mdx` / `BRIEF.md`), subsequent kept terms should consistently use backticks (`` `gata` ``, `` `agata` ``, `` `gamyamāna` ``, `` `ceṣṭā` ``, `` `gati` ``, `` `gamana` ``, `` `gantṛ` ``, `` `agantṛ` ``) rather than switching arbitrarily between plain `"the path not started"` and unquoted `agata`.
3. **Lexicon warnings (`22.2`, `14.2`, `21.2`):**
   - `22.2 dhi`: sandhi form of particle `hi` (`kiṃcid dhi`); Stage 2 fallback assigned lemma `dhī` (vocative), causing a spurious warning. No semantic effect on translation (`"for"`).
   - `14.2 adṛśyamāna`: locative masculine singular of `na+dṛśyamāna` missing from candidate parses; correctly translated as locative absolute (`"when the beginning of gamana is indeed not seen"`).
   - `21.2 khalu`: rendered as `"indeed"` in `"how then indeed"`, though checker complained because Stage 2 didn't mark it matched cleanly against Monier-Williams gloss string.
4. **Verse `2.4` and `2.18` / `2.19` English flow:**
   - `2.4`: `"what is gamyamāna without a gati, for what is gamyamāna is travelled"` (literal, faithful).
   - `2.17`: `"gamana, setting forth, and cessation are the same as the gati"` (clean).
   - `2.1`: First-use glosses `gata` (path completed), `agata` (path not started), `gamyamāna` (in progress along the path) are present, while `"is not travelled"` translates `na gamyate` distinctly from `gamyamāna`. Note: in the site MDX file, per author discussion, ensure `"is travelled"` / `"travels"` aligns cleanly with `"gone"` / `"along the path"` or preserves `kavi`'s literal path-travel wording with footnotes/interlinear preserved.
