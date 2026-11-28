#!/usr/bin/env python3
"""kavi with an agent in the model's place.

`kavi translate` is run exactly as the command line runs it: the text is cut into sentences, the lexicon gives every word its candidates, each stage builds its prompt, the
answers are read, checked and applied, Stage 3 loops, the pages are built and the run is kept. One thing differs: where the pipeline would send a prompt to a local model,
this script writes the prompt to a file in an exchange folder and waits until the answer has been written beside it. Whoever writes the answers is the model of all three
stages. Nothing in kavi's source is changed: the model pool is replaced, here, by one that holds the file exchange.

  kavi_agent.py run TEXT.md --exchange DIR [--agent-name NAME] [--window TOKENS] [any flag of `kavi translate`]
      Start a run (in the background: it waits for answers). DIR must be new or empty. It writes, for the call numbered NNN:
        DIR/NNN.prompt.md    what the model is given in that call, and how to answer
        DIR/NNN.reply.txt    (written by the agent) the answer, and nothing else
        DIR/NNN.error.txt    why an answer was refused (not the JSON that the call asks for); the refused answer is kept as NNN.reply.refused-K.txt
        DIR/state.json       the call that waits for its answer
        DIR/driver.log       what the run printed
        DIR/DONE or FAILED   the end of the run
      `touch DIR/ABORT` stops a run that waits.

  kavi_agent.py next DIR [--after N] [--timeout SECONDS]
      Wait for the next call that needs an answer, or for the end of the run, and print which. `--after N` says that call N has been handed to someone: only a later
      call is reported, or call N again when its answer was refused. Exit code: 0 a call waits or the run is done, 1 the run failed, 2 nothing yet (ask again).

The model's name in the run's files is `agent-NAME`. No answer is cached, and thinking is off in the settings (an agent thinks as it will). `--window` is the context
window the planner cuts a long text for (default 120,000 tokens): a smaller window gives smaller calls.
"""
import argparse
import json
import sys
import time
import traceback
from pathlib import Path

POLL = 0.25          # seconds between looks at the exchange folder
SETTLE = 0.5         # an answer file is read when it has not changed for this long


def _write(path: Path, text: str) -> None:
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


def _json_problem(text: str) -> str:
    """Why an answer that must be JSON cannot be read, or '' when it can (a code fence round it is allowed: the pipeline strips it)."""
    body = text.strip()
    if body.startswith("```"):
        body = body.split("\n", 1)[1] if "\n" in body else ""
        body = body.rsplit("```", 1)[0]
    start = body.find("{")
    if start < 0:
        return "the answer has no JSON object in it"
    try:
        json.JSONDecoder().raw_decode(body[start:])
    except ValueError as e:
        return f"the answer is not valid JSON: {e}"
    return ""


