from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from xml.sax.saxutils import escape


def generate_resume_pdf():

    folder = Path(__file__).parent

    txt_file = folder / "My_Resume.txt"
    pdf_file = folder / "My_Resume.pdf"

    if not txt_file.exists():
        print("Resume text file not found!")
        return

    with open(txt_file, "r", encoding="utf-8") as file:
        resume_text = file.read()

    document = SimpleDocTemplate(
        str(pdf_file),
        pagesize=A4,
        rightMargin=50,
        leftMargin=50,
        topMargin=50,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ResumeTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        textColor=colors.darkblue,
        fontSize=22,
        spaceAfter=20
    )

    body_style = ParagraphStyle(
        "ResumeBody",
        parent=styles["Normal"],
        fontSize=10,
        leading=16,
        spaceAfter=8
    )

    story = []

    story.append(
        Paragraph("MY RESUME", title_style)
    )

    story.append(Spacer(1, 10))

    for line in resume_text.splitlines():

        if line.strip():
            safe_line = escape(line.strip())

            story.append(
                Paragraph(safe_line, body_style)
            )

    document.build(story)

    print("Resume PDF generated successfully!")
    print("Saved at:", pdf_file)


if __name__ == "__main__":
    generate_resume_pdf()