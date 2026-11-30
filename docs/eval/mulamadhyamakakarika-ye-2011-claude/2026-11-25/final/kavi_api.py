"""kavi's own code used from the scripts of this folder, with no model: a translator for Sanskrit that can cut a text into its units and read a
recorded Stage 2 file, and that fails loudly if anything asks it for a model."""
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(REPO / "src"))

from kavi.config import Settings                      # noqa: E402
from kavi.pipeline import Translator                  # noqa: E402
from kavi.sanskrit import SanskritLexicon             # noqa: E402


class NoModel:
    def get(self, role):
        raise RuntimeError("this step makes no model call")

    def release_all(self):
        pass


_LEXICON = None


def translator(glossary: str | None = None, parse_policy: str = "model") -> Translator:
    """A translator on the repository's Sanskrit data; ``glossary`` names another glossary file than the shipped one."""
    global _LEXICON
    st = Settings()
    st.data_dir = REPO / "data"
    st.cache_dir = Path(tempfile.mkdtemp(prefix="kavi-final-"))
    st.use_language("sa")
    if glossary:
        st.glossary = str(glossary)
    st.parse_policy = parse_policy
    if _LEXICON is None:
        _LEXICON = SanskritLexicon(st.data_dir)
    return Translator(st, _LEXICON, NoModel(), progress=lambda m: None, use_cache=False)


def units_of(tr: Translator, text: str):
    """The units of a document as kavi cuts it, in order."""
    return tr.build_units(text)[1]
