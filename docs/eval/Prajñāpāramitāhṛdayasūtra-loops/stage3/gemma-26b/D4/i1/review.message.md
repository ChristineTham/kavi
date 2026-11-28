[The final message of the Stage 3 review of design D4, iteration 1 (a new reviewer for D4: fable, effort default, one reviewer per design), saved as delivered. It is model output, not the author's word; it arrived as a hand-back of the subagent. The full report is `review.md` in this folder.]

Full report written to /Users/christie/Repositories/Pali/kavi/docs/eval/Prajñāpāramitāhṛdayasūtra-loops/stage3/gemma-26b/D4/i1/review.md (nothing else edited, no model or kavi command run).

VERDICT (a), the accepted lines against Stage 1: PASS
- Condition 1 (more passing units): MET, 16 against 10.
- Condition 2 (no worse on comprehensibility overall): MET. No unit worse, none better; comprehensibility faults 1 against 1 (8.2 in both, the same sentence). Three blemishes below a fault, recorded and not counted: 8.1 ends in a semicolon, 6.3 "there are no form, …", 7.1 an "and" too many.
- Condition 3 (no unit worse on accuracy): MET, none.
- Counts: units 21. Stage 1 passing 10 (0.1, 2.1, 3.1, 4.1, 4.2, 4.3, 5.1, 6.2, 9.2, 10.1). Stage 3 passing 16 (those ten and 1.1, 1.2, 3.2, 6.3, 6.4, 7.1). Accuracy better / same / worse 8 / 13 / 0 (better: 1.1, 1.2, 3.2, 6.1, 6.3, 6.4, 7.1, 8.1). Comprehensibility 0 / 21 / 0.
- Still failing: 6.1, 8.1, 8.2, 8.3, 9.1.
- The pass is narrow in one respect the author should see: 8.1 and 8.2 are a seam (the draft's 8.1 ending in a semicolon, then Stage 1's 8.2 with a capital, the mind's covering said twice). Unit by unit neither is worse than Stage 1, so the conditions hold; the seam is a fault of the design.

VERDICT (b), the final lines after the conventions: PASS, the same counts (16 against 10; 8 / 13 / 0; 0 / 21 / 0). The conventions sink no passing unit and break no line. What is uneven, for the author's ruling (I do not rule):
- A term after first use is bare in one place and English in the next: 4.1 "`rūpa` (form) is `śūnyatā` (emptiness), emptiness indeed is rūpa"; in 9.1 every "incantation" after `mantra` (incantation) stays English.
- Compound members stay English beside the bare free-standing term: 6.1 "characterised by emptiness" beside 6.2 "in śūnyatā"; 6.4 "eye `dhātu` (component) … mind component".
- The stem is written for a plural: "five `skandha` (collections)".
- `vidyā` is marked in 9.1, not at its first occurrence in 7.1.
- 8.1 ends in a semicolon on the page.

Against D3: better. D3 had 12 passing, accuracy 8 / 12 / 1, comprehensibility 1 / 15 / 5, and was rejected. What sank D3 is gone: 4.3 is right, no name is in backticks, 6.1 keeps "characterised by emptiness". Lost against D3: 8.3 passing, and D3's better 8.2.

Objective scores (beside, not in place): chrF 63.6 Stage 1, 65.9 the draft, 67.3 accepted, 57.4 final; word F1 71.9, 72.7, 74.2, 66.3.

COUNTS BY ORIGIN (five failing units)
- INHERITED 2: 8.2 (Stage 1's sentence kept), 9.1 ("incomparable", "true and not from falsehood").
- STAGE 2: 1: 6.1 "unobstructed" for `aniruddhā`, the flagged one-word gloss, which `copied_glosses` (two words or more) does not see; Stage 1's "unhindered" had the same sense.
- STAGE 3: 2:
  - 8.1: the genitive is still the subject. The Check line was read ("it's not the subject. The subject is the implied 'he'") and not obeyed; it only forbids and names no English to write.
  - 8.3: the draft mended "three realms" and the dropped `anuttarāṃ`, the judge chose the draft, and the code kept Stage 1's wrong sentence because `copied_glosses` counted "established in the three spheres of time" as a problem (1 against 0).
- Also STAGE 3, not sinking a unit: 8.1's semicolon and the seam. The model reasoned round "Each numbered sentence is a complete sentence of its own" ("I'll treat 8.1 and 8.2 as part of one sentence"), and the baseline step decides each sentence alone.

CHANGES
D4's four changes in this run:
1. Names bare, rule 3 a closed list: HELPED (3.1, 4.1, 6.1, 6.2 bare). Side effect: rule 3's last sentence ("The English listed is a guide: use the word's meaning in the sentence") made the draft write 9.2 as English alone ("So I should translate the words"); the baseline step put the ruled form back.
2. Baseline and copied-gloss problem: HELPED once (9.2), HURT once (8.3), neutral twice (9.1; 8.2, one failing sentence for another plus the seam). Not tested on 4.3, which the draft kept right by itself. The judge's ten choices: right on 3.2, 6.1, 6.3, 6.4, 7.1, 8.1, 8.3, 9.1; arguable on 8.2; wrong on 9.2 (it called the ruled form "distracting"). The code overruled it three times: rightly on 9.2, wrongly on 8.3, without gain on 8.2.
3. Negation check: did what it was meant to; no false problem on 8.2, and no refine pass ran.
4. New Check lines: HELPED twice (3.2, a new passing unit; 8.1's possessive compound), did nothing once (the genitive, read and left), misled never. 6.1's line was satisfied by Stage 1's wording, which the model kept. The line built on the wrong cut (`cittāvaraṇana`) left no trace; what misled the draft's 8.2 was Stage 2's gloss "from the reality of".

Proposed, most valuable first:
1. A copied gloss is shown to the judge and not counted against the draft. In the A/B decision count only the problems other than `copied_glosses`. Reword the note: "B writes the analysis's meaning '…' for `…` where A has other words. If A's words mean the same as the original word, A's words are better; if A's words say something the original word does not, or leave it out, B's are." Targets 8.3. Evidence: the judge's reasoning on 8.3 was right and a count of 1 against 0 overruled it. Risk: the judge alone then guards against a wrong gloss; in this run it would have let the draft's 8.2 ("the reality of") through, which is no worse than Stage 1's but no gain.
2. An incomplete numbered sentence is a problem, and a joined pair is decided together.
   (a) A non-verse line that ends in a semicolon, comma or colon, or begins with a small letter, gets the problem "this numbered sentence is not a complete sentence of its own: give it its own subject ('He …'), begin it with a capital and end it with a full stop", for the refine and the judge.
   (b) Where the draft joins two numbered sentences, the baseline step keeps or replaces both together.
   (c) In the conventions a final semicolon or comma becomes a full stop.
   (d) In the prompt, after "Each numbered sentence is a complete sentence of its own", add: "also where the Sanskrit sentence runs on over two numbers: repeat the subject and end each line with a full stop."
   Targets 8.1's semicolon, the seam, the draft's subjectless 8.2. Risk: small; (b) can keep a worse half for the sake of the pair.
3. Rule 3: replace "The English listed is a guide: use the word's meaning in the sentence." with "Write each of them in exactly this form every time it occurs, the word in backticks and then its English in parentheses: never the English alone, never the word alone. Where the listed English does not fit the word, write better English inside the parentheses." Targets the draft's 9.2, now saved only by the baseline step. Risk: low.
4. The genitive Check line names what to write: "Check: `…` is in the genitive: write it as 'of …' or '…'s' with the noun it belongs to. The subject of `…` is the nominative `…`" (the code names the verb and the nominative from line 2; with no nominative, "The subject is 'he' or 'one'"). Targets 8.1. Evidence: every Check line that names the English was obeyed, and the one that only forbids was not. Risk: the noun a genitive belongs to is left to the model.
Not proposed, out of Stage 3's reach: 6.1 "unobstructed" (Stage 2 or the lexicon) and 9.1 (inherited, Stage 2 agrees).

VARIANTS (two only; no refine pass ran)
- The draft alone: 17 passing (the sixteen and 8.3), accuracy 9 / 12 / 0, comprehensibility 0 / 21 / 0: PASS by the rule. It has one CONV fault (9.2 not in the ruled form) and writes 8.1 with 8.2 as one sentence over two numbers. Its 8.2 ("not afraid of the reality of the non-existence of mind-obscuration, having surpassed distortion and attained final extinguishment") fails both questions, SAME as Stage 1 on each, failing on different points.
- The draft and the baseline step (accepted): 16 passing, 8 / 13 / 0, 0 / 21 / 0: PASS.
- The baseline step is not what keeps the design from being worse than Stage 1 in this run: the draft alone has no unit worse and one more passing. What made the draft safe was D4's prompt (the closed list, the Check lines, Stage 1's sentence kept at 4.3 and its wording at 6.1).
- The step's worth here: the ruled form of 9.2, against the loss of 8.3 and the seam. Its worth as a guard against a unit like D3's 4.3 is not shown, because none arose; D3's draft wrote "thus shaped" from nearly the same prompt.
- Keep the step, with changes 1 and 2b. With them it would have given the draft's 8.1, 8.2, 8.3 and Stage 1's 9.1, 9.2: 17 passing, the ruled mantra, no seam.
- The judge chose B for nine sentences and A for one (9.1). The code kept B for six (3.2, 6.1, 6.3, 6.4, 7.1, 8.1) and A for four (8.2, 8.3, 9.2 against the judge; 9.1 with it). No correct unit was damaged: every unit Stage 1 passes is passed in the accepted lines.

MODEL NOTES
- Stage 1 is the base and a right sentence is now left alone: eight of the eighteen baseline sentences are Stage 1's own in the draft, 4.3 among them.
- It changes a sentence where a Check line names the English to write, and not where the line only forbids (8.1's genitive).
- Where it rewrites, it takes Stage 2's glosses as the wording ("three spheres of time", "unrivalled", "unobstructed", "the reality of") and does not tell a right gloss from a wrong one; in 8.2 it wrote the wrong cut's "reality of" beside Stage 1's "non-existence".
- Most of the thinking goes on 6.1 (`amalā na vimalā`), settled by the disagreement rule in the analysis's favour, rightly.
- It reads a rule and reasons round it when another pulls the other way: the complete-sentence rule (8.1, 8.2), and rule 3 against "natural idiomatic English" (9.2).
- The judge reads check notes as instructions and is sound on grammar and lists, with no sense of the conventions (9.2); it invents "Analysis Check" lines that were not given (8.3). Right on eight of ten.
- Times: the draft 566 s (48,000 characters of thinking for 21 lines), the baselines 16 s (18 of 18 verbatim), the judge 196 s.

STOP? No. The verdict is PASS, but STAGE 3 faults remain that a general change could fix: 8.3 (change 1), the seam and semicolon of 8.1 and 8.2 (change 2), 8.1's genitive (change 4), and the draft's 9.2, which only the baseline step saves (change 3). Whether to run iteration 2 with these changes or take D4 as it stands to the next phase is the author's decision.