class AgentModel:
    """A model whose every call is a pair of files: the prompt it writes, the answer it waits for."""

    def __init__(self, folder: Path, window: int, name: str):
        self.dir, self.num_ctx, self.name, self.path = folder, window, name, name
        self.n, self.stage, self.part = 0, "", ""

    def unload(self) -> None:
        pass

    def _state(self, **state) -> None:
        _write(self.dir / "state.json", json.dumps(dict(state, model=self.name, updated=time.strftime("%Y-%m-%dT%H:%M:%S%z")), ensure_ascii=False, indent=1))

    def _wait(self, reply: Path) -> str:
        while True:
            if (self.dir / "ABORT").exists():
                raise SystemExit("the run was stopped (ABORT in the exchange folder)")
            if reply.exists() and reply.stat().st_size and time.time() - reply.stat().st_mtime > SETTLE:
                return reply.read_text(encoding="utf-8")
            time.sleep(POLL)

    def chat(self, messages: list[dict], max_tokens: int = 2048, schema: dict | None = None, **kw):
        from kavi.models import Reply

        self.n += 1
        stem = f"{self.n:03d}"
        label = self.stage + (f" ({self.part})" if self.part else "")
        prompt, reply, error = self.dir / f"{stem}.prompt.md", self.dir / f"{stem}.reply.txt", self.dir / f"{stem}.error.txt"
        form = ("one JSON object and nothing else (no code fence, no comment before or after it), in the shape the prompt asks for. It must match this schema:\n"
                + json.dumps(schema, ensure_ascii=False) if schema else "plain text, in exactly the form the prompt asks for, and nothing else (no preface, no comment after it).")
        parts = [f"# kavi model call {stem}: {label or 'a stage call'}",
                 "You are the language model in this one call. Everything between the two rules below is what the model is given: nothing more is known to it, "
                 "and it remembers no other call.",
                 f"Write your answer to this file, complete, in one piece:\n{reply}",
                 f"The answer is {form}",
                 "=" * 100]
        for m in messages:
            parts.append(f"[{m['role']}]\n{m['content']}")
        parts.append("=" * 100)
        text = "\n\n".join(parts) + "\n"
        _write(prompt, text)
        t0, refused = time.time(), 0
        while True:
            self._state(pending=stem, stage=label, format="json" if schema else "text", prompt=str(prompt), reply=str(reply), refused=refused)
            answer = self._wait(reply)
            problem = _json_problem(answer) if schema else ""
            if not problem or refused >= 2:               # after two refusals the pipeline has the answer as it is, and deals with it as with any model's
                break
            refused += 1
            reply.replace(self.dir / f"{stem}.reply.refused-{refused}.txt")
            _write(error, problem + "\n")
        self._state(pending=None, answered=stem, stage=label)
        sys.stderr.write(f"   call {stem} {label}: answered after {time.time() - t0:.0f} s, {len(answer)} characters\n")
        sys.stderr.flush()
        return Reply(answer, "stop", max(1, len(answer) // 4), time.time() - t0, "", len(text) // 3, self.num_ctx, max_tokens)


class AgentPool:
    """The model pool of a run: one agent for every stage."""

    def __init__(self, model: AgentModel):
        self.model = model

    def get(self, role: str) -> AgentModel:
        return self.model

    def release(self, role: str | None = None) -> None:
        pass

    def release_all(self) -> None:
        pass


def cmd_run(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="kavi_agent.py run", description="Run `kavi translate` with an agent answering the model's calls through files.")
    ap.add_argument("--exchange", required=True, help="a new or empty folder for the prompts and the answers")
    ap.add_argument("--agent-name", default="claude", help="the model's name in the run's files is agent-NAME (default: claude)")
    ap.add_argument("--window", type=int, default=120000, help="the context window the planner cuts a long text for, in tokens (default 120000)")
    args, rest = ap.parse_known_args(argv)
    folder = Path(args.exchange).resolve()
    folder.mkdir(parents=True, exist_ok=True)
    if any(folder.glob("*.prompt.md")) or (folder / "DONE").exists() or (folder / "FAILED").exists():
        sys.exit(f"{folder} holds an earlier run: name a new exchange folder")
    (folder / "ABORT").unlink(missing_ok=True)

    from kavi import cli, config, models, pipeline

    model = AgentModel(folder, args.window, f"agent-{args.agent_name}")
    models.ModelPool.for_settings = classmethod(lambda cls, settings, log=None: AgentPool(model))        # the pool of this run: the file exchange
    check = config.Settings.check
    config.Settings.check = lambda self, all_languages=False, models=True, stages=(1, 2, 3): check(self, all_languages, False, stages)   # the data is checked; there is no local model to check
    generate = pipeline.Translator._generate

    def _generate(self, stage, mdl, messages, max_tokens, thinking, schema=None, overrun_retry=True, **log):
        mdl.stage, mdl.part = stage, str(log.get("part", ""))                                              # so that a prompt file says which call it is
        return generate(self, stage, mdl, messages, max_tokens, thinking, schema, overrun_retry=overrun_retry, **log)

    pipeline.Translator._generate = _generate
    log = open(folder / "driver.log", "a", encoding="utf-8", buffering=1)
    sys.stderr = sys.stdout = log
    started = time.time()
    try:
        code = cli.main(["translate", *rest, "--model", model.name, "--no-cache", "--think", "off"])
    except SystemExit as e:
        code = e.code if isinstance(e.code, int) else 1
        log.write(f"stopped: {e}\n")
    except Exception:
        log.write(traceback.format_exc())
        _write(folder / "FAILED", json.dumps({"calls": model.n, "seconds": round(time.time() - started, 1), "error": traceback.format_exc().strip().splitlines()[-1]}, ensure_ascii=False, indent=1))
        return 1
    result = {"exit": code, "calls": model.n, "seconds": round(time.time() - started, 1), "model": model.name}
    _write(folder / ("DONE" if code == 0 else "FAILED"), json.dumps(result, ensure_ascii=False, indent=1))
    return code or 0


def cmd_next(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="kavi_agent.py next", description="Wait for the next call that needs an answer, or for the end of the run.")
    ap.add_argument("exchange")
    ap.add_argument("--after", type=int, default=0, help="the last call already handed to someone: only a later call is reported, or this one again when its answer was refused")
    ap.add_argument("--timeout", type=float, default=540, help="seconds to wait before saying that nothing is pending yet (default 540)")
    a = ap.parse_args(argv)
    folder = Path(a.exchange).resolve()
    end = time.time() + a.timeout
    while True:
        for name, code in (("DONE", 0), ("FAILED", 1)):
            if (folder / name).exists():
                print(f"{name} {(folder / name).read_text(encoding='utf-8').strip()}")
                if code:
                    print(f"see {folder / 'driver.log'}")
                return code
        state = {}
        if (folder / "state.json").exists():
            try:
                state = json.loads((folder / "state.json").read_text(encoding="utf-8"))
            except ValueError:
                state = {}
        stem = state.get("pending")
        if stem and not Path(state["reply"]).exists():
            n, error = int(stem), folder / f"{stem}.error.txt"
            again = n == a.after and state.get("refused", 0) and error.exists()
            if n > a.after or again:
                size = Path(state["prompt"]).stat().st_size
                print(f"CALL {n} {state.get('stage', '')}: answer as {'JSON' if state.get('format') == 'json' else 'plain text'}")
                print(f"prompt: {state['prompt']} ({size:,} bytes)")
                print(f"reply:  {state['reply']}")
                if again:
                    print(f"REFUSED (answer {state['refused']} of this call): {error.read_text(encoding='utf-8').strip()}")
                return 0
        if time.time() > end:
            print("WAITING: no new call is pending and the run has not ended (ask again)")
            return 2
        time.sleep(POLL)


def main() -> int:
    if len(sys.argv) < 2 or sys.argv[1] not in ("run", "next"):
        sys.stderr.write(__doc__)
        return 2
    return cmd_run(sys.argv[2:]) if sys.argv[1] == "run" else cmd_next(sys.argv[2:])


if __name__ == "__main__":
    sys.exit(main())
