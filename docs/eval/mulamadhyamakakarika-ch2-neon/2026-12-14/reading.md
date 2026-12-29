# Audit: Mūlamadhyamakakārikā Chapter 2 Redo (`agent-neon`, 2026-12-14)

- **Source:** `docs/eval/mulamadhyamakakarika-ch2-neon/2026-12-14/source.md` (52 segments; 324 source words).
- **Glossary:** `docs/eval/mulamadhyamakakarika-ch2-neon/2026-12-14/glossary.txt` (literal Sanskrit glosses: `gata: gone`, `agata: not gone`, `gamyamāna: being gone`, `gati: course`, `gamana: going`, `gantṛ: goer`, `agantṛ: non-goer`, `gantavya: what is to be gone to`, `ceṣṭā: behaviour`—keeping the path metaphor for the commentary rather than making it explicit in the translation).
- **Run stats:** 4 model calls, 549.1 s (`0` refusals, `0` unanswered words; Stage 1 = 669 English words; Stage 3 converged in 1 edit pass with 0 model edits proposed; 46/324 first-candidate parses refined by Stage 2).

## Findings & Corrections Applied for `mulamadhyamakakarika.mdx`

1. **Regex collision bug in `kavi` on `2.1` (`Segment 1.1`):**
   - Stage 1 wrote `"what is gone is not gone; what is not gone is indeed not gone"`.
   - `lint.py` matched `"not gone"` inside the predicate `"is not gone"`, corrupting the output to `"what is `gata` (gone) is `agata` (not gone); what is not `gata` (gone) is indeed not gone"`.
   - In addition, per author ruling, `na gamyate` in the first two limbs of `2.1` is rendered via `gamyamāna` (`"is not currently `gamyamāna` (being gone)"` / `"is not `gamyamāna` at all"`), and in the third limb via `√gam`'s second sense `"is not known"` (documented in `[^12]`).
2. **Variations/compounds of `gata` left in English by `kavi`:**
   - `kavi` only marks bare single-word glossary headwords and omits backticks on repeats. On integration into `mulamadhyamakakarika.mdx`, all kept technical terms (`gata`, `agata`, `gamyamāna`, `ceṣṭā`, `gati`, `gamana`, `gantṛ`, `agantṛ`, `kartṛ`, `karman`, `gantavya`) are restored to backticks on every occurrence, including inside compounds and missed forms:
     - `2.1` `gatāgatavinirmuktaṃ` → ``free from `gata` and `agata` ``
     - `2.3` `vigamanaṃ` → ``without `gamana` ``
     - `2.6` `gamanadvaye` → ``a pair of `gamanas` ``
     - `2.8`, `2.15` `agantuś` (Stage 2 fallback `na+gantu`) → `` `agantṛ` ``
     - `2.9`, `2.16` `gamanena vinā` → ``without `gamana` ``
     - `2.13` `gamanārambhād` → ``beginning of `gamana` ``
     - `2.22` `gatipūrvo` → ``prior to `gati` ``
     - `2.24` `sa` (`non-existent goer`) → ``non-existent `gantṛ` ``
3. **Literalism cleanup and page-house-style alignment:**
   - Dropped awkward `"what is "` wrappers before nominal kept terms `gata`, `agata`, `gamyamāna`.
   - Fixed `"How by name"` (`2.3` `kathaṃ nāma`) → `"How indeed"`; rendered `prasajyate` uniformly as `"follows"` and `yujyate` as `"is fitting"` (matching `mulamadhyamakakarika.mdx`); replaced generic masculine `"he"` (`2.11`, `2.22`, `2.23`) with `"one"`.
   - Fixed the 4 Stage 2 lexicon parse limits in Interlinear lines (`8.2`/`15.2` `na+gantṛ`, `14.2` locative `na+dṛśyamāna`, `22.2` sandhi particle `hi`).
