"""Command line interface.

    kavi translate text.md -o text.en.md        # the whole pipeline: a free translation, the analysis, the final English
    kavi translate --text "Namo tassa …"         # translate a string
    kavi translate text.md --interlinear -o t.md  # -o writes the four-line interlinear page (the plain English is the default page)
    kavi translate text.md --until 1 --keep run/  # stop after a stage; keep every stage's output in run/
    kavi prompt --stage 1 text.md                # the exact prompt a stage would send (what a reference-making subagent is given)
    echo "…" | kavi translate                    # or stdin
    kavi analyse "Ekaṃ samayaṃ bhagavā …"        # the DPD word-by-word table only
    kavi setup                                   # download the dictionaries and the model
    kavi doctor                                  # check data files and models
    kavi app                                     # the Streamlit interface
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from . import __version__
from .config import DEFAULT_MODEL, IT_HF, IT_MLX, MODELS_DIR, TRANSLATE_HF, TRANSLATE_MLX, Settings


def _think(value: str) -> bool | str:
    """A thinking setting: on or off, or the level name the model knows (qwen3.8: low, medium, xhigh)."""
    v = value.strip().lower()
    if v in ("on", "true", "yes", "1"):
        return True
    if v in ("off", "false", "no", "0", "none"):
        return False
    return v


def _settings(args) -> Settings:
    s = Settings()
    if getattr(args, "data_dir", None):
        s.data_dir = Path(args.data_dir).expanduser()
    if getattr(args, "model", None):                            # the model of every stage, unless a stage names its own below
        s.model = s.model1 = s.model2 = s.model3 = args.model
    for n in (1, 2, 3):
        if getattr(args, f"model{n}", None):
            setattr(s, f"model{n}", getattr(args, f"model{n}"))
    if getattr(args, "think", None) is not None:                # thinking for every stage, then for one
        s.think1 = s.think2 = s.think3 = _think(args.think)
    for n in (1, 2, 3):
        if getattr(args, f"think{n}", None) is not None:
            setattr(s, f"think{n}", _think(getattr(args, f"think{n}")))
    for name in ("context_tokens", "max_output_tokens", "thinking_headroom", "stage3_passes"):
        if getattr(args, name, None) is not None:
            setattr(s, name, getattr(args, name))
    if getattr(args, "plain_terms", False):
        s.plain_terms = True
    if getattr(args, "stage3_align", False):
        s.stage3_align = True
    if getattr(args, "greedy_thinking", False):
        s.thinking_sampling = False
    if getattr(args, "seed", None) is not None:
        s.seed = args.seed
    if getattr(args, "parse_policy", None):
        s.parse_policy = args.parse_policy
    if getattr(args, "no_compound_check", False):
        s.compound_check = False
    if getattr(args, "stage1_off", None):
        from .stage1 import SECTIONS
        names = tuple(n.strip() for n in args.stage1_off.split(",") if n.strip())
        unknown = [n for n in names if n not in SECTIONS]
        if unknown:
            sys.exit(f"unknown Stage 1 section(s): {', '.join(unknown)}; the sections are {', '.join(SECTIONS)}")
        s.stage1_off = names
    if getattr(args, "lang", None):
        s.use_language(args.lang)
    if getattr(args, "glossary", None):
        s.glossary = None if args.glossary.lower() == "none" else Path(args.glossary).expanduser()
    s.name_models()
    return s


def _dpd(s: Settings):
    """The lexicon of the language: the DPD for Pāli, vidyut and the Cologne dictionaries for Sanskrit."""
    from .language import set_language
    if s.lang == "sa":
        from .sanskrit import SanskritLexicon
        lexicon = SanskritLexicon(s.data_dir)
    else:
        from .dpd import DPD
        lexicon = DPD(s.dpd_db, s.decon_db, s.decon_json, cache_kb=s.sqlite_cache_kb)
    set_language(lexicon)                          # analyse and eval read the language record too, not only translate
    return lexicon


def _read_input(args) -> tuple[str, str | None]:
    """(text, source name)."""
    if args.text:
        return args.text, None
    if args.paths:
        p = Path(args.paths[0])
        return p.read_text(encoding="utf-8"), str(p)
    if not sys.stdin.isatty():
        return sys.stdin.read(), None
    sys.exit("nothing to translate: give a file, --text, or pipe text on stdin")


# --------------------------------------------------------------------------------------


def _keep_folder(s: Settings, arg: str | None, name: str | None, rel: Path | None, many: bool) -> Path:
    """Where a run keeps its files: the folder given (a sub-folder for each of several inputs, keeping the input's own sub-folders), else
    ``~/.cache/kavi/runs/<time>-<name>/``. Every run keeps them; there is no flag to turn that off."""
    if arg:
        folder = Path(arg).expanduser()
        return folder / rel.with_suffix("") if many and rel else folder
    import time
    stem = Path(name).stem if name else "text"
    return s.cache_dir / "runs" / f"{time.strftime('%Y%m%d-%H%M%S')}-{stem}"


def _recorded(args) -> dict[int, Path | None]:
    """The recorded stage files given (``--stage1-from`` and the others), checked to exist."""
    out: dict[int, Path | None] = {}
    for n in (1, 2, 3):
        raw = getattr(args, f"stage{n}_from", None)
        out[n] = Path(raw).expanduser() if raw else None
        if out[n] and not out[n].is_file():
            sys.exit(f"--stage{n}-from: no such file: {raw}")
    return out


def cmd_translate(args) -> int:
    from .models import ModelPool
    from .pipeline import Translator
    from .runlog import RunLog

    s = _settings(args)
    recorded = _recorded(args)
    running = {1: (1,), 2: (2,), 3: (1, 2, 3)}[args.until]            # the stages this run reaches; a stage read from its file needs no model
    problems = s.check(stages=tuple(n for n in running if not recorded[n]))
    if problems:
        for p in problems:
            sys.stderr.write(f"! {p}\n")
        if any("(optional" not in p for p in problems):      # only the deconstructor may be missing
            return 1
    dpd = _dpd(s)
    tr = Translator(s, dpd, ModelPool.for_settings(s), use_cache=not args.no_cache)
    inputs: list[tuple[str, str | None, Path | None]] = []   # text, source name, path below the directory given
    if args.paths and len(args.paths) > 1 or (args.paths and Path(args.paths[0]).is_dir()):
        for raw in args.paths:
            p = Path(raw)
            files = sorted(p.rglob("*.md")) + sorted(p.rglob("*.txt")) if p.is_dir() else [p]
            inputs += [(f.read_text(encoding="utf-8"), str(f), f.relative_to(p) if p.is_dir() else Path(f.name)) for f in files]
    else:
        text, name = _read_input(args)
        inputs = [(text, name, Path(Path(name).name) if name else None)]
    many = len(inputs) > 1
    if many and any(recorded.values()):
        sys.exit("--stage1-from, --stage2-from and --stage3-from take the recorded stages of one text, not of several")

    def target(arg: str, rel: Path | None, default: str, rename=lambda r: r) -> Path:
        """Where an output goes: the file named, or below the directory named for several inputs, keeping each
        input's sub-folder so that two files of one name do not overwrite each other."""
        out = Path(arg)
        if out.is_dir() or many:
            out = out / (rename(rel) if rel else default)
        out.parent.mkdir(parents=True, exist_ok=True)
        return out

    segments = None
    if getattr(args, "segments", None):
        from .interlinear import load_segments
        segments = []
        for raw in args.segments:
            segments.extend(load_segments(Path(raw)))
    for text, name, rel in inputs:
        if name:
            sys.stderr.write(f"== {name}\n")
        keep = _keep_folder(s, args.keep, name, rel, many)
        tr.runlog = RunLog(keep)
        result = tr.translate_markdown(text, segments=segments, interlinear=bool(args.interlinear), until=args.until,
                                       stage1_from=recorded[1], stage2_from=recorded[2], stage3_from=recorded[3],
                                       refine=not args.no_refine)
        if args.out:
            out = target(args.out, rel, "translation.md", lambda r: r.with_name(r.stem + ".en" + r.suffix))
            out.write_text(result.markdown, encoding="utf-8")
            sys.stderr.write(f"   -> {out}\n")
        else:
            print(result.markdown)
        if args.first_pass_out and result.first_pass_en:
            out = target(args.first_pass_out, rel, "stage1.md", lambda r: r.with_name(r.stem + ".stage1.md"))
            out.write_text(result.first_pass_en, encoding="utf-8")
            sys.stderr.write(f"   Stage 1 page -> {out}\n")
        if args.en_out and result.en_markdown:
            out = target(args.en_out, rel, "translation.en.md")
            out.write_text(result.en_markdown, encoding="utf-8")
            sys.stderr.write(f"   plain English -> {out}\n")
        for arg, text_of, label in ((args.table, result.table, "word analysis"), (args.report, result.report, "run report")):
            if not arg:
                continue
            side = Path(arg)
            if many and rel:                           # one file per input, not the last input's alone
                side = side.with_name(f"{side.stem}.{'.'.join(rel.with_suffix('').parts)}{side.suffix}")
            side.parent.mkdir(parents=True, exist_ok=True)
            side.write_text(text_of(), encoding="utf-8")
            sys.stderr.write(f"   {label} -> {side}\n")
        sys.stderr.write(f"   {len(result.units)} segments, {result.model_calls} model calls, {result.seconds:.0f}s; the run's files: {keep}\n")
    return 0


def cmd_prompt(args) -> int:
    """Print the exact prompt a stage would send for a text, built by the code that sends it. A subagent that makes a reference is given
    this as its whole task, so it has the context the model has (plan 2.7). No model is run."""
    from .models import ModelPool
    from .pipeline import Translator
    from . import ollama

    s = _settings(args)
    problems = s.check(models=False)                           # the data, not a model: none is run
    if problems:
        for p in problems:
            sys.stderr.write(f"! {p}\n")
        if any("(optional" not in p for p in problems):
            return 1
    recorded = _recorded(args)
    if not s.context_tokens:                                   # plan the passes for the window a run would ask the model for
        model = s.model_for(args.stage)
        window = ollama.context_length(model) if ollama.is_ollama(model) else None
        if window:
            s.context_tokens = window
        else:
            sys.stderr.write(f"! the context window of {model} is unknown (no Ollama server answered); planning for 262,144 tokens\n")
    text, name = _read_input(args)
    tr = Translator(s, _dpd(s), ModelPool.for_settings(s), use_cache=False)
    try:
        shown, passes = tr.stage_prompts(text, args.stage, segments=None, stage1_from=recorded[1], stage2_from=recorded[2],
                                         stage3_baselines=getattr(args, "stage3_baselines", None))
    except ValueError as e:
        sys.exit(str(e))
    if args.json:
        output = json.dumps(shown, ensure_ascii=False, indent=1)
    else:
        parts = []
        calls = []
        if args.stage == 3:                                         # the alignment call is asked only of sentences that have their words of the translation
            calls = (["the copy call (the free translation's own words for each sentence)"]
                     + (["the alignment call (the words of the analysis with no English in the sentence)"] if len(shown) > 2 else [])
                     + ["the edit call (first pass" + ("; a run adds a problem line for each word the alignment call finds with no English)" if len(shown) > 2 else ")")])
        for k, messages in enumerate(shown, 1):
            body = "\n\n".join(m["content"] for m in messages)         # the system message, then the user's: one task for a subagent
            if calls:
                parts.append(f"=== {calls[k - 1]} ===\n\n{body}")
            else:
                parts.append(f"=== pass {k} of {passes} ===\n\n{body}" if passes > 1 else body)
        output = "\n\n".join(parts)
    if args.out:
        Path(args.out).expanduser().parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).expanduser().write_text(output + "\n", encoding="utf-8")
        sys.stderr.write(f"   Stage {args.stage} prompt -> {args.out}\n")
    else:
        print(output)
    if passes > 1:
        shown_of = {1: "pass 1 only; a later pass is given the earlier passes' replies", 2: f"all {passes} passes", 3: "the copy call and the first edit pass"}[args.stage]
        sys.stderr.write(f"   the text does not fit one pass: the planner cuts it into {passes}; shown: {shown_of}\n")
    return 0


