> **Superseded (2026-11-15):** the author answered this report with "Yes, build D4"; D4 was built and **passed** its reviewer's rule in iteration 1 (16 passing sentences against Stage 1's 10; none worse). See `D4/i1/review.md` and `loop.md`. This report is kept as written at the stop.

# Stage 3 on the Heart Sūtra: stopped at the third rejected design (2026-11-15)

The plan's rule (section 6, and the skill `kavi-stage3-loop`): "Three rejected designs in a row: stop and report to the author with the three reports." This is that report. Nothing further has been started; nothing is committed.

## Where the plan stands
- Phases A to E (the code) built. G (the Heart's reference), H1 (the Stage 2 loop, 12 iterations) and H2 (the Stage 1 loop, 4 iterations) done and frozen on `gemma4:26b-mlx`.
- H3 (the Stage 3 loop): three designs, each judged by its own reviewer (fable) under your rule that Stage 3 must be objectively better than Stage 1. All three were rejected. Phase I (documents) is written up to this point; Phase J (the final run on
  `qwen3.8:27b-mlx` and the delivery to `meobtis-en`) waits for a Stage 3 that passes the rule or for your ruling.

## The three verdicts (the reviewers' own numbers; reports in `stage3/gemma-26b/`)
| design | passing units (Stage 1 / Stage 3) | accuracy better / same / worse | comprehensibility better / same / worse | what sank it |
| :--- | :--- | :--- | :--- | :--- |
| D1 (the Stage 3 as built in phase D; `rejected/D1/`, `D1/i1/review.md`) | 10 / 10 | 6 / 13 / 2 | 0 / 17 / 4 | built from Stage 2's glosses in source order; a judge that saw neither Stage 1 nor the neighbours |
| D2 (free translation as the base; `D2/i1/review.md`) | 10 / 10 | 5 / 15 / 1 | 1 / 17 / 3 | the model noted the grammar in its thinking and kept Stage 1's sentence; prose rules unapplied; `pārasaṃgate` lost "completely" |
| D3 (in-place hints, code-made Check lines, titles not analysed, a refine driven by the checks; `D3/i1/review.md`) | 10 / 12 (final lines 15) | 8 / 12 / 1 | 1 / 15 / 5 (final lines 1 / 18 / 2) | 4.3 and the model's backticks on a name and `ārya`; 6.1 |

## What D3 achieved, and what failed
- It is the first design with more passing sentences than Stage 1, and eight sentences are more accurate. The three title lines are Stage 1's wording; the sixth object of 6.3 is there; both "and so forth up to" formulas are there; 9.2 keeps "completely".
  Every Check line the code wrote was obeyed at once, which no prose rule achieved in D1 or D2.
- It fails the rule's second and third conditions on **4.3** (the one sentence worse on accuracy): Stage 2's frozen gloss of `tadrūpam`, "thus shaped", a word the frozen README flags as unreliable, was written into Stage 1's correct sentence ("that is form");
  on the model's backticked **`ārya` (noble)** and **`Śāriputra` (Śāriputra)** in 3.1, 4.1, 6.1 and 6.2 (caused by my new wording of rule 3, which D2 did not have; the mended conventions clean them, to "noble" for `ārya`, where Stage 1 had it bare); and on
  **6.1** ("all things are of emptiness characteristic": a compound's gloss copied as wording).
- The refine pass (514 s of the run's 1,360 s) kept nothing: the one sentence the checks flagged (8.2) was a false problem, and its proposal said the opposite of the text; the judge rightly kept the draft.

## The decision that is yours
D3 is "rejected completely" by the rule, and the rule says the next design is written from the specification, not patched. A fourth design would be, in substance, D3 with the reviewer's four changes, which the rule does not allow without your word:
1. rule 3 a closed list and rule 1 naming the vocative of a name; the conventions put a backticked name back as the bare word (targets 3.1, 4.1, 6.1, 6.2);
2. a check for a copied gloss, and a judge against the free translation's own sentence for every sentence the draft changed (targets 4.3 and 6.1: Stage 3 is then never worse than Stage 1 on a sentence by construction, if the judge is right);
3. the negation check to count a negative written in the word (the false problem on 8.2);
4. three more Check lines from line 2 (a nominative compound that describes a person; a genitive; a nominative noun before an accusative pronoun), for the model only.
**Recommendation: authorise one more design on those lines (about 25 minutes of model time and 6 minutes of review), with the rule applying afresh to it.** The alternatives: (a) reopen Stage 2 for the gloss of `tadrūpam` (a lexicon change; Stage 2 is otherwise frozen) so that
4.3 is not Stage 3's to mend; (b) rule that a sentence whose only fault is a word the frozen README flags counts as Stage 2's (this changes the rubric; 6.1 and the backticks would still count); (c) stop the loop here and say what the delivery should be.

## Still waiting for your rulings (collected from all the reviewers)
How plurals and compound members are written after first use (`term` (gloss) first, then the bare term is applied to some terms and not others); whether Stage 3 may overrule a line-3 meaning where it contradicts the original word; `🔽(ta)` on a compound ending in a participle (the
Heart's tab says no, the Diamond's yes); `niṣṭha` or `niṣṭhā`; how -tva is written in a negated abstract; `ārya` and `avalokiteśvara` as 🚹⨀①; a glossary ruling for `niruddha`/`aniruddha` ("ceased" / "unceased"). And the three changes to the plan's design that I made in the Stage 2 loop and reported
(the parse policy, Stage 2 thinking off, the compound call) and, in the Stage 3 loop, that `Settings.stage3_passes` is now 3 and that the loop's problems come from code checks (D3).
