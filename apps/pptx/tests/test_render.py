import pytest
from PySide6.QtGui import QColor, QGuiApplication

from apps.pptx.parser import Bullet, Para, Run, TextBody
from apps.pptx.render import DEFAULT_FONT, build_doc


@pytest.fixture(scope="module")
def app():
    return QGuiApplication.instance() or QGuiApplication([])


def height(**spacing):
    paras = [Para(runs=[Run(text="Ag", size=20, color=QColor(0, 0, 0))], **spacing) for _ in range(3)]
    return build_doc(TextBody(paras), 500).size().height()


def x_of(doc, pos):
    """x of a character on the first line; the caller keeps doc alive, size() forces the layout."""
    doc.size()
    x = doc.firstBlock().layout().lineAt(0).cursorToX(pos)
    return x[0] if isinstance(x, tuple) else x


def test_custom_line_spacing_renders(app):
    assert height(line_pct=200.0) > height()
    assert height(line_px=60.0) == pytest.approx(180, abs=1)


def test_hanging_bullet_text_lines_up_with_wrapped_lines(app):
    para = Para(runs=[Run(text="word " * 40, size=20)], mar_l=72, indent=-24, bullet=Bullet("•", None, 20))
    doc = build_doc(TextBody([para]), 400)
    assert x_of(doc, 2) == pytest.approx(72, abs=1)  # just after bullet + tab


def test_missing_font_falls_back_to_default(app):
    doc = build_doc(TextBody([Para(runs=[Run(text="A", size=20, font="No Such Font")])]), 400)
    font = doc.firstBlock().begin().fragment().charFormat().font()
    assert font.families() == ["No Such Font", DEFAULT_FONT]


def test_default_tab_width_matches_powerpoint(app):
    doc = build_doc(TextBody([Para(runs=[Run(text="\tA", size=20)])]), 400)
    assert x_of(doc, 1) == pytest.approx(96, abs=1)
