# D6 iteration 4 (2026-11-22): one change on iteration 3

Code: `../stage3.py.D6.i4`; tests `../test_stages.py.at-D6.i4`; 229 pass (`tests/suite.txt`).

- **The describing-compound Check gets a problem line** (`describes_as_noun`, `problems_of`): where the sentence writes the compound's English, as the analysis gives it, right after 'is', 'are', 'was' or 'were' (and an article), other than in 'there is …':
  "`<word>` describes a person or a thing, and the sentence writes it as 'is' with the bare noun: write 'he has …', 'whose … is …' or 'having … as …'." It is the Check line's own words ("never 'is' followed by the bare noun") made a test, as the
  reviewer's change 1 did for the nominative and the genitive. Target: iteration 3's 8.2 ("He … is the final extinguishment").
- On the frozen inputs no sentence of Stage 1 has this problem (five problems at the start, as in iteration 3), so the first edit pass is given the same prompt as iteration 3's.

Tried with no model: `replay-of-i3/` (iteration 3's replies through this code, the judge preferring every edited sentence): 3.2, 6.1, 6.3, 6.4, 7.1 and 8.1 kept; 8.2's edit put back by the new problem (0 against 1); 9.2 put back for the pasted meaning.
