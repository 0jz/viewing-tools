import xml.etree.ElementTree as ET
from pathlib import Path

from apps.pptx.parser import Deck, build_text

SAMPLE = Path(__file__).resolve().parents[3] / "samples" / "pptx" / "sample.pptx"


def test_sample_deck_has_slides():
    deck = Deck(str(SAMPLE))
    assert len(deck) > 0
    assert deck.slide(0) is not None


def test_empty_paragraph_has_no_bullet_and_keeps_numbering():
    a = "http://schemas.openxmlformats.org/drawingml/2006/main"
    num = '<a:pPr><a:buAutoNum type="arabicPeriod"/></a:pPr>'
    text = f"<a:p>{num}<a:r><a:t>x</a:t></a:r></a:p>"
    body = ET.fromstring(f'<a:txBody xmlns:a="{a}">{text}<a:p>{num}</a:p>{text}</a:txBody>')
    bullets = [p.bullet and p.bullet.text for p in build_text(body, None, [])]
    assert bullets == ["1.", None, "2."]
