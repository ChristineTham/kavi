# D6 iteration 3: seven sentences mended; one of them not to be trusted, so one more check before a review (2026-11-22 08:04)

The run (`run/`, 07:32 to 08:04, 1,870 s on a host that another application was loading heavily: copy 10 s, edit pass 626 s, judge 354 s, second edit pass 723 s, judge 152 s). 11 edits proposed, 9 applied, none without a ground in Stage 2; the judge
answered `sound=yes, faithful=B` for all seven sentences it was shown, and all seven were kept; 9.2's "far shore" was put back for a pasted meaning and not tried again by the model. Problems the checks found: 5 at the start, 0 at the end.
14 sentences are Stage 1's own; 37 of 308 words replaced; `left_out` was empty in both passes. Scores: `scores.md`.

Kept: **3.2** "There are the five collections, and he saw them as empty of intrinsic nature."; **6.1** "… unproduced, unhindered, spotless, not pure, not deficient, and not complete."; **6.3** "There are no eyes, ears, noses, tongues, bodies, or minds;
there are no forms, sounds, smells, tastes, touches, or things." (in the second pass); **6.4**; **7.1** (the formula at its place, every item once); **8.1** "He, who has a covering of the mind, dwells, relying on the bodhisattva's perfection of
wisdom." (the genitive with its noun, as the new Check line gives it); and **8.2** "He, who has surpassed distortion, is the final extinguishment, from the non-existence of mind-obscuration."

**Why it was not sent to the reviewer.** 8.2 gains a person and puts the cause right, and it writes "is the final extinguishment" for `niṣṭhanirvāṇaḥ`: the form its own Check line forbids ("never 'is' followed by the bare noun"), a new error where
Stage 1 has "there is final extinguishment"; "not afraid" is missing in both. A reviewer could count that sentence worse than Stage 1's on accuracy, which rejects the whole run. The judge cannot stop it (it has found the edited sentence the more
faithful in all 28 pairs of three runs and two measurements). The describing-compound Check has no problem line, and the reviewer's own finding is that a Check line alone is passed over. So iteration 4 gives it one.

What iteration 3's changes did, as this run shows: the reworked judge kept the sound mends (iteration 2's kept none); the genitive line with its noun and its English gave a readable 8.1; the Unicode form, the name with its case word and the possessive
no longer make false problems (6.1 and 8.1 kept); 7.1 came clean at once, so `added_renderings` was not tested by the run (in the replay of iteration 2's replies it puts the doubled item back); no runaway.
