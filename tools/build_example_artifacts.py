"""Build synthetic DOCX and PDF artifacts for the public workflow repository.

All generated content is fictional and explicitly marked as unsuitable for submission.
"""

from pathlib import Path
from shutil import copyfile

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
TEMPLATES = ROOT / "templates"
COVERS = ROOT / "cover_letters"
UPLOAD = COVERS / "upload"


def ensure_dirs() -> None:
    for directory in (ASSETS, TEMPLATES, COVERS, UPLOAD):
        directory.mkdir(parents=True, exist_ok=True)


def font(run, name: str = "Calibri", size: float = 11, bold: bool = False) -> None:
    run.font.name = name
    run._element.get_or_add_rPr().rFonts.set(qn("w:ascii"), name)
    run._element.get_or_add_rPr().rFonts.set(qn("w:hAnsi"), name)
    run.font.size = Pt(size)
    run.bold = bold


def build_docx() -> Path:
    output = TEMPLATES / "general_cover_letter.docx"
    doc = Document()
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(0.85)
    section.bottom_margin = Inches(0.85)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(8)
    normal.paragraph_format.line_spacing = 1.15

    warning = doc.add_paragraph()
    warning.alignment = WD_ALIGN_PARAGRAPH.CENTER
    warning.paragraph_format.space_after = Pt(14)
    run = warning.add_run("SAMPLE TEMPLATE - NOT FOR SUBMISSION")
    font(run, size=11, bold=True)
    run.font.color.rgb = RGBColor(156, 0, 6)

    for line in (
        "<CANDIDATE_NAME>",
        "<SCHOOL_OR_LOCATION>",
        "<PRIVATE_CONTACT_INFORMATION>",
        "",
        "<DATE>",
        "",
        "Hiring Team",
        "<EMPLOYER_NAME>",
    ):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(line)
        font(r)

    doc.add_paragraph()
    p = doc.add_paragraph("Dear Hiring Team,")
    p.paragraph_format.space_after = Pt(10)

    paragraphs = (
        "I am applying for the <EXACT_ROLE_TITLE> position at <EMPLOYER_NAME>. "
        "<ONE SENTENCE CONNECTING THE ROLE'S REAL WORK TO RESUME-SUPPORTED EXPERIENCE>.",
        "<PRIMARY EVIDENCE PARAGRAPH: describe one relevant project or experience, the technical problem, "
        "specific supported details, and the connection to central job responsibilities.>",
        "<SUPPORTING EVIDENCE PARAGRAPH: add one or two complementary examples supported by the current "
        "private resume. Do not invent tools, metrics, experience, or outcomes.>",
        "<COMPANY CONNECTION AND CLOSE: explain how existing abilities transfer to the role, express concise "
        "interest, and thank the reader.>",
    )
    for text in paragraphs:
        doc.add_paragraph(text)

    doc.add_paragraph("Sincerely,")
    doc.add_paragraph("<CANDIDATE_NAME>")

    props = doc.core_properties
    props.title = "Synthetic General Cover Letter Template"
    props.subject = "Public workflow example - not for submission"
    props.author = "Handshake Workflow Example"
    props.keywords = "synthetic, example, template"
    props.comments = "Contains no real candidate or employer information."
    doc.save(output)
    return output


def pdf_styles():
    styles = getSampleStyleSheet()
    return {
        "warning": ParagraphStyle(
            "Warning",
            parent=styles["Normal"],
            fontName="Helvetica-Bold",
            fontSize=10,
            textColor=HexColor("#9C0006"),
            alignment=TA_CENTER,
            spaceAfter=12,
        ),
        "title": ParagraphStyle(
            "TitleExample",
            parent=styles["Title"],
            fontName="Helvetica-Bold",
            fontSize=18,
            leading=22,
            textColor=HexColor("#17365D"),
            alignment=TA_LEFT,
            spaceAfter=10,
        ),
        "heading": ParagraphStyle(
            "HeadingExample",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=11,
            leading=14,
            textColor=HexColor("#17365D"),
            spaceBefore=8,
            spaceAfter=4,
        ),
        "body": ParagraphStyle(
            "BodyExample",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=10,
            leading=14,
            spaceAfter=7,
        ),
    }


def write_pdf(path: Path, title: str, story, author: str = "Handshake Workflow Example") -> None:
    doc = SimpleDocTemplate(
        str(path),
        pagesize=LETTER,
        rightMargin=0.8 * inch,
        leftMargin=0.8 * inch,
        topMargin=0.7 * inch,
        bottomMargin=0.7 * inch,
        title=title,
        author=author,
        subject="Synthetic public example - not for submission",
    )
    doc.build(story)