def cmd_analyse(args) -> int:
    from .dpd import analyse_text, analysis_table, reference_pairs, special_words

    s = _settings(args)
    text = Path(args.file).read_text(encoding="utf-8") if args.file else " ".join(args.words)
    if not text.strip() and not sys.stdin.isatty():
        text = sys.stdin.read()
    dpd = _dpd(s)
    analyses = analyse_text(dpd, text)
    if args.json:
        print(json.dumps([_analysis_json(a) for a in analyses], ensure_ascii=False, indent=1))
    elif args.pairs:
        for src, gloss in reference_pairs(analyses):
            print(f"{src} Means in English: {gloss}")
    else:
        print(analysis_table(analyses, max_hw=6 if args.full else 3))
        sp = special_words(analyses)
        notes = [f"{k}: " + ", ".join(f"{w} ({g})" if g != w else w for w, g in v) for k, v in sp.items() if v]
        if notes:
            print("\n" + "\n".join(notes))
    missing = [a.surface for a in analyses if not a.found]
    sys.stderr.write(f"{len(analyses)} distinct words, {len(missing)} not in DPD" + (": " + ", ".join(missing) if missing else "") + "\n")
    return 0


def _analysis_json(a) -> dict:
    return {
        "word": a.surface, "key": a.key, "found": a.found,
        "headwords": [{"lemma": h.lemma, "pos": h.pos, "analysis": h.analysis, "meaning": h.gloss, "kind": h.kind}
                      for h in a.headwords],
        "splits": [{"parts": s.parts, "source": s.source,
                    "glosses": [[{"lemma": h.lemma, "analysis": h.analysis, "meaning": h.gloss} for h in p.headwords[:2]]
                                for p in s.analyses]} for s in a.splits],
    }


