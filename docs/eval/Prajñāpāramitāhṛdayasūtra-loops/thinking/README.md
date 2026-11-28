# Thinking and sampling on gemma4:26b-mlx (the first measurement of plan 2.2's "the level is tuned by the loops")

Why: the baseline run (`../baseline/`) with thinking on and greedy decoding spent its whole budget thinking, with no answer, in three calls
(Stage 1 call 1, Stage 3 calls 6 and 7), about half of the thinking being repeated passages; it was stopped at 20:07. The code was changed
(thinking calls are sampled as the model's makers say, with a fixed seed; a thinking overrun is asked again without thinking and is not
halved) and these runs measure the effect, by NUMBERS ONLY (seconds, tokens, finish reasons, thinking length, overruns): their texts are not
read until the Heart's references are all frozen (`kavi-reference`).

Each folder is one kavi run, kept (`calls.jsonl`, the stage files, `run.json`). Times are in `../timing.jsonl`.
