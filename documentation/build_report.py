from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib import colors
from reportlab.lib.units import inch
from xml.sax.saxutils import escape
import os

folder = os.path.dirname(os.path.abspath(__file__))
output = os.path.join(folder, "NIDS-Project-Report.pdf")

doc = SimpleDocTemplate(
    output,
    rightMargin=55,
    leftMargin=55,
    topMargin=55,
    bottomMargin=55
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "CoverTitle",
    parent=styles["Title"],
    fontSize=25,
    leading=32,
    alignment=TA_CENTER,
    textColor=colors.darkblue,
    spaceAfter=25
)

heading_style = ParagraphStyle(
    "SectionHeading",
    parent=styles["Heading1"],
    fontSize=17,
    leading=22,
    textColor=colors.darkblue,
    spaceAfter=18
)

body_style = ParagraphStyle(
    "BodyTextCustom",
    parent=styles["BodyText"],
    fontSize=10.5,
    leading=16,
    spaceAfter=9
)

story = []

# TITLE PAGE
story.append(Spacer(1, 1.4 * inch))
story.append(Paragraph("NETWORK INTRUSION<br/>DETECTION SYSTEM", title_style))
story.append(Spacer(1, 0.5 * inch))
story.append(Paragraph("PROJECT REPORT", heading_style))
story.append(Spacer(1, 0.5 * inch))
story.append(Paragraph("Submitted By: ____________________", body_style))
story.append(Paragraph("Course: ____________________", body_style))
story.append(Paragraph("College: ____________________", body_style))
story.append(Paragraph("Academic Year: ____________________", body_style))
story.append(Spacer(1, 1 * inch))
story.append(Paragraph("Using Suricata and Python", body_style))
story.append(PageBreak())

sections = [
    ("Project-Introduction.txt", "1. PROJECT INTRODUCTION"),
    ("Project-Methodology.txt", "2. PROJECT METHODOLOGY"),
    ("Project-Features-Results.txt", "3. PROJECT FEATURES AND RESULTS"),
    ("Limitations-and-Conclusion.txt", "4. LIMITATIONS AND CONCLUSION")
]

for filename, heading in sections:
    path = os.path.join(folder, filename)

    if not os.path.exists(path):
        raise FileNotFoundError("Missing file: " + filename)

    story.append(Paragraph(heading, heading_style))

    with open(path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    for line in lines:
        line = line.strip()

        if not line:
            story.append(Spacer(1, 5))
        else:
            story.append(Paragraph(escape(line), body_style))

    story.append(PageBreak())

def add_page_number(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 9)
    canvas.drawCentredString(
        4.15 * inch, 0.35 * inch,
        f"Page {doc.page}"
    )
    canvas.restoreState()

doc.build(
    story,
    onFirstPage=add_page_number,
    onLaterPages=add_page_number
)

print("PDF Report Created Successfully!")
print("Location:", output)