DPD_RELEASE_URL = "https://github.com/digitalpalidictionary/dpd-db/releases/latest/download/dpd.db.tar.xz"
DECONSTRUCTOR_URL = "https://raw.githubusercontent.com/digitalpalidictionary/deconstructor_output/main/deconstructor_output.json.tar.gz"


def _download_file(url: str, dest: Path) -> None:
    """Download a file with user-agent and progress output."""
    import urllib.request
    req = urllib.request.Request(url, headers={"User-Agent": "kavi"})
    with urllib.request.urlopen(req) as resp, open(dest, "wb") as f:
        total = int(resp.headers.get("Content-Length", 0))
        done = 0
        chunk_size = 1024 * 1024
        while True:
            chunk = resp.read(chunk_size)
            if not chunk:
                break
            f.write(chunk)
            done += len(chunk)
            if total:
                percent = done * 100 // total
                print(f"\r  {done // (1024 * 1024)} / {total // (1024 * 1024)} MB ({percent}%)", end="", flush=True)
            else:
                print(f"\r  {done // (1024 * 1024)} MB", end="", flush=True)
        print()


def _extract_tar(archive: Path, dest_dir: Path) -> None:
    import tarfile
    mode = "r:xz" if archive.name.endswith(".xz") else "r:gz" if archive.name.endswith(".gz") else "r:*"
    with tarfile.open(archive, mode) as tar:
        if hasattr(tarfile, "data_filter"):
            tar.extractall(dest_dir, filter="data")
        else:
            tar.extractall(dest_dir)


