import asyncio
import json
import re
import subprocess
import time
from pathlib import Path

ROOT = Path(WORKSPACES[0])
OUT_ROOT = ROOT / "docs/eval/Mahāvadānasūtra-neon/2026-12-14"
MANIFEST_PATH = OUT_ROOT / "manifest.json"
KAVI_AGENT = ROOT / ".agents/skills/kavi-translate/scripts/kavi_agent.py"
LOG_STEP = ROOT / ".claude/skills/kavi-calibrate-text/scripts/log_step.py"
BRIEF_PATH = ROOT / ".agents/skills/kavi-translate/references/model-call.md"

sec_id = args["section_id"]
manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
sec = next(s for s in manifest["sections"] if s["id"] == sec_id)

run_root = ROOT / sec["run_dir"]
exchange_dir = run_root / "exchange"
run_dir = run_root / "run"
timing_log = run_root / "timing.jsonl"
input_file = ROOT / sec["input"]

brief_raw = BRIEF_PATH.read_text(encoding="utf-8")
brief_template = brief_raw.split("\n---\n", 1)[1].strip()


def extract_prompt_body(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    m = re.search(r"^={20,}\s*$", text, re.M)
    return text[m.end():].strip() if m else text.strip()


def load_saved_replies(root: Path) -> dict[str, str]:
    saved: dict[str, str] = {}
    for prev in sorted(root.glob("exchange-prev-*")):
        for p_file in sorted(prev.glob("*.prompt.md")):
            r_file = prev / p_file.name.replace(".prompt.md", ".reply.txt")
            if r_file.exists() and r_file.stat().st_size > 0:
                saved[extract_prompt_body(p_file)] = r_file.read_text(encoding="utf-8")
    return saved


def stage_num(stage_label: str) -> str:
    if stage_label.startswith("stage1"):
        return "1"
    if stage_label.startswith("stage2"):
        return "2"
    if stage_label.startswith("stage3"):
        return "3"
    return "0"


def update_manifest(status: str, extra: dict | None = None) -> None:
    m = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    for s in m["sections"]:
        if s["id"] == sec_id:
            s["status"] = status
            if extra:
                s.update(extra)
    MANIFEST_PATH.write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if (exchange_dir / "DONE").exists():
    log(f"{sec_id}: already DONE")
    update_manifest("done")
else:
    extra_flags: list[str] = []
    if exchange_dir.exists() and any(exchange_dir.iterdir()):
        ts = time.strftime("%Y%m%d-%H%M%S")
        backup = run_root / f"exchange-prev-{ts}"
        exchange_dir.rename(backup)
        log(f"{sec_id}: moved previous incomplete exchange to {backup.name}")
        if run_dir.exists() and any(run_dir.iterdir()):
            run_backup = run_root / f"run-prev-{ts}"
            run_dir.rename(run_backup)
            log(f"{sec_id}: moved previous incomplete run to {run_backup.name}")
            saved_s1 = run_backup / "stage1.txt"
            saved_s2 = run_backup / "stage2.json"
            if saved_s1.exists() and saved_s1.stat().st_size > 0:
                extra_flags.extend(["--stage1-from", str(saved_s1)])
                log(f"{sec_id}: resuming with --stage1-from {saved_s1.name}")
            if saved_s2.exists() and saved_s2.stat().st_size > 0:
                extra_flags.extend(["--stage2-from", str(saved_s2)])
                log(f"{sec_id}: resuming with --stage2-from {saved_s2.name}")

    run_root.mkdir(parents=True, exist_ok=True)
    saved_replies = load_saved_replies(run_root)
    if saved_replies:
        log(f"{sec_id}: loaded {len(saved_replies)} exact saved replies from previous interrupted runs")
    update_manifest("in_progress")
    phase(f"Mahāvadānasūtra {sec_id}: {sec['title']} ({sec['words']} words)")

    driver_cmd = [
        "uv", "run", "python", str(LOG_STEP), str(timing_log),
        "--step", f"kavi with Gemini Neon as the model: Mahāvadānasūtra {sec_id}",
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
    log(f"Started kavi_agent driver pid={driver.pid} for {sec_id}")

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
                log(f"{sec_id}: {out}")
                driver.wait(timeout=60)
                info = {}
                try:
                    info = json.loads((exchange_dir / "DONE").read_text(encoding="utf-8"))
                except Exception:
                    pass
                update_manifest("done", {"calls": info.get("calls"), "seconds": info.get("seconds")})
                break

            if out.startswith("FAILED") or proc.returncode == 1:
                log(f"{sec_id}: FAILED -> {out}")
                driver.wait(timeout=60)
                update_manifest("failed", {"error": out})
                raise RuntimeError(f"{sec_id} failed: {out}")

            if out.startswith("WAITING") or proc.returncode == 2:
                if driver.poll() is not None and not (exchange_dir / "DONE").exists():
                    raise RuntimeError(f"{sec_id} driver exited unexpectedly with code {driver.returncode}")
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

            prompt_body = extract_prompt_body(Path(prompt_path))
            if not m_refused and prompt_body in saved_replies:
                Path(reply_path).write_text(saved_replies[prompt_body], encoding="utf-8")
                log(f"{sec_id}: replayed exact saved reply for call {n:03d} ({stage})")
                last_n = n
                continue

            brief = brief_template.replace("{PROMPT}", prompt_path).replace("{REPLY}", reply_path)
            if m_refused:
                brief += f"\n\nYour previous answer to this call was refused: {m_refused.group(1).strip()}\nMend that and write the answer file again, complete."

            log(f"{sec_id}: dispatching call {n:03d} ({stage})")
            t0 = time.monotonic()
            res = await agent(
                brief,
                schema={"type": "string"},
                role=f"mvs {sec_id} call {n:03d} ({stage})",
                type_name="kavi-model",
                model="inherit",
            )
            dur_ms = round((time.monotonic() - t0) * 1000)
            log(f"{sec_id}: call {n:03d} ({stage}) done in {dur_ms / 1000:.1f}s -> {res[:120]}")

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

print(f"Mahāvadānasūtra {sec_id} completed successfully.")
