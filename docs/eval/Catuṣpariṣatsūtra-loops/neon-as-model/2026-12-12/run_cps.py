import asyncio
import json
import re
import subprocess
import time
from pathlib import Path

ROOT = Path(WORKSPACES[0])
OUT_ROOT = ROOT / "docs/eval/Catuṣpariṣatsūtra-loops/neon-as-model/2026-12-12"
INPUT_FILE = OUT_ROOT / "cps-sections-1-21.md"
EXCHANGE_DIR = OUT_ROOT / "exchange"
RUN_DIR = OUT_ROOT / "run"
TIMING_LOG = OUT_ROOT / "timing.jsonl"
KAVI_AGENT = ROOT / ".agents/skills/kavi-translate/scripts/kavi_agent.py"
LOG_STEP = ROOT / ".claude/skills/kavi-calibrate-text/scripts/log_step.py"
BRIEF_PATH = ROOT / ".agents/skills/kavi-translate/references/model-call.md"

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


if (EXCHANGE_DIR / "DONE").exists():
    log("cps-sections-1-21: already DONE")
else:
    extra_flags: list[str] = []
    if EXCHANGE_DIR.exists() and any(EXCHANGE_DIR.iterdir()):
        ts = time.strftime("%Y%m%d-%H%M%S")
        backup = OUT_ROOT / f"exchange-prev-{ts}"
        EXCHANGE_DIR.rename(backup)
        log(f"cps-sections-1-21: moved previous incomplete exchange to {backup.name}")
        if RUN_DIR.exists() and any(RUN_DIR.iterdir()):
            run_backup = OUT_ROOT / f"run-prev-{ts}"
            RUN_DIR.rename(run_backup)
            log(f"cps-sections-1-21: moved previous incomplete run to {run_backup.name}")
            saved_s1 = run_backup / "stage1.txt"
            saved_s2 = run_backup / "stage2.json"
            if saved_s1.exists() and saved_s1.stat().st_size > 0:
                extra_flags.extend(["--stage1-from", str(saved_s1)])
                log(f"cps-sections-1-21: resuming with --stage1-from {saved_s1.name}")
            if saved_s2.exists() and saved_s2.stat().st_size > 0:
                extra_flags.extend(["--stage2-from", str(saved_s2)])
                log(f"cps-sections-1-21: resuming with --stage2-from {saved_s2.name}")

    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    phase("Catuṣpariṣatsūtra Sections 1–21 (kavi-translate with Gemini Neon)")

    driver_cmd = [
        "uv", "run", "python", str(LOG_STEP), str(TIMING_LOG),
        "--step", "kavi with Gemini Neon as the model: Catuṣpariṣatsūtra Sections 1-21",
        "--stage", "0", "--kind", "kavi", "--model", "agent-neon",
        "--output", str(RUN_DIR), "--",
        "uv", "run", "python", str(KAVI_AGENT), "run", str(INPUT_FILE),
        "--lang", "sa", "--agent-name", "neon",
        "--exchange", str(EXCHANGE_DIR),
        "--keep", str(RUN_DIR),
        "-o", str(RUN_DIR / "out.md"),
        *extra_flags,
    ]
    driver = subprocess.Popen(driver_cmd, cwd=str(ROOT))
    log(f"Started kavi_agent driver pid={driver.pid}")

    last_n = 0
    try:
        while True:
            proc = await asyncio.create_subprocess_exec(
                "uv", "run", "python", str(KAVI_AGENT), "next", str(EXCHANGE_DIR),
                "--after", str(last_n), "--timeout", "120",
                cwd=str(ROOT),
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )
            out_b, err_b = await proc.communicate()
            out = out_b.decode("utf-8", errors="replace").strip()

            if out.startswith("DONE"):
                log(f"cps-sections-1-21: {out}")
                driver.wait(timeout=60)
                break

            if out.startswith("FAILED") or proc.returncode == 1:
                log(f"cps-sections-1-21: FAILED -> {out}")
                driver.wait(timeout=60)
                raise RuntimeError(f"cps-sections-1-21 failed: {out}")

            if out.startswith("WAITING") or proc.returncode == 2:
                if driver.poll() is not None and not (EXCHANGE_DIR / "DONE").exists():
                    raise RuntimeError(f"driver exited unexpectedly with code {driver.returncode}")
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

            log(f"cps: dispatching call {n:03d} ({stage})")
            t0 = time.monotonic()
            res = await agent(
                brief,
                schema={"type": "string"},
                role=f"cps call {n:03d} ({stage})",
                type_name="kavi-model",
                model="inherit",
            )
            dur_ms = round((time.monotonic() - t0) * 1000)
            log(f"cps: call {n:03d} ({stage}) done in {dur_ms / 1000:.1f}s -> {res[:120]}")

            subprocess.run(
                [
                    "uv", "run", "python", str(LOG_STEP), str(TIMING_LOG),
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
            (EXCHANGE_DIR / "ABORT").write_text("aborted by workflow error\n", encoding="utf-8")
            try:
                driver.wait(timeout=15)
            except Exception:
                driver.terminate()
        raise

print("cps-sections-1-21 completed successfully.")