def cmd_setup_dpd(args) -> int:
    """Download the latest Digital Pāḷi Dictionary (dpd.db) and deconstructor files from GitHub."""
    s = _settings(args)
    data = s.data_dir
    data.mkdir(parents=True, exist_ok=True)
    force = getattr(args, "force", False)

    db_dest = data / "dpd.db"
    if db_dest.exists() and not force:
        print(f"dpd.db present at {db_dest}")
    else:
        print(f"downloading latest dpd.db from {DPD_RELEASE_URL} …")
        archive = data / "dpd.db.tar.xz"
        try:
            _download_file(DPD_RELEASE_URL, archive)
            print(f"extracting {archive.name} …")
            _extract_tar(archive, data)
            print(f"dpd.db ready at {db_dest}")
        finally:
            if archive.exists() and not getattr(args, "keep_source", False):
                archive.unlink(missing_ok=True)

    decon_json = data / "deconstructor_output.json"
    decon_db = data / "deconstructor.sqlite"
    if (decon_db.exists() or decon_json.exists()) and not force:
        print(f"deconstructor present at {decon_db if decon_db.exists() else decon_json}")
    else:
        print(f"downloading deconstructor from {DECONSTRUCTOR_URL} …")
        archive = data / "deconstructor_output.json.tar.gz"
        try:
            _download_file(DECONSTRUCTOR_URL, archive)
            print(f"extracting {archive.name} …")
            _extract_tar(archive, data)
            print(f"deconstructor ready at {decon_json}")
        finally:
            if archive.exists() and not getattr(args, "keep_source", False):
                archive.unlink(missing_ok=True)

    if decon_json.exists() and (not decon_db.exists() or force):
        from .dpd import DPD
        decon_db.unlink(missing_ok=True)               # an existing index is opened as it is, never rebuilt
        print("indexing deconstructor into SQLite …")
        con = DPD._open_decon(decon_db, decon_json)
        if con:
            con.close()
        print(f"indexed {decon_db}")

    print("DPD setup complete.")
    return 0


def cmd_setup_sanskrit(args) -> int:
    """Download vidyut's linguistic data (81 MB, MIT) and the Cologne digitisations of Edgerton's Buddhist Hybrid
    Sanskrit Dictionary, Monier-Williams and Apte (CC BY-NC-SA 3.0), and build data/sanskrit.sqlite."""
    import urllib.request
    from . import cologne
    s = _settings(args)
    data = s.data_dir
    data.mkdir(parents=True, exist_ok=True)
    vdir = s.vidyut_dir
    force = getattr(args, "force", False)

    if s.sanskrit_db.exists() and (vdir / "kosha").exists() and not force:
        print(f"Sanskrit data present at {vdir} and {s.sanskrit_db}")
        return 0

    if (vdir / "kosha").exists() and not force:
        print(f"vidyut data present at {vdir}")
    else:
        import vidyut
        print(f"downloading vidyut's data to {vdir} …")
        vidyut.download_data(str(vdir))
    cdir = data / "cologne"
    cdir.mkdir(exist_ok=True)
    for d in cologne.SOURCES:
        dest = cdir / f"{d}.txt"
        if dest.exists() and not force:
            print(f"{dest.name} present")
            continue
        url = cologne.RAW.format(d=d)
        print(f"downloading {url} …")
        urllib.request.urlretrieve(url, dest)
    print("building sanskrit.sqlite …")
    out = cologne.build(data, progress=print)
    print(f"done: {out}")
    return 0


