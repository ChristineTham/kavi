import asyncio
import json
import re
import subprocess
import time
from pathlib import Path

ROOT = Path(WORKSPACES[0])
OUT_ROOT = ROOT / "docs/eval/Dhvajāgrasūtra-neon/2026-12-23"
KAVI_AGENT = ROOT / ".agents/skills/kavi-translate/scripts/kavi_agent.py"
LOG_STEP = ROOT / ".claude/skills/kavi-calibrate-text/scripts/log_step.py"
BRIEF_PATH = ROOT / ".agents/skills/kavi-translate/references/model-call.md"

exchange_dir = OUT_ROOT / "exchange"
run_dir = OUT_ROOT / "run"
timing_log = OUT_ROOT / "timing.jsonl"
input_file = OUT_ROOT / "Dhvajāgrasūtra.clean.md"

brief_raw = BRIEF_PATH.read_text(encoding="utf-8")
brief_template = brief_raw.split("\n---\n", 1)[1].strip()


def stage_num(stage_label: str) -> str:
    if stage_label.startswith("stage1"):
        return "1"
    if stage_label.startswith("stage2"):
        return "2"
    if stage_label.startswith("stage3"):
        return "3"
    return "0"


if (exchange_dir / "DONE").exists():
    log("Dhvajāgrasūtra: already DONE")
else:
    extra_flags: list[str] = []
    if exchange_dir.exists() and any(exchange_dir.iterdir()):
        ts = time.strftime("%Y%m%d-%H%M%S")
        backup = OUT_ROOT / f"exchange-prev-{ts}"
        exchange_dir.rename(backup)
        if run_dir.exists() and any(run_dir.iterdir()):
            run_backup = OUT_ROOT / f"run-prev-{ts}"
            run_dir.rename(run_backup)
            saved_s1 = run_backup / "stage1.txt"
            saved_s2 = run_backup / "stage2.json"
            if saved_s1.exists() and saved_s1.stat().st_size > 0:
                extra_flags.extend(["--stage1-from", str(saved_s1)])
            if saved_s2.exists() and saved_s2.stat().st_size > 0:
                extra_flags.extend(["--stage2-from", str(saved_s2)])

    phase("Dhvajāgrasūtra (gretil:sa_dhvajAgrasUtra, 20 sections)")
    driver_cmd = [
        "uv", "run", "python", str(LOG_STEP), str(timing_log),
        "--step", "kavi with Gemini Neon as the model: Dhvajāgrasūtra",
        "--stage", "0", "--kind", "kavi", "--model", "agent-neon",
        "--output", str(run_dir), "--",
        "uv", "run", "python", str(KAVI_AGENT), "run", str(input_file),
        "--lang", "sa", "--agent-name", "neon",
        "--exchange", str(exchange_dir),
        "--keep", str(run_dir),
        "-o", str(run_dir / "out.md"),
        *extra_flags,
    ]
    driver = subprocess.Popen(driver_cmd, cwd=str(ROOT))
    log(f"Started kavi_agent driver pid={driver.pid}")

    last_n = 0
    try:
        while True:
            proc = await asyncio.create_subprocess_exec(
                "uv", "run", "python", str(KAVI_AGENT), "next", str(exchange_dir),
                "--after", str(last_n), "--timeout", "120",
                cwd=str(ROOT),
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )
            out_b, err_b = await proc.communicate()
            out = out_b.decode("utf-8", errors="replace").strip()

            if out.startswith("DONE"):
                log(f"Dhvajāgrasūtra: {out}")
                driver.wait(timeout=60)
                break

            if out.startswith("FAILED") or proc.returncode == 1:
                driver.wait(timeout=60)
                raise RuntimeError(f"Dhvajāgrasūtra failed: {out}")

            if out.startswith("WAITING") or proc.returncode == 2:
                if driver.poll() is not None and not (exchange_dir / "DONE").exists():
                    raise RuntimeError(f"Driver exited unexpectedly with code {driver.returncode}")
                continue

            m_call = re.match(r"CALL (\d+)\s+([^:]+):", out)
            m_prompt = re.search(r"^prompt:\s+(.+?)\s+\(", out, re.M)
            m_reply = re.search(r"^reply:\s+(.+)$", out, re.M)
            m_refused = re.search(r"^REFUSED\s+(.+)$", out, re.M)

            if not (m_call and m_prompt and m_reply):
                raise RuntimeError(f"Unexpected next output:\n{out}\nstderr:\n{err_b.decode('utf-8', errors='replace')}")

            n = int(m_call.group(1))
            stage = m_call.group(2).strip()
            prompt_path = m_prompt.group(1).strip()
            reply_path = m_reply.group(1).strip()

            brief = brief_template.replace("{PROMPT}", prompt_path).replace("{REPLY}", reply_path)
            if m_refused:
                brief += f"\n\nYour previous answer to this call was refused: {m_refused.group(1).strip()}\nMend that and write the answer file again, complete."

            log(f"Dhvajāgrasūtra: dispatching call {n:03d} ({stage})")
            t0 = time.monotonic()
            res = await agent(
                brief,
                schema={"type": "string"},
                role=f"dhvajagra call {n:03d} ({stage})",
                type_name="kavi-model",
                model="inherit",
            )
            dur_ms = round((time.monotonic() - t0) * 1000)
            log(f"Dhvajāgrasūtra: call {n:03d} ({stage}) done in {dur_ms / 1000:.1f}s -> {res[:120]}")

            subprocess.run(
                [
                    "uv", "run", "python", str(LOG_STEP), str(timing_log),
                    "--step", f"call {n} ({stage}) answered by Gemini Neon subagent",
                    "--stage", stage_num(stage),
                    "--kind", "subagent",
                    "--model", "agent-neon",
                    "--duration-ms", str(dur_ms),
                    "--output", reply_path,
                ],
                cwd=str(ROOT),
                check=False,
            )
            last_n = n
    except Exception:
        if driver.poll() is None:
            (exchange_dir / "ABORT").write_text("aborted by workflow error\n", encoding="utf-8")
            try:
                driver.wait(timeout=15)
            except Exception:
                driver.terminate()
        raise

print("Dhvajāgrasūtra completed successfully.")
