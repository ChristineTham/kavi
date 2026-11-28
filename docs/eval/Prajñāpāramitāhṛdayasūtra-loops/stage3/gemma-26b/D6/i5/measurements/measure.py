"""Two measurements of the model alone, on the frozen Heart inputs, before a change is built on them (the reviewer's changes 3 and 4 of D6 iteration 4's review).

  measure.py OUT_DIR says NAME 'n=sentence' ...      the judge with a `says` question (more / same / less) in place of `faithful`, on chosen pairs (A is Stage 1's own sentence)
  measure.py OUT_DIR align NAME [think]              for every word of every sentence's analysis, the words of Stage 1's sentence that render it, or `none`
"""
import json, re, sys, time
from pathlib import Path
from kavi import stage1, stage3
from kavi.config import Settings
from kavi.interlinear import analyse_tokens, modern
from kavi.language import set_language
from kavi.models import OllamaModel
from kavi.ollama import thinking_sampling
from kavi.pipeline import Translator
from kavi.sanskrit import SanskritLexicon

MODEL = "gemma4:26b-mlx"
L = Path("docs/eval/Prajñāpāramitāhṛdayasūtra-loops")
SRC = Path("/Users/christie/Repositories/Sanskrit/dsbc/texts/romanized/sūtrapiṭaka/prajñāpāramitā/Prajñāpāramitāhṛdayasūtram [saṃkṣiptamātṛkā].md")

JUDGE_SAYS = ("For each numbered sentence below there are two English versions, A and B, of the same {lang} sentence, with the grammatical analysis of its words and the problems that "
              "a check found in each version (none where it found none). B is A with a mend made. You are also given the free translation of the whole text and the translation so "
              "far, for context. Answer two questions about each sentence, each by itself. First, `sound`: is B sound English, a sentence that a reader who does not know {lang} "
              "understands at once? Answer `yes` or `no`. It is `no` when B repeats a word or an item by mistake, when a verb does not agree with its subject, when it is a row of "
              "words or a fragment where A is a sentence, or when a reader has to read it twice. B may be longer, plainer or more exact than A and still be sound: do not answer "
              "`no` because A reads more smoothly. Second, `says`: does B say something of the ORIGINAL sentence that A does not say? Answer `more` when B has a word, an item or a "
              "relation of the original (a subject or an object, a case, a tense, a number, a negation) that A lacks or has wrong; `same` when B says what A says in other words; "
              "`less` when B has lost something of the original that A has, or says something the original does not. The analysis is a help, not the authority: where it "
              "contradicts a version that makes sense, that version wins, and a sense that follows a dictionary meaning into nonsense loses. Answer one line per sentence and "
              "nothing else, in this form, with the full number as shown: `number: sound=yes, says=more`.")

ALIGN = ("Below are the numbered sentences of a {lang} text. For each there is a grammatical analysis (each word with its dictionary form, its grammar and the dictionary's meaning for "
         "it in that form) and, after `Translation:`, the English sentence that renders it. For every word of each sentence's analysis, give the words of the English sentence that "
         "render that word, copied exactly as they stand in the sentence, or `none` when the sentence has no words for it. A particle that the sentence renders by its tense or its "
         "order has `none`. Do not judge whether the rendering is good: only find it. Answer in JSON, one entry for every word, in the order of the analysis: "
         '{{"units": [{{"n": "2.1", "words": [{{"word": "rājānaṃ", "english": "the king"}}, {{"word": "udyāne", "english": "none"}}]}}]}}.')
ALIGN_SCHEMA = {"type": "object", "required": ["units"], "properties": {"units": {"type": "array", "items": {"type": "object", "required": ["n", "words"], "properties": {
    "n": {"type": "string"}, "words": {"type": "array", "items": {"type": "object", "required": ["word", "english"], "properties": {"word": {"type": "string"}, "english": {"type": "string"}}}}}}}}}


class NoPool:
    def get(self, role): raise RuntimeError("no model through the pool")
    def release(self, role=None): pass


out, kind, name = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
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
model = OllamaModel(MODEL, log=lambda m: None)
t0 = time.time()
if kind == "says":
    pairs = dict(x.split("=", 1) for x in sys.argv[4:])
    items = [(by[n], base[n], b, stage3.problems_of(tr, by[n], base[n], hints, base[n]), stage3.problems_of(tr, by[n], b, hints, base[n])) for n, b in pairs.items()]
    stage3.JUDGE = JUDGE_SAYS
    messages = stage3.judge_messages(tr, items, free, dict(base), hints, baseline=True)
    reply = model.chat(messages, max_tokens=17000, thinking=True, seed=s.seed, **thinking_sampling(MODEL))
    answers = {m.group(1): (m.group(2).lower(), m.group(3).lower()) for m in re.finditer(r"^\W*\[?([\d.]+)\]?\W*sound\W*(yes|no)\W+says\W*(more|same|less)", reply.text, re.I | re.M)}
    record = {"name": name, "seconds": round(time.time() - t0, 1), "finish": reply.finish_reason, "tokens": reply.tokens, "reply": reply.text, "thinking": reply.thinking,
              "pairs": {n: {"A": base[n], "B": b} for n, b in pairs.items()}, "answers": {n: list(v) for n, v in answers.items()}}
    print(name, record["seconds"], "s;", reply.text.replace("\n", " | "))
else:
    think = len(sys.argv) > 4 and sys.argv[4] == "think"
    todo = [u for u in active if not u.title]
    blocks = "\n\n".join(stage3.unit_block(tr, u, None, {u.number: base[u.number]}, None, sentence="") for u in todo)
    blocks = "\n".join(line for line in blocks.split("\n") if not line.startswith("  Check: "))
    messages = [{"role": "system", "content": "You are a careful reader of English translations of classical Sanskrit Buddhist texts."},
                {"role": "user", "content": ALIGN.format(lang="Sanskrit") + "\n\n" + blocks}]
    kw = thinking_sampling(MODEL) if think else {"temperature": 0.0}
    reply = model.chat(messages, max_tokens=24000 if think else 9000, thinking=think, seed=s.seed, schema=ALIGN_SCHEMA, **kw)
    found = {}
    for obj in stage3._json_objects(reply.text):
        if "n" in obj and isinstance(obj.get("words"), list):
            found[str(obj["n"])] = [(str(w.get("word", "")), str(w.get("english", ""))) for w in obj["words"] if isinstance(w, dict)]
    none = {n: [w for w, e in ws if e.strip().lower() == "none"] for n, ws in found.items()}
    missing = {u.number: len([t for t in u.tokens if not t.punct]) - len(found.get(u.number, [])) for u in todo}
    not_in = {n: [(w, e) for w, e in ws if e.strip().lower() != "none" and e.strip().lower() not in base[n].lower()] for n, ws in found.items() if n in base}
    record = {"name": name, "thinking_on": think, "seconds": round(time.time() - t0, 1), "finish": reply.finish_reason, "tokens": reply.tokens, "prompt": messages[-1]["content"],
              "reply": reply.text, "thinking": reply.thinking, "none": none, "entries_missing": {n: k for n, k in missing.items() if k}, "not_in_sentence": {n: v for n, v in not_in.items() if v}}
    print(name, record["seconds"], "s; finish", reply.finish_reason, "; tokens", reply.tokens)
    for n, ws in none.items():
        if ws: print("  none:", n, ws)
    print("  entries missing:", record["entries_missing"]); print("  given words that do not stand in the sentence:", record["not_in_sentence"])
(out / f"{name}.json").write_text(json.dumps(record, ensure_ascii=False, indent=1), encoding="utf-8")