def cmd_setup_models(args) -> int:
    """Fetch the model: `ollama pull` for an Ollama name (the default), a Hugging Face snapshot for an MLX one."""
    s = _settings(args)
    if getattr(args, "mitra", False) or getattr(args, "translate_only", False) or getattr(args, "review_only", False):
        from huggingface_hub import snapshot_download

        MODELS_DIR.mkdir(parents=True, exist_ok=True)
        jobs = []
        if not args.review_only:
            jobs.append((TRANSLATE_HF, MODELS_DIR / "mitra-src", MODELS_DIR / TRANSLATE_MLX))
        if not args.translate_only:
            jobs.append((IT_HF, MODELS_DIR / "mitra-it-src", MODELS_DIR / IT_MLX))
        for repo, src, dest in jobs:
            if args.bits:
                dest = dest.with_name(dest.name.replace("bf16", f"{args.bits}bit"))
            if dest.exists() and not args.force:
                print(f"{dest} exists, skipping (use --force to rebuild)")
                continue
            print(f"downloading {repo} -> {src}")
            snapshot_download(repo, local_dir=str(src), max_workers=8)
            cfg = src / "config.json"
            c = json.loads(cfg.read_text())
            if c.get("model_type") == "qwen3_5_text":
                c["model_type"] = "qwen3_5"
                cfg.write_text(json.dumps(c, indent=2))
                print("  patched model_type -> qwen3_5")
            cmd = [sys.executable, "-m", "mlx_lm", "convert", "--hf-path", str(src), "--mlx-path", str(dest)]
            if args.bits:
                cmd += ["-q", "--q-bits", str(args.bits), "--q-group-size", "64"]
            else:
                cmd += ["--dtype", "bfloat16"]
            print("  " + " ".join(cmd))
            subprocess.run(cmd, check=True)
            if not args.keep_source:
                import shutil
                shutil.rmtree(src, ignore_errors=True)
            print(f"  -> {dest}")
        return 0

    from .config import MLX_MODEL_BASE
    from .ollama import is_ollama, model_name
    model_id = getattr(args, "model", None)
    if not model_id:
        bits = getattr(args, "bits", 0)
        model_id = f"{MLX_MODEL_BASE}-{bits}bit" if bits in (4, 8) else s.model   # --bits asks for an MLX checkpoint

    if is_ollama(model_id):
        print(f"pulling {model_name(model_id)} with Ollama …")
        try:
            return subprocess.run(["ollama", "pull", model_name(model_id)]).returncode
        except FileNotFoundError:
            sys.stderr.write("! the `ollama` command was not found — install Ollama from https://ollama.com\n")
            return 1

    print(f"fetching the MLX model {model_id} from Hugging Face …")
    from huggingface_hub import snapshot_download
    snapshot_download(model_id, max_workers=8)
    print(f"model ready: {model_id}")
    return 0


def cmd_setup(args) -> int:
    """Set up language data and models. By default sets up everything (DPD, Sanskrit, models)."""
    do_dpd = getattr(args, "dpd", False)
    do_sa = getattr(args, "sanskrit", False)
    do_models = (
        getattr(args, "models", False)
        or getattr(args, "translate_only", False)
        or getattr(args, "review_only", False)
    )

    # If no specific component was selected, or --all was specified, include everything
    if not (do_dpd or do_sa or do_models) or getattr(args, "all", False):
        do_dpd = True
        do_sa = True
        do_models = True

    if do_dpd:
        ret = cmd_setup_dpd(args)
        if ret != 0:
            return ret

    if do_sa:
        ret = cmd_setup_sanskrit(args)
        if ret != 0:
            return ret

    if do_models:
        ret = cmd_setup_models(args)
        if ret != 0:
            return ret

    return 0


