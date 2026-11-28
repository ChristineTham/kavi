#!/usr/bin/env python3
"""Answer the calls of a `kavi_agent.py run` from the recorded replies of earlier runs, with no model and no agent: a check of the driver.

  answer_from_record.py EXCHANGE CALLS.jsonl [CALLS.jsonl ...]

Each call the run makes is answered with the next recorded reply of the same stage (`stage1`, `stage2`, `stage3.copy`, `stage3`, `stage3.judge`, `stage3.align`), taken from
the files in the order given. When the recorded runs had the same text, glossary and code, the pages that come out must be the recorded run's pages: the exchange changes
nothing in the pipeline. Stops when the run is done, when it fails, or when a stage has no recorded reply left.
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    exchange, records = sys.argv[1], sys.argv[2:]
    replies: dict[str, list[str]] = {}
    for path in records:
        for line in Path(path).read_text(encoding="utf-8").splitlines():
            if line.strip():
                c = json.loads(line)
                if c.get("reply"):
                    replies.setdefault(c["stage"], []).append(c["reply"])
    after = 0
    while True:
        out = subprocess.run([sys.executable, str(HERE / "kavi_agent.py"), "next", exchange, "--after", str(after), "--timeout", "300"], capture_output=True, text=True)
        head = out.stdout.strip().splitlines()[0] if out.stdout.strip() else ""
        print(head)
        if not head.startswith("CALL "):
            return out.returncode
        n, stage = int(head.split()[1]), head.split()[2].rstrip(":")
        reply = next(l.split(":", 1)[1].split(" (")[0].strip() for l in out.stdout.splitlines() if l.startswith("reply:"))
        if not replies.get(stage):
            print(f"no recorded reply left for {stage}")
            (Path(exchange) / "ABORT").touch()
            return 3
        tmp = Path(reply + ".part")
        tmp.write_text(replies[stage].pop(0), encoding="utf-8")
        tmp.replace(reply)
        after = n


if __name__ == "__main__":
    sys.exit(main())
