from kavi.config import Settings


def test_an_ollama_model_is_told_from_an_mlx_one(tmp_path):
    from kavi.ollama import is_ollama, model_name
    assert is_ollama("gemma4:26b-mlx") and is_ollama("ollama:gemma4") and model_name("ollama:gemma4") == "gemma4"
    assert not is_ollama("mlx-community/Qwen3.8-27B-bf16") and not is_ollama(str(tmp_path)) and not is_ollama("")
    odd = tmp_path / "a:b"                                   # a folder with a colon in its name is still a folder
    odd.mkdir()
    assert not is_ollama(str(odd))


def test_the_ollama_model_reads_a_streamed_chat(monkeypatch):
    import io, json
    from kavi import models, ollama
    sent = {}
    lines = [{"message": {"thinking": "hm"}}, {"message": {"content": "Thus heard "}}, {"message": {"content": "by me."}},
             {"done": True, "done_reason": "length", "eval_count": 7}]

    def fake_request(path, payload=None, timeout=None):
        sent[path] = payload
        return io.BytesIO(b"\n".join(json.dumps(x).encode() for x in lines))

    monkeypatch.setattr(ollama, "problem", lambda m: None)
    monkeypatch.setattr(ollama, "call", lambda path, payload=None, timeout=10: {"capabilities": ["completion", "thinking"]})
    monkeypatch.setattr(ollama, "request", fake_request)
    pool = models.ModelPool.for_settings(Settings(model="gemma4:26b-mlx"), log=lambda m: None)
    m = pool.get("stage1")
    assert isinstance(m, models.OllamaModel) and pool.get("stage2") is m and pool.get("stage3") is m     # one model for every stage
    r = m.chat([{"role": "user", "content": "x"}], max_tokens=64, temperature=0.0, thinking=False)
    assert (r.text, r.finish_reason, r.tokens, r.thinking) == ("Thus heard by me.", "length", 7, "hm")
    p = sent["/api/chat"]
    assert p["model"] == "gemma4:26b-mlx" and p["think"] is False and p["options"]["num_predict"] == 64
    assert p["options"]["num_ctx"] >= 8192                                          # never Ollama's small default window


def test_thinking_that_arrives_in_the_reply_text_is_split_from_the_answer(monkeypatch):
    import io, json
    from kavi import models, ollama
    from kavi.models import OllamaModel, _split_thought
    assert _split_thought("Thus heard by me.") == ("", "Thus heard by me.")
    assert _split_thought("<think>hm</think>Thus heard by me.") == ("hm", "Thus heard by me.")
    assert _split_thought("hm</think> Thus heard by me.") == ("hm", "Thus heard by me.")
    draft = 'An edit could be {"n": "1.1", "sentence": "A draft."}. No: none is needed.'
    assert _split_thought(draft + '<channel|>{"edits": []}') == (draft, '{"edits": []}')                      # gemma's thinking before the mark that closes its channel
    assert _split_thought("<|channel>thought\nhm<channel|>draft<channel|>answer") == ("hm\ndraft", "answer")    # the answer follows the last mark
    lines = [{"message": {"content": "I think no edit is needed."}}, {"message": {"content": '<channel|>{"edits": []}'}}, {"done": True, "done_reason": "stop", "eval_count": 9}]

    monkeypatch.setattr(ollama, "problem", lambda m: None)
    monkeypatch.setattr(ollama, "call", lambda path, payload=None, timeout=10: {"capabilities": ["completion", "thinking"]})
    monkeypatch.setattr(ollama, "request", lambda path, payload=None, timeout=None: io.BytesIO(b"\n".join(json.dumps(x).encode() for x in lines)))
    m = models.ModelPool.for_settings(Settings(model="gemma4:26b-mlx"), log=lambda m: None).get("stage3")
    r = m.chat([{"role": "user", "content": "x"}], thinking=True, schema={"type": "object"})
    assert (r.text, r.thinking) == ('{"edits": []}', "I think no edit is needed.")


def test_a_reply_stuck_repeating_a_few_characters_is_a_runaway():
    from kavi.models import _runaway
    assert _runaway(["is-"] * 300) and _runaway(["\\u0"] * 20) and _runaway(["x"] * 400)
    assert not _runaway(list("The quick brown fox jumps over the lazy dog. " * 12)) and not _runaway(["-"] * 80 + ["\n", "a"] * 80)
    assert not _runaway(["is-"] * 50)                                                             # a short repetition is not one
    assert _runaway(["{"] + ["\n", "  "] * 200) and not _runaway(["{", "\n", "  ", '"a"', ":", " ", "1", "\n", "}"] * 40)       # blank space without end; a pretty-printed answer is not


def test_a_stage_can_have_its_own_model_and_the_context_reaches_the_model(monkeypatch):
    from kavi import models, ollama
    monkeypatch.setattr(ollama, "problem", lambda m: None)
    monkeypatch.setattr(ollama, "call", lambda path, payload=None, timeout=10: {"capabilities": []})
    s = Settings(model="gemma4:26b-mlx", model3="qwen3.8:27b-mlx", context_tokens=20000)
    pool = models.ModelPool.for_settings(s, log=lambda m: None)
    first, last = pool.get("stage1"), pool.get("stage3")
    assert first is pool.get("stage2") and first is not last                       # two models, shared by name
    assert (first.name, last.name) == ("gemma4:26b-mlx", "qwen3.8:27b-mlx")
    assert first.num_ctx == last.num_ctx == 20000                                  # Settings.context_tokens is the window asked for


def test_releasing_the_pool_frees_each_loaded_model_once(monkeypatch):
    from kavi import models, ollama
    asked = []
    monkeypatch.setattr(ollama, "problem", lambda m: None)
    monkeypatch.setattr(ollama, "call", lambda path, payload=None, timeout=10: asked.append((path, payload)) or {"capabilities": []})
    pool = models.ModelPool.for_settings(Settings(model="gemma4:26b-mlx", model3="qwen3.8:27b-mlx"), log=lambda m: None)
    for stage in ("stage1", "stage2", "stage3"):
        pool.get(stage)
    pool.release_all()
    unloads = [p for path, p in asked if path == "/api/generate"]
    assert sorted(u["model"] for u in unloads) == ["gemma4:26b-mlx", "qwen3.8:27b-mlx"] and all(u["keep_alive"] == 0 for u in unloads)
    assert not pool._models
