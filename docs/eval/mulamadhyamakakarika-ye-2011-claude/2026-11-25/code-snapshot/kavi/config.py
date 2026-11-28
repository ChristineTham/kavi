"""Paths and tunables. Every value can be overridden by an environment variable or a CLI flag."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

from . import ollama

HOME = Path.home()
REPO_ROOT = Path(__file__).resolve().parents[2]
MODELS_DIR = Path(os.environ.get("KAVI_MODELS_DIR", HOME / ".cache" / "mlx-models"))

DEFAULT_MODEL = "qwen3.8:27b-mlx"                 # served by a local Ollama (ollama.py); the author's choice of 2026-11-14 for its
                                                  # speed (docs/eval/Prajñāpāramitāstotra-comparison.md: gemma4:31b-mlx is the
                                                  # most accurate there at twice the time, gemma4:26b-mlx the fastest)
MLX_MODEL_BASE = "mlx-community/Qwen3.8-27B"      # the MLX checkpoints `kavi setup --bits` still fetches
TRANSLATE_HF = "buddhist-nlp/mitra-qwen35-translate"
IT_HF = "buddhist-nlp/mitra-qwen35-it"
TRANSLATE_MLX = "mitra-qwen35-translate-mlx-bf16"
IT_MLX = "mitra-qwen35-it-mlx-bf16"


def system_ram_gb() -> int:
    """Detect total system unified memory in gigabytes (e.g. 32, 64, 128)."""
    try:
        import subprocess
        out = subprocess.check_output(["sysctl", "-n", "hw.memsize"]).decode().strip()
        return int(out) // (1024 ** 3)
    except Exception:
        pass
    try:
        return os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") // (1024 ** 3)
    except Exception:
        return 64


def default_model() -> str:
    """The model for both roles: ``$KAVI_MODEL``, else the default, the same on every machine."""
    return os.environ.get("KAVI_MODEL") or DEFAULT_MODEL


def model_problem(model: str) -> str | None:
    """What stands in the way of using this model, on whichever host serves it; None when it is ready."""
    if ollama.is_ollama(model):
        return ollama.problem(model)
    if Path(model).expanduser().exists() or model.startswith(("buddhist-nlp/", "mlx-community/")):
        return None
    return f"not found at {model} — run `kavi setup`"


def memory_tier() -> str:
    """Return '32GB', '64GB', or '128GB' based on system RAM."""
    ram = system_ram_gb()
    if ram <= 40:
        return "32GB"
    elif ram <= 80:
        return "64GB"
    return "128GB"


def _default_sqlite_cache_kb() -> int:
    """Tune SQLite cache size by memory tier: 32MB for 32GB, 64MB for 64GB, 256MB for 128GB."""
    tier = memory_tier()
    if tier == "32GB":
        return 32768
    elif tier == "64GB":
        return 65536
    return 262144


def _data_dir() -> Path:
    env = os.environ.get("KAVI_DATA_DIR")
    if env:
        return Path(env).expanduser()
    for candidate in (REPO_ROOT / "data", HOME / ".cache" / "kavi" / "data"):
        if (candidate / "dpd.db").exists():
            return candidate
    return REPO_ROOT / "data"


_GLOSSARY_CACHE: dict = {}


@dataclass
class Settings:
    data_dir: Path = field(default_factory=_data_dir)
    model: str = field(default_factory=default_model)   # the model of every stage, unless a stage names its own
    # The three stages (plan section 2.2): the widest context, a model and a thinking level for each, and no fixed batches.
    model1: str = ""               # the model of Stage 1, 2 and 3; "" = $KAVI_STAGE<n>_MODEL, else `model`
    model2: str = ""
    model3: str = ""
    think1: bool | str = True      # thinking per stage: on or off, or a level name the model knows (qwen3.8: low, medium, xhigh)
    think2: bool | str = True
    think3: bool | str = True
    context_tokens: int = 0        # the context window each request asks for; 0 = the model's own maximum, read from the server
    max_output_tokens: int = 0     # a hard cap on one reply; 0 = none (each call asks for its work, its thinking and a margin)
    thinking_headroom: int = 16384 # tokens a thinking call may spend thinking, on top of its reply (the loops tune it)
    stage3_align: bool = False     # Stage 3 also asks, word by word, which words of the analysis the sentence has no English for, and shows each as a problem (measured: it finds
    #                                them; tried in one run: the mends it prompts are not yet safe, so it is off unless asked for: --stage3-align)
    stage3_passes: int = 3         # the backstop on Stage 3's refine passes (reported if hit; 0 = the draft alone): D1 gained nearly all in pass 1 and the loop ends when no unit improves
    plain_terms: bool = False      # True: no first-use `term` (gloss) wrapping in Stage 3's English
    stage1_off: tuple[str, ...] = ()   # Stage 1 prompt sections switched off (stage1.SECTIONS names them)
    sqlite_cache_kb: int = field(default_factory=_default_sqlite_cache_kb)
    temperature: float = 0.0       # decoding of a call that does not think: greedy
    thinking_sampling: bool = True # a call that thinks is sampled as its model's makers say (ollama.thinking_sampling); False: greedy as well
    seed: int = 20261114           # the sampling seed: the same prompt and seed give the same answer, so a run can be repeated
    parse_policy: str = "auto"     # who decides the reading (parse) of a word in Stage 2: "lexicon", the dictionary's first candidate always (the model writes the glosses; its number is
                                   # recorded and counted); "words", the first candidate unless the model's number names another WORD (stem or cut); "model", the number the model gave;
                                   # "auto": lexicon for Sanskrit (measured on the Heart Sūtra over six iterations: the model's number was never right against the first candidate and
                                   # three times in four wrong where it named another word), model for Pāḷi (not yet measured)
    compound_check: bool = True    # Stage 2 (Sanskrit): the compound words whose gloss shows no word relating their members (knowledge exhaustion) are asked again once, in a short call about those words alone
    cache_dir: Path = HOME / ".cache" / "kavi"
    lang: str = "pi"               # "pi" Pāli (the Digital Pāḷi Dictionary) or "sa" Sanskrit (vidyut and the Cologne dictionaries)
    glossary: Path | None = Path(__file__).with_name("glossaries") / "default.txt"   # "term: gloss" lines; None disables

    def __post_init__(self) -> None:
        for stage in (1, 2, 3):                # one model per stage, by default the one model of the run
            if not getattr(self, f"model{stage}"):
                setattr(self, f"model{stage}", os.environ.get(f"KAVI_STAGE{stage}_MODEL", self.model))
        self.name_models()

    def name_models(self) -> None:
        """One spelling per model, so that two stages naming the same model are seen to share it."""
        for stage in (1, 2, 3):
            setattr(self, f"model{stage}", ollama.canonical(getattr(self, f"model{stage}")))

    def model_for(self, stage: int) -> str:
        """The model that runs Stage 1, 2 or 3."""
        return getattr(self, f"model{stage}")

    def parse_policy_for(self) -> str:
        """The policy in force: the setting, or for "auto" the language's own (Sanskrit: the lexicon's order decides the form for local models, while agent-* frontier models choose their own parse; Pāḷi: the model's number)."""
        if self.parse_policy == "auto":
            if self.lang == "sa" and not str(self.model_for(2)).startswith("agent-"):
                return "lexicon"
            return "model"
        return self.parse_policy

    def think_for(self, stage: int) -> bool | str:
        """Thinking for Stage 1, 2 or 3: on or off, or a level name."""
        return getattr(self, f"think{stage}")

    def use_language(self, lang: str) -> None:
        """Switch the language; the default glossary follows it unless one was given."""
        default = Path(__file__).with_name("glossaries")
        if self.glossary in (default / "default.txt", default / "sanskrit.txt", None) and self.glossary is not None:
            self.glossary = default / ("sanskrit.txt" if lang == "sa" else "default.txt")
        self.lang = lang

    def _glossary_lines(self) -> list[tuple[str, str, list[str]]]:
        """(stem, gloss, alternatives) per glossary line "stem: gloss | alt1, alt2"."""
        if not self.glossary or not Path(self.glossary).exists():
            return []
        path = Path(self.glossary)
        stamp = (str(path), path.stat().st_mtime_ns)       # read once, and again only when the file changes
        if _GLOSSARY_CACHE.get("stamp") == stamp:
            return _GLOSSARY_CACHE["lines"]
        out = []
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            term, _, rest = line.partition(":")
            rest = rest.split("#")[0]                      # a trailing comment
            gloss, _, alts = rest.partition("|")
            if term.strip():
                out.append((term.strip().strip("`"), gloss.strip(), [a.strip() for a in alts.split(",") if a.strip()]))
        _GLOSSARY_CACHE.update(stamp=stamp, lines=out)
        return out

    @property
    def glossary_map(self) -> dict[str, str]:
        """stem -> gloss from the glossary file, if any."""
        return {stem: gloss for stem, gloss, _ in self._glossary_lines()}

    @property
    def glossary_alternatives(self) -> dict[str, list[str]]:
        """stem -> other English renderings of the term that must give way to the gloss."""
        return {stem: alts for stem, _, alts in self._glossary_lines() if alts}

    @property
    def glossary_terms(self) -> list[str]:
        """"term (gloss)" strings from the glossary file, if any (a term without a gloss is left to the translator)."""
        return [f"{t} ({g})" for t, g in self.glossary_map.items() if g]

    @property
    def sanskrit_db(self) -> Path:
        return self.data_dir / "sanskrit.sqlite"

    @property
    def vidyut_dir(self) -> Path:
        return self.data_dir / "vidyut"

    @property
    def dpd_db(self) -> Path:
        return Path(os.environ.get("KAVI_DPD_DB", self.data_dir / "dpd.db")).expanduser()

    @property
    def decon_db(self) -> Path:
        return self.data_dir / "deconstructor.sqlite"

    @property
    def decon_json(self) -> Path:
        return self.data_dir / "deconstructor_output.json"

    def check(self, all_languages: bool = False, models: bool = True, stages: tuple[int, ...] = (1, 2, 3)) -> list[str]:
        """Human-readable list of what is missing: the language's data and, unless ``models`` is off, the model of each of ``stages``
        (a run that reads a stage from its recorded file needs no model for it)."""
        problems = []
        langs = ["pi", "sa"] if all_languages else [self.lang]
        if "sa" in langs:
            if not (self.vidyut_dir / "kosha").exists():
                problems.append(f"vidyut data not found at {self.vidyut_dir} — run `kavi setup --sanskrit`")
            if not self.sanskrit_db.exists():
                problems.append(f"sanskrit.sqlite not found at {self.sanskrit_db} — run `kavi setup --sanskrit`")
        if "pi" in langs:
            if not self.dpd_db.exists():
                problems.append(f"dpd.db not found at {self.dpd_db} — download the DPD SQLite release "
                                "(https://github.com/digitalpalidictionary/dpd-db/releases) into the data folder "
                                "or set KAVI_DPD_DB (or run `kavi setup --dpd`)")
            if not self.decon_db.exists() and not self.decon_json.exists():
                problems.append(f"deconstructor_output.json not found in {self.data_dir} (optional: sandhi splitting "
                                "then relies on the lookup table and Kaccāyana heuristics alone)")
        checked: set[str] = set()
        for stage in stages if models else ():
            path = self.model_for(stage)
            if not path or path in checked:
                continue
            checked.add(path)
            why = model_problem(path)
            if why:
                problems.append(f"stage {stage} model: {why}")
        return problems