def cmd_doctor(args) -> int:
    s = _settings(args)
    print(f"kavi {__version__}")
    print(f"data dir        : {s.data_dir}")

    langs = [args.lang] if getattr(args, "lang", None) else ["pi", "sa"]
    problems = []

    if "pi" in langs:
        print("\nPāli (DPD):")
        dpd_ok = s.dpd_db.exists()
        decon_ok = s.decon_db.exists() or s.decon_json.exists()
        print(f"  dpd.db          : {s.dpd_db} {'OK' if dpd_ok else 'MISSING (kavi setup --dpd)'}")
        print(f"  deconstructor   : {s.decon_db if s.decon_db.exists() else s.decon_json} "
              f"{'OK' if decon_ok else 'MISSING (kavi setup --dpd)'}")
        if not dpd_ok:
            problems.append(f"dpd.db not found at {s.dpd_db} — run `kavi setup --dpd`")
        if not decon_ok:
            problems.append(f"deconstructor not found in {s.data_dir} — run `kavi setup --dpd`")
        if dpd_ok:
            try:
                from .dpd import DPD
                dpd = DPD(s.dpd_db, s.decon_db, s.decon_json)
                print(f"  lexicon         : {dpd.version}")
                sample = "bhikkhave"
                a = dpd.analyse(sample)
                lemma = a.headwords[0].lemma if a.headwords else "?"
                analysis = a.headwords[0].analysis if a.headwords else ""
                print(f"  sample lookup   : {sample} -> {lemma}: {analysis}")
            except Exception as e:
                problems.append(f"dpd lookup error: {e}")

    if "sa" in langs:
        print("\nSanskrit (vidyut + Cologne dictionaries):")
        vidyut_ok = (s.vidyut_dir / "kosha").exists()
        sa_ok = s.sanskrit_db.exists()
        print(f"  vidyut data     : {s.vidyut_dir} {'OK' if vidyut_ok else 'MISSING (kavi setup --sanskrit)'}")
        print(f"  sanskrit.sqlite : {s.sanskrit_db} {'OK' if sa_ok else 'MISSING (kavi setup --sanskrit)'}")
        if not vidyut_ok:
            problems.append(f"vidyut data not found at {s.vidyut_dir} — run `kavi setup --sanskrit`")
        if not sa_ok:
            problems.append(f"sanskrit.sqlite not found at {s.sanskrit_db} — run `kavi setup --sanskrit`")
        if vidyut_ok and sa_ok:
            try:
                from .sanskrit import SanskritLexicon
                sa_lex = SanskritLexicon(s.data_dir)
                sample = "bodhisattvaḥ"
                a = sa_lex.analyse(sample)
                lemma = a.headwords[0].lemma if a.headwords else "?"
                analysis = a.headwords[0].analysis if a.headwords else ""
                print(f"  sample lookup   : {sample} -> {lemma}: {analysis}")
            except Exception as e:
                problems.append(f"sanskrit lookup error: {e}")

    print("\nModels (one per stage; a model named once is loaded once):")
    from .config import model_problem
    from .ollama import context_length, host as ollama_host, is_ollama
    reported: set[str] = set()
    for n in (1, 2, 3):
        path = s.model_for(n)
        why = model_problem(path)
        served = f"Ollama at {ollama_host()}" if is_ollama(path) else "MLX"
        window = context_length(path) if is_ollama(path) and not why else None
        facts = f"{served}, thinking {s.think_for(n)}" + (f", context {window:,} tokens" if window else "")
        print(f"  stage {n}         : {path} ({facts}) {'OK' if not why else 'MISSING'}")
        if why and path not in reported:
            problems.append(f"stage {n} model: {why}")
        reported.add(path)

    from .config import system_ram_gb, memory_tier
    ram_gb = system_ram_gb()
    tier = memory_tier()
    print(f"\nHardware & Memory:")
    print(f"  system RAM      : {ram_gb} GB unified memory (Tier: {tier})")
    print(f"  sqlite cache    : {s.sqlite_cache_kb // 1024} MB")
    print()
    if problems:
        print("\n".join("! " + p for p in problems))
    else:
        print("all good")
    return 1 if problems else 0


def cmd_eval(args) -> int:
    """Score a translation against a reference translation (chrF, word F1, convention findings)."""
    from .evaluate import evaluate

    s = _settings(args)
    cand = Path(args.candidate).read_text(encoding="utf-8")
    ref = Path(args.reference).read_text(encoding="utf-8")
    src = Path(args.source).read_text(encoding="utf-8") if args.source else None
    dpd = _dpd(s) if src else None
    score = evaluate(cand, ref, src, dpd, s.glossary_map if src else None, s.glossary_alternatives if src else None)
    print(score.table())
    return 0


def cmd_app(args) -> int:
    app = Path(__file__).with_name("app.py")
    return subprocess.call([sys.executable, "-m", "streamlit", "run", str(app)] + (args.streamlit_args or []))


