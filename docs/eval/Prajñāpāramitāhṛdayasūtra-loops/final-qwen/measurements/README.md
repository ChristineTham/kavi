# Plan J1: `qwen3.8:27b-mlx`, the default model, measured at its full window (2026-11-22 17:05 to 17:13, 455 s)

Made with `measure_j1.py` (in this folder; the calls are sent as kavi sends them). Every raw answer of the server is beside it: `show.json`, `ps-before.json`, `cold-load.json`, `ps-loaded.json`, one
`think-<level>-<plain|schema>.json` for each call, `summary.json`, `stdout.txt`. The earlier part of J1 (Stage 2 alone on the Heart, thinking off, 2026-11-15) is in `../../qwen-j1/`.

## What the server says about the model (`show.json`)

- Context length offered: **262,144** tokens (`qwen3_5.context_length`), the same as `gemma4:26b-mlx`.
- 27.8 thousand million parameters, `nvfp4`, family `qwen3_5`; capabilities: completion, vision, tools, **thinking**.
- Thinking levels: **off, `low`, `medium`, `xhigh`; the default is `medium`** (`show.json`, key `thinking`). kavi sends `true` when a stage's thinking is "on", and the server then uses that default.
- The build's own default sampling: temperature 1, top_p 0.95, top_k 20, repeat penalty 1. kavi sends its own for a thinking call (temperature 0.6, top_p 0.95, top_k 20: `ollama.thinking_sampling`) and
  temperature 0 for a call without thinking.

## Loading and memory at the full window

| | |
| :--- | :--- |
| A cold load at `num_ctx` 262,144 (the weights freed first) | **3.5 s** to load (the whole first call: 4.0 s) |
| Memory held after that load | **18.5 GB, all of it on the GPU** |
| Memory held as the final run left it (after prompts of up to 22,000 tokens and long thinking) | 24.5 GB, all on the GPU |

So the full window costs nothing extra on this machine (128 GB), as for gemma (2.6 s, 16 GB).

## Thinking, with and without a JSON schema

One short call each (a sentence of the Heart to translate; at most 8,192 tokens to write, thinking included). Every call ended by itself (`stop`).

| thinking | without a schema: seconds, output tokens, thinking characters | with a schema: seconds, output tokens, thinking characters |
| :--- | :--- | :--- |
| off | 0.9 s, 11, 0 | 0.9 s, 23, 0 |
| `low` | 16.5 s, 570, 1,878 | 11.8 s, 448, 1,509 |
| `medium` | 23.3 s, 857, 3,016 | 19.0 s, 714, 2,464 |
| `xhigh` | 38.5 s, 1,025, 3,474 | 135.7 s, 2,977, 10,120 |
| `true` (what kavi sends for "on") | 101.6 s, 888, 3,271 | 102.6 s, 815, 2,861 |

- **Thinking works at every level, with and without a schema, and the thinking text arrives in its own field** (`message.thinking`); with a schema the answer is the JSON alone. (gemma4:26b-mlx puts its thinking into the
  reply text when a schema is asked; qwen does not.)
- `true` writes as many tokens as `medium`: it is the default level. Its two calls took four times as long as `medium`'s because the machine was busy with other tools at that moment (8 tokens a second against 37):
  **on this host the time of a call says little; the token counts are the measure.**
- The levels differ by how much is thought: about 500, 800 and 1,000 to 3,000 tokens for this one sentence.

## What the final run used, and what was not measured

The final run used thinking on (`true`, so `medium`) for Stage 1 and Stage 3 and off for Stage 2, as calibrated on gemma, with 65,536 tokens of thinking room for Stage 3 (its first edit call thought for 55,000
characters). Not measured: whether `low` or `xhigh` gives a better Stage 1 or Stage 3 on the Heart (each would be a whole run and a reading; the plan's J1 asks for the levels to be measured, not tuned).
