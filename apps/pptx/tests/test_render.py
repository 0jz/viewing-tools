import pytest
from PySide6.QtGui import QColor, QGuiApplication

from apps.pptx.parser import Para, Run, TextBody
from apps.pptx.render import build_doc


@pytest.fixture(scope="module")
def app():
    return QGuiApplication.instance() or QGuiApplication([])


def height(**spacing):
    paras = [Para(runs=[Run(text="Ag", size=20, color=QColor(0, 0, 0))], **spacing) for _ in range(3)]
    return build_doc(TextBody(paras), 500).size().height()


def test_custom_line_spacing_renders(app):
    assert height(line_pct=200.0) > height()
    assert height(line_px=60.0) == pytest.approx(180, abs=1)