# --------------------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="kavi", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--version", action="version", version=f"kavi {__version__}")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def common(p):
        p.add_argument("--data-dir", help="folder holding dpd.db and deconstructor files (default: ./data)")
        p.add_argument("--lang", choices=["pi", "sa"], help="the source language: pi Pāli (default), sa Sanskrit or Buddhist Hybrid Sanskrit")

    def model_flags(p):
        p.add_argument("--model", help=f"the model of every stage: an Ollama name (default {DEFAULT_MODEL}), a local MLX folder or a Hugging Face MLX repo")
        for n in (1, 2, 3):
            p.add_argument(f"--model{n}", help=f"the model of Stage {n} (default: --model)")

    t = sub.add_parser("translate", help="translate Markdown or plain text: Stage 1 a free translation of the whole text, Stage 2 the analysis, Stage 3 the final English")
    common(t)
    t.add_argument("paths", nargs="*", help="input file(s) or directory")
    t.add_argument("--text", help="translate this string instead of a file")
    t.add_argument("-o", "--out", help="output file (or directory for several inputs); default stdout. It gets the plain English, or the interlinear with --interlinear")
    t.add_argument("--interlinear", action="store_true",
                   help="-o writes the interlinear page (for each sentence the source, the analysis in the textbook's symbols, the glosses and the translation) instead of the plain English; "
                        "the pipeline makes the translation through the interlinear either way")
    t.add_argument("--en", "--en-out", dest="en_out", help="also write the plain-English page to this file or directory")
    t.add_argument("--first-pass", dest="first_pass_out", help="also write the Stage 1 page (the free translation of the whole text) to this file or directory")
    t.add_argument("--table", help="also write the DPD word-analysis table (Markdown) here")
    t.add_argument("--report", help="also write the run report (each stage's facts, every unit's analysis, the checker's findings and Stage 3's warnings) here")
    t.add_argument("--segments", nargs="*", help="SuttaCentral segment JSON file(s): the sentences and their numbers follow them")
    t.add_argument("--glossary", help="file of 'term: gloss' lines to keep in the source language with a gloss (default: the built-in doctrinal glossary; 'none' to disable)")
    t.add_argument("--until", type=int, choices=[1, 2, 3], default=3,
                   help="stop after a stage: 1 the free translation, 2 the analysis (lines 2 and 3; it does not depend on Stage 1), 3 everything (default)")
    t.add_argument("--keep", metavar="DIR", help="the folder for the run's files: every stage's output, every pass of Stage 3, every model call with its thinking, the pages, "
                                                 "the report and run.json (default ~/.cache/kavi/runs/<time>-<name>/)")
    t.add_argument("--stage1-from", metavar="FILE", help="use this recorded Stage 1 (the free translation as plain text) instead of running Stage 1")
    t.add_argument("--stage2-from", metavar="FILE", help="use this recorded Stage 2 (stage2.json) instead of running Stage 2")
    t.add_argument("--stage3-from", metavar="FILE", help="use this recorded Stage 3 (numbered lines) instead of running Stage 3: the pages are built from it")
    t.add_argument("--no-refine", action="store_true", help="Stage 3's first edit pass alone, unjudged, without the further passes")
    t.add_argument("--stage3-passes", type=int, help="the backstop on Stage 3's further edit passes (default 3; reported if reached; 0: the first edit pass alone, unjudged)")
    t.add_argument("--stage3-align", action="store_true", help="Stage 3 also asks, word by word, which words of the analysis a sentence has no English for, and shows each as a "
                   "problem to mend (off by default: measured to find them, not yet safe in what it prompts)")
    t.add_argument("--plain-terms", action="store_true", help="no first-use `term` (gloss) wrapping in the English")
    t.add_argument("--stage1-off", metavar="NAMES", help="comma-separated Stage 1 prompt sections to switch off (rules, glossary, names, address, particles, fused, meanings, constructions)")
    model_flags(t)
    t.add_argument("--think", metavar="LEVEL", help="thinking for every stage: on (default), off, or the model's level name (qwen3.8: low, medium, xhigh)")
    for n in (1, 2, 3):
        t.add_argument(f"--think{n}", metavar="LEVEL", help=f"thinking for Stage {n} alone")
    t.add_argument("--greedy-thinking", action="store_true",
                   help="decode a call that thinks greedily too (the default samples it as its model's makers say: greedy decoding makes a thinking model circle through its drafts)")
    t.add_argument("--seed", type=int, help="the sampling seed (default 20261114): the same prompt and seed give the same answer")
    t.add_argument("--parse-policy", choices=["auto", "lexicon", "words", "model"], help="Stage 2: who decides a word's reading (lexicon: the dictionary's first candidate always, the model "
                   "writes the glosses; words: the first candidate unless the model's number names another word; model: the number the model gave; auto, the default: lexicon for Sanskrit, model for Pāḷi)")
    t.add_argument("--no-compound-check", action="store_true", help="Stage 2 (Sanskrit): do not ask again, in a short second call, for the compound words whose gloss shows no word relating their members")
    t.add_argument("--context-tokens", type=int, help="the context window each request asks for (default: the model's own maximum)")
    t.add_argument("--max-output-tokens", type=int, help="a hard cap on one reply (default none: each call asks for its work, its thinking and a margin)")
    t.add_argument("--thinking-headroom", type=int, help="tokens a thinking call may spend thinking, on top of its reply (default 16384)")
    t.add_argument("--no-cache", action="store_true", help="ignore and do not write the translation cache")
    t.set_defaults(func=cmd_translate)

    pr = sub.add_parser("prompt", help="print the exact prompt a stage would send for a text (no model is run)")
    common(pr)
    pr.add_argument("paths", nargs="*", help="the input file")
    pr.add_argument("--text", help="this string instead of a file")
    pr.add_argument("--stage", type=int, choices=[1, 2, 3], required=True, help="the stage whose prompt to print")
    pr.add_argument("--stage1-from", metavar="FILE", help="Stage 3's prompt carries Stage 1's recorded translation")
    pr.add_argument("--stage2-from", metavar="FILE", help="Stage 3's prompt carries Stage 2's recorded analysis (stage2.json)")
    pr.add_argument("--stage3-baselines", metavar="FILE", help="Stage 3's edit prompt shows each sentence's own words of the free translation as a run copied them "
                                                               "(its stage3.baselines.txt); without it the prompt says where they come from")
    pr.add_argument("-o", "--out", help="write the prompt to this file instead of stdout")
    pr.add_argument("--json", action="store_true", help="the messages as JSON (system and user) instead of one text")
    pr.add_argument("--glossary")
    pr.add_argument("--stage1-off", metavar="NAMES", help="Stage 1 sections switched off, as for translate")
    model_flags(pr)
    pr.add_argument("--think", metavar="LEVEL")
    for n in (1, 2, 3):
        pr.add_argument(f"--think{n}", metavar="LEVEL")
    pr.add_argument("--context-tokens", type=int)
    pr.add_argument("--max-output-tokens", type=int)
    pr.add_argument("--thinking-headroom", type=int)
    pr.add_argument("--plain-terms", action="store_true")
    pr.set_defaults(func=cmd_prompt)

    a = sub.add_parser("analyse", aliases=["analyze"], help="DPD word-by-word analysis of a text")
    common(a)
    a.add_argument("words", nargs="*")
    a.add_argument("-f", "--file")
    a.add_argument("--json", action="store_true")
    a.add_argument("--pairs", action="store_true", help="print the reference lines given to the translate model")
    a.add_argument("--full", action="store_true", help="more homonyms per word")
    a.set_defaults(func=cmd_analyse)

    st = sub.add_parser("setup", help="download language data and set up models (all by default)")
    common(st)
    st.add_argument("--model", help=f"model to fetch: an Ollama name (default {DEFAULT_MODEL}) or a Hugging Face MLX repo")
    st.add_argument("--mitra", action="store_true", help="set up legacy MITRA models")
    st.add_argument("--bits", type=int, default=0, choices=[4, 8, 0], help="fetch the MLX Qwen 3.8 27B checkpoint at 8 or 4 bits instead of the Ollama default (with --mitra: the quantisation; 0 = bfloat16)")
    st.add_argument("--translate-only", action="store_true")
    st.add_argument("--review-only", action="store_true")
    st.add_argument("--keep-source", action="store_true", help="keep the downloaded bf16 checkpoint or data archives")
    st.add_argument("--force", action="store_true")
    st.add_argument("--models", action="store_true", help="set up models only")
    st.add_argument("--sanskrit", action="store_true", help="set up Sanskrit data only (vidyut and Cologne dictionaries)")
    st.add_argument("--dpd", "--pali", dest="dpd", action="store_true", help="set up Digital Pāḷi Dictionary data only (dpd.db and deconstructor)")
    st.add_argument("--all", action="store_true", help="set up everything (default)")
    st.set_defaults(func=cmd_setup)

    d = sub.add_parser("doctor", help="check data files and models")
    common(d)
    model_flags(d)
    d.set_defaults(func=cmd_doctor)

    ev = sub.add_parser("eval", help="score a translation against a reference translation")
    common(ev)
    ev.add_argument("candidate", help="the translation to score (Markdown)")
    ev.add_argument("reference", help="the reference translation (Markdown)")
    ev.add_argument("--source", help="the Pāli source: enables the convention and glossary checks")
    ev.add_argument("--glossary")
    ev.set_defaults(func=cmd_eval)

    ap_ = sub.add_parser("app", help="run the Streamlit interface")
    ap_.add_argument("streamlit_args", nargs=argparse.REMAINDER)
    ap_.set_defaults(func=cmd_app)

    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
