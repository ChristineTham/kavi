#!/usr/bin/env python3
"""A kept Stage 2 file with the model's own choice of candidate put back.

  python3 model_choice_stage2.py RUN/stage2.json EXCHANGE_DIR OUT.json

Under `--parse-policy lexicon` (the default for Sanskrit) a run's `stage2.json` records the lexicon's first candidate wherever the model named another; the
model's number is only in the replies. This writes the same file with the model's number for every word it answered (the glosses are those of the run, as
they stand after the compound glosses were asked again), so that `kavi translate --until 2 --stage2-from OUT.json --parse-policy model` builds the page with
the model's choice and no model is asked again."""
import json
import sys
from pathlib import Path


def main() -> int:
    kept = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    folder = Path(sys.argv[2])
    chosen: dict[tuple[str, int], int] = {}
    for reply in sorted(folder.glob("[0-9][0-9][0-9].reply.txt")):
        prompt = (folder / f"{reply.name[:3]}.prompt.md").read_text(encoding="utf-8")
        if "candidate parses" not in prompt:
            continue                                           # a call that asks compound glosses again: it gives no parse
        try:
            answer = json.loads(reply.read_text(encoding="utf-8"))
        except ValueError:
            continue
        for u in answer.get("units", []):
            for w in u.get("words", []):
                if isinstance(w.get("parse"), int) and isinstance(w.get("n"), int):
                    chosen[(str(u.get("n")), w["n"])] = w["parse"]
    changed = total = 0
    for u in kept["units"]:
        for w in u["words"]:
            total += 1
            k = chosen.get((str(u["n"]), w["n"]))
            if k is not None and k >= 1 and k != w.get("parse"):
                w["parse"] = k
                changed += 1
    Path(sys.argv[3]).write_text(json.dumps(kept, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{total} words; the model's number put back for {changed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
