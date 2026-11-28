"""Smoke test of the Streamlit app without a browser and without a real model: render it, analyse words only, then translate through the
fake three-stage model of the tests (the app runs in this process, so the pool can be replaced)."""
import sys
from pathlib import Path

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tests"))
sys.path.insert(0, str(ROOT / "src"))
import test_pipeline as tp  # noqa: E402  (the fake model and pool)
from kavi import models  # noqa: E402
from kavi.config import Settings  # noqa: E402

import tempfile  # noqa: E402

TMP = Path(tempfile.mkdtemp(prefix="kavi-app-smoke-"))           # the app's cache and run folders go here, never into ~/.cache/kavi
_post_init = Settings.__post_init__


def _post_init_in_tmp(self):
    _post_init(self)
    self.cache_dir = TMP


Settings.__post_init__ = _post_init_in_tmp
models.ModelPool.for_settings = classmethod(lambda cls, settings, log=None: tp.FakePool(tp.ThreeStage(free="At one time the Blessed One stayed near Sāvatthī.")))
Settings.check = lambda self, *a, **k: []

at = AppTest.from_file(str(ROOT / "src" / "kavi" / "app.py"), default_timeout=180).run()
assert not at.exception, at.exception
print("rendered; sidebar:", [type(w).__name__ for w in at.sidebar])
main_area = [t for t in at.text_area if "paste it here" in (t.label or "")][0]
main_area.set_value("Ekaṃ samayaṃ bhagavā sāvatthiyaṃ viharati.").run()
at.button(key=None) if False else None
buttons = {b.label: b for b in at.button}
buttons["Analyse words only"].click().run()
assert not at.exception, at.exception
print("analysed: markdown blocks", len(at.markdown), "| a table of the words:", any("Ekaṃ" in m.value for m in at.markdown))
buttons = {b.label: b for b in at.button}
buttons["Translate"].click().run()
assert not at.exception, at.exception
print("translated:", [s.value for s in at.success])
print("tabs:", [t.label for t in at.tabs])
body = " ".join(m.value for m in at.markdown)
assert "English of" in body and "At one time the Blessed One stayed near Sāvatthī." in body and "w1" in body, body[:400]
print("the final English, the interlinear and the Stage 1 text are on the page; the run was kept under", TMP / "runs")