def build_resume_pdf() -> Path:
    path = ASSETS / "sample_resume.pdf"
    s = pdf_styles()
    story = [
        Paragraph("SAMPLE RESUME - NOT FOR SUBMISSION", s["warning"]),
        Paragraph("Sample Candidate", s["title"]),
        Paragraph("Example City | candidate@example.invalid | example.invalid", s["body"]),
        Paragraph("Education", s["heading"]),
        Paragraph(
            "Example University - Bachelor of Science in a technical field, expected 2030. "
            "This education entry is fictional.",
            s["body"],
        ),
        Paragraph("Skills", s["heading"]),
        Paragraph(
            "Example languages: Python, JavaScript, SQL. Example practices: testing, API design, "
            "version control, debugging, and documentation.",
            s["body"],
        ),
        Paragraph("Synthetic Project: API Service", s["heading"]),
        Paragraph(
            "Built a fictional service with modular endpoints, validation, automated tests, and "
            "documented error handling. No metrics or claims refer to a real person.",
            s["body"],
        ),
        Paragraph("Synthetic Project: Browser Interface", s["heading"]),
        Paragraph(
            "Created a fictional interface that consumed a mock REST endpoint and demonstrated loading, "
            "request cancellation, and stale-response handling.",
            s["body"],
        ),
        Spacer(1, 12),
        Paragraph(
            "Privacy note: Replace this file with a private resume for local use. The repository ignore "
            "rules prevent non-sample files in assets/ from being committed.",
            s["body"],
        ),
    ]
    write_pdf(path, "Synthetic Sample Resume", story)
    return path


def cover_story():
    s = pdf_styles()
    return [
        Paragraph("SAMPLE - NOT FOR SUBMISSION", s["warning"]),
        Paragraph("Sample Candidate", s["title"]),
        Paragraph("Example University | candidate@example.invalid", s["body"]),
        Paragraph("January 15, 2030", s["body"]),
        Paragraph("Hiring Team<br/>Example Company", s["body"]),
        Paragraph("Dear Hiring Team,", s["body"]),
        Paragraph(
            "I am writing to demonstrate the structure of a tailored application for the fictional "
            "Software Engineering Intern position at Example Company. This synthetic letter contains no "
            "real candidate, employer, job, or achievement information and must not be used for an application.",
            s["body"],
        ),
        Paragraph(
            "In a fictional course project, the sample candidate designed a small API service with clear "
            "module boundaries, automated tests, and documented error handling. The example shows how a real "
            "letter should connect one supported project to implementation, debugging, testing, and code review.",
            s["body"],
        ),
        Paragraph(
            "A second fictional example involved a browser-based interface that consumed a mock REST endpoint "
            "and handled loading, cancellation, and stale responses. In a real letter, every technology and "
            "outcome would need verification against the candidate's current private resume.",
            s["body"],
        ),
        Paragraph(
            "The sample candidate would welcome the opportunity to contribute careful implementation and "
            "collaborative problem solving while learning the team's practices. Thank you for reviewing this "
            "demonstration artifact.",
            s["body"],
        ),
        Paragraph("Sincerely,<br/><br/>Sample Candidate", s["body"]),
    ]


def build_cover_pdfs() -> tuple[Path, Path]:
    source = COVERS / "DEMO-0001_example_company_software_engineering_intern.pdf"
    upload = UPLOAD / "example_company_software_engineering_intern.pdf"
    write_pdf(source, "Synthetic Cover Letter Example", cover_story())
    copyfile(source, upload)
    return source, upload


def build_cover_readme_pdf() -> Path:
    path = COVERS / "README.pdf"
    s = pdf_styles()
    story = [
        Paragraph("SYNTHETIC ARTIFACT GUIDE", s["warning"]),
        Paragraph("Cover Letter Directory", s["title"]),
        Paragraph(
            "The public repository contains only one fictional cover-letter pair. Real source files, rendered "
            "documents, and upload copies remain local and are ignored by Git.",
            s["body"],
        ),
        Paragraph("Audit source", s["heading"]),
        Paragraph("Use a job-ID-prefixed Markdown/PDF pair for local traceability.", s["body"]),
        Paragraph("Upload copy", s["heading"]),
        Paragraph("Use a natural filename under cover_letters/upload/ after verifying job mapping.", s["body"]),
        Paragraph("Safety", s["heading"]),
        Paragraph("Never upload files containing SAMPLE, DEMO, example, or placeholders.", s["body"]),
    ]
    write_pdf(path, "Synthetic Cover Letter Artifact Guide", story)
    return path


def main() -> None:
    ensure_dirs()
    outputs = [
        build_docx(),
        build_resume_pdf(),
        *build_cover_pdfs(),
        build_cover_readme_pdf(),
    ]
    for output in outputs:
        print(output.relative_to(ROOT))


if __name__ == "__main__":
    main()
