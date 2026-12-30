"""python redact.py turns every original.txt into a redacted.pdf.

in original.txt, anything between [[ and ]] has to go. the words are taken out before the PDF is made, so there is nothing
under the black box to copy. every box is the same length, because a box the exact size of "Ellie" is a clue.
"""
import re
from pathlib import Path

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

HERE = Path(__file__).parent
BOX = '<font backColor="black" color="black">' + "&nbsp;" * 14 + "</font>"
BODY = ParagraphStyle("body", fontName="Helvetica", fontSize=11, leading=17)


def redact(text):
    return re.sub(r"\[\[.+?\]\]", BOX, text, flags=re.S)


def make_pdf(original, target):
    parts = []
    for paragraph in redact(original.read_text()).split("\n\n"):
        parts += [Paragraph(paragraph.replace("\n", "<br/>"), BODY), Spacer(1, 10)]
    SimpleDocTemplate(str(target), pagesize=A4, title="Copy with other people's details removed", author="Marram Bank School (made up)").build(parts)


if __name__ == "__main__":
    for original in sorted(HERE.glob("requests/*/original.txt")):
        make_pdf(original, original.with_name("redacted.pdf"))
        print("made", original.parent.name + "/redacted.pdf")
