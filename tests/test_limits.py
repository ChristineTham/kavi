"""Phase A2: the context window from the server, the reply's token counts, thinking levels, the per-stage settings."""

import io
import json

from kavi import models, ollama
from kavi.config import Settings


def _server(monkeypatch, info=None, capabilities=("completion", "thinking")):
    ollama._CONTEXT.clear()
    monkeypatch.setattr(ollama, "problem", lambda m: None)
    monkeypatch.setattr(ollama, "call", lambda path, payload=None, timeout=10:
                        {"capabilities": list(capabilities), "model_info": info or {}})


def _chat(monkeypatch, lines, **kw):
    sent = {}

    def fake_request(path, payload=None, timeout=None):
        sent[path] = payload
        return io.BytesIO(b"\n".join(json.dumps(x).encode() for x in lines))

    monkeypatch.setattr(ollama, "request", fake_request)
    model = models.OllamaModel("gemma4:26b-mlx", log=lambda s: None)
    return model.chat([{"role": "user", "content": "x"}], max_tokens=300, **kw), sent["/api/chat"]


def test_the_context_length_is_read_from_the_servers_model_info(monkeypatch):
    _server(monkeypatch, {"general.architecture": "gemma4", "gemma4.context_length": 262144, "gemma4.block_count": 30})
    assert ollama.context_length("gemma4:26b-mlx") == 262144
    assert ollama.context_length("ollama:gemma4:26b-mlx") == 262144          # the same model, spelled with its prefix


def test_a_server_that_does_not_say_leaves_the_context_unknown(monkeypatch):
    _server(monkeypatch, {})
    monkeypatch.delenv("KAVI_OLLAMA_NUM_CTX", raising=False)
    assert ollama.context_length("m:1") is None
    assert ollama.num_ctx("m:1") == ollama.DEFAULT_NUM_CTX

    def down(*args, **kwargs):
        raise OSError("no server")

    ollama._CONTEXT.clear()
    monkeypatch.setattr(ollama, "call", down)
    assert ollama.context_length("m:1") is None                              # not remembered: a server that was down is asked again


def test_the_window_is_asked_for_by_a_setting_then_the_environment_then_the_model(monkeypatch):
    _server(monkeypatch, {"qwen3_5.context_length": 262144})
    monkeypatch.delenv("KAVI_OLLAMA_NUM_CTX", raising=False)
    assert ollama.num_ctx("qwen3.8:27b-mlx") == 262144
    monkeypatch.setenv("KAVI_OLLAMA_NUM_CTX", "100000")
    assert ollama.num_ctx("qwen3.8:27b-mlx") == 100000
    assert ollama.num_ctx("qwen3.8:27b-mlx", requested=32768) == 32768


def test_a_reply_carries_the_servers_token_counts_and_the_window(monkeypatch):
    _server(monkeypatch, {"gemma4.context_length": 262144})
    monkeypatch.delenv("KAVI_OLLAMA_NUM_CTX", raising=False)
    lines = [{"message": {"content": "Thus heard."}},
             {"done": True, "done_reason": "stop", "eval_count": 5, "prompt_eval_count": 1234}]
    reply, payload = _chat(monkeypatch, lines, thinking=True)
    assert (reply.prompt_tokens, reply.tokens, reply.num_ctx, reply.num_predict) == (1234, 5, 262144, 300)
    assert payload["options"]["num_ctx"] == 262144 and payload["think"] is True


def test_a_thinking_level_is_passed_to_a_model_that_has_levels(monkeypatch):
    _server(monkeypatch, {"qwen3_5.context_length": 262144})
    lines = [{"done": True, "done_reason": "stop"}]
    _, payload = _chat(monkeypatch, lines, thinking="medium")
    assert payload["think"] == "medium"
    _, payload = _chat(monkeypatch, lines, thinking=False)
    assert payload["think"] is False


def test_a_model_that_cannot_think_is_not_sent_the_field(monkeypatch):
    _server(monkeypatch, {}, capabilities=("completion",))
    _, payload = _chat(monkeypatch, [{"done": True}], thinking=True)
    assert "think" not in payload


def test_each_stage_has_a_model_and_a_thinking_level(monkeypatch):
    for key in ("KAVI_MODEL", "KAVI_STAGE1_MODEL", "KAVI_STAGE2_MODEL", "KAVI_STAGE3_MODEL"):
        monkeypatch.delenv(key, raising=False)
    s = Settings(model="gemma4:26b-mlx", model2="ollama:qwen3.8:27b-mlx", think3="medium")
    assert [s.model_for(n) for n in (1, 2, 3)] == ["gemma4:26b-mlx", "qwen3.8:27b-mlx", "gemma4:26b-mlx"]
    assert [s.think_for(n) for n in (1, 2, 3)] == [True, True, "medium"]
    assert (s.stage3_passes, s.context_tokens, s.max_output_tokens, s.plain_terms) == (3, 0, 0, False)
    monkeypatch.setenv("KAVI_STAGE2_MODEL", "other:1")
    assert Settings(model="gemma4:26b-mlx").model_for(2) == "other:1"


def test_the_makers_sampling_for_thinking_mode_and_a_seed_reach_the_server(monkeypatch):
    assert ollama.thinking_sampling("gemma4:26b-mlx") == {"temperature": 1.0, "top_p": 0.95, "top_k": 64}
    assert ollama.thinking_sampling("qwen3.8:27b-mlx") == {"temperature": 0.6, "top_p": 0.95, "top_k": 20}
    assert ollama.thinking_sampling("ollama:somethingelse")["temperature"] == 0.6
    lines = [{"message": {"content": "ok"}}, {"done": True, "done_reason": "stop", "eval_count": 1}]
    _server(monkeypatch)
    reply, payload = _chat(monkeypatch, lines, temperature=1.0, top_p=0.95, top_k=64, seed=7, thinking=True)
    assert payload["options"]["top_k"] == 64 and payload["options"]["top_p"] == 0.95 and payload["options"]["seed"] == 7
    assert payload["options"]["temperature"] == 1.0
    reply, payload = _chat(monkeypatch, lines, thinking=False)
    assert "top_k" not in payload["options"] and "seed" not in payload["options"]
