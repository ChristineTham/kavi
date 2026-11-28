"""Ask the Stage 3 judge (the current JUDGE prompt of src/kavi/stage3.py) about chosen pairs of the frozen Heart inputs: Stage 1's own sentence (A) and an edited sentence (B)
that an earlier run produced. A measurement of the judge alone, to see whether its two answers tell a sound mend from a broken one before a whole run is spent on it.

  judge_experiment.py OUT_DIR NAME 'n=sentence' 'n=sentence' ...
"""
import json, sys, time
from pathlib import Path
from kavi import stage1, stage3
from kavi.config import Settings
from kavi.interlinear import analyse_tokens
from kavi.language import set_language
from kavi.models import OllamaModel
from kavi.ollama import thinking_sampling
from kavi.pipeline import Translator
from kavi.sanskrit import SanskritLexicon

MODEL = "gemma4:26b-mlx"
L = Path("docs/eval/Prajñāpāramitāhṛdayasūtra-loops")
SRC = Path("/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md")


class NoPool:
    def get(self, role): raise RuntimeError("no model through the pool")
    def release(self, role=None): pass


out, name, pairs = Path(sys.argv[1]), sys.argv[2], dict(x.split("=", 1) for x in sys.argv[3:])
s = Settings(); s.use_language("sa"); s.cache_dir = out / "cache"
lex = SanskritLexicon(s.data_dir); set_language(lex)
tr = Translator(s, lex, NoPool(), progress=lambda m: None, use_cache=False)
_, units = tr.build_units(SRC.read_text(encoding="utf-8"), None)
for u in units:
    if u.source.strip() and not u.tokens:
        u.tokens = analyse_tokens(lex, u.masked or u.source)
whole = stage1.plain_text(units)
tr.stage2(units, whole, answers_from=(L / "frozen/stage2.json").read_text(encoding="utf-8"))
active = [u for u in units if u.source.strip() and not u.kept_source]
stage3.mark_titles(active)
hints = stage3.hints_for(tr, active)
by = {u.number: u for u in active}
free = (L / "frozen/stage1.txt").read_text(encoding="utf-8").strip()
base = stage3.parse_lines((L / "stage3/gemma-26b/D6/i1/run/stage3.baselines.txt").read_text(encoding="utf-8"), list(by))
items = [(by[n], base[n], b, stage3.problems_of(tr, by[n], base[n], hints, base[n]), stage3.problems_of(tr, by[n], b, hints, base[n])) for n, b in pairs.items()]
messages = stage3.judge_messages(tr, items, free, dict(base), hints, baseline=True)
(out / f"{name}.prompt.txt").write_text(messages[-1]["content"], encoding="utf-8")
t0 = time.time()
reply = OllamaModel(MODEL, log=lambda m: None).chat(messages, max_tokens=17000, thinking=True, seed=s.seed, **thinking_sampling(MODEL))
record = {"name": name, "seconds": round(time.time() - t0, 1), "finish": reply.finish_reason, "tokens": reply.tokens, "reply": reply.text, "thinking": reply.thinking,
          "pairs": {n: {"A": base[n], "B": b, "problems_A": pa, "problems_B": pb} for (u, a, b, pa, pb), n in zip(items, pairs)},
          "answers": {n: list(v) for n, v in stage3.parse_judgements(reply.text, list(pairs)).items()}}
(out / f"{name}.json").write_text(json.dumps(record, ensure_ascii=False, indent=1), encoding="utf-8")
print(name, record["seconds"], "s;", reply.text.replace("\n", " | "))
for n, p in record["pairs"].items():
    print("  ", n, "problems A", len(p["problems_A"]), "B", len(p["problems_B"]), "|", p["B"][:110])
