from pathlib import Path
from textwrap import dedent

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.shared import Inches, Pt, RGBColor
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A3, A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm, mm
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import (
    Flowable,
    HRFlowable,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
FINAL = ROOT / "outputs" / "internship_report_artifacts" / "final"
FINAL.mkdir(parents=True, exist_ok=True)

REPORT_PDF = FINAL / "Kushagra_Tiwari_ARTPARK_IISc_Final_Internship_Report.pdf"
REPORT_DOCX = FINAL / "Kushagra_Tiwari_ARTPARK_IISc_Final_Internship_Report_EDITABLE.docx"
SHEETS_PDF = FINAL / "Kushagra_Tiwari_ARTPARK_IISc_Finalization_Sheets.pdf"

ACCENT = colors.HexColor("#0E6B5A")
ACCENT_2 = colors.HexColor("#C88A2A")
INK = colors.HexColor("#172026")
MUTED = colors.HexColor("#5B6670")
LIGHT = colors.HexColor("#F3F6F3")
PALE = colors.HexColor("#E7EFEA")
BLUE = colors.HexColor("#234E70")


META = {
    "name": "Kushagra Tiwari",
    "scholar": "2211002141",
    "programme": "Bachelor of Planning",
    "department": "Department of Architecture and Planning",
    "institute": "Maulana Azad National Institute of Technology, Bhopal",
    "organisation": "ARTPARK, Indian Institute of Science, Bangalore",
    "project": "Project Vaani",
    "designation": "Product Analyst Intern",
    "period": "9 January 2026 - 30 June 2026",
    "course": "PLA-424 / Internship Thesis Submission",
    "month": "May 2026",
}

TITLE = (
    "AI-Enabled Data Quality Governance and Product Systems for Inclusive "
    "Multilingual Urban Informatics"
)
SUBTITLE = "Final Internship Project Report at ARTPARK, IISc Bangalore under Project Vaani"


def clean(text: str) -> str:
    return " ".join(text.strip().split())


def para(text: str, style):
    return Paragraph(clean(text), style)


def bullet(text: str, style):
    return Paragraph(f"&#8226; {clean(text)}", style)


class PipelineFlow(Flowable):
    def __init__(self, width=450, height=92):
        super().__init__()
        self.width = width
        self.height = height

    def draw(self):
        c = self.canv
        labels = [
            "Vendor\nDelivery",
            "Schema\nCheck",
            "Signal +\nMetadata QC",
            "Manual\nReview",
            "WER + Risk\nScoring",
            "Feedback\nLoop",
        ]
        n = len(labels)
        gap = 7
        box_w = (self.width - gap * (n - 1)) / n
        y = 22
        for i, label in enumerate(labels):
            x = i * (box_w + gap)
            c.setFillColor(PALE if i % 2 == 0 else colors.white)
            c.setStrokeColor(ACCENT)
            c.roundRect(x, y, box_w, 48, 7, fill=1, stroke=1)
            c.setFillColor(INK)
            c.setFont("Helvetica-Bold", 7.5)
            for j, line in enumerate(label.split("\n")):
                c.drawCentredString(x + box_w / 2, y + 30 - j * 10, line)
            if i < n - 1:
                c.setStrokeColor(ACCENT_2)
                c.setLineWidth(1.5)
                c.line(x + box_w + 1, y + 24, x + box_w + gap - 2, y + 24)
                c.line(x + box_w + gap - 2, y + 24, x + box_w + gap - 6, y + 28)
                c.line(x + box_w + gap - 2, y + 24, x + box_w + gap - 6, y + 20)


class MatrixFlow(Flowable):
    def __init__(self, width=440, height=150):
        super().__init__()
        self.width = width
        self.height = height

    def draw(self):
        c = self.canv
        c.setStrokeColor(colors.HexColor("#CDD8D1"))
        c.setFillColor(colors.white)
        c.roundRect(0, 0, self.width, self.height, 8, fill=1, stroke=1)
        rows = ["Audio", "Text", "Metadata", "Coverage"]
        cols = ["Rule QC", "ML Signal", "Human Review", "Decision"]
        left = 86
        top = 118
        cell_w = 82
        cell_h = 22
        c.setFont("Helvetica-Bold", 7.2)
        c.setFillColor(MUTED)
        for i, col in enumerate(cols):
            c.drawCentredString(left + i * cell_w + cell_w / 2, top + 15, col)
        c.setFont("Helvetica-Bold", 8)
        for r, row in enumerate(rows):
            y = top - r * cell_h
            c.setFillColor(MUTED)
            c.drawRightString(left - 8, y + 6, row)
            for cc in range(len(cols)):
                x = left + cc * cell_w
                shade = [PALE, colors.HexColor("#F6F2E8"), colors.HexColor("#EEF3F8"), colors.HexColor("#F8F8F8")][cc]
                c.setFillColor(shade)
                c.setStrokeColor(colors.HexColor("#DFE7E2"))
                c.roundRect(x, y, cell_w - 5, 16, 4, fill=1, stroke=1)
        c.setFillColor(ACCENT)
        c.setFont("Helvetica-Bold", 8)
        c.drawString(18, 130, "QC decision matrix")
        c.setFillColor(MUTED)
        c.setFont("Helvetica", 7)
        c.drawString(18, 116, "Each cell produces evidence for accept, rework, or reject.")


class ArchitectureFlow(Flowable):
    def __init__(self, width=470, height=210):
        super().__init__()
        self.width = width
        self.height = height

    def draw(self):
        c = self.canv
        c.setFillColor(colors.white)
        c.setStrokeColor(colors.HexColor("#CDD8D1"))
        c.roundRect(0, 0, self.width, self.height, 8, fill=1, stroke=1)
        c.setFillColor(ACCENT)
        c.setFont("Helvetica-Bold", 9)
        c.drawString(16, self.height - 20, "System architecture: from vendor data to governed decision")
        layers = [
            ("Vendor batch", "Audio + transcript + metadata"),
            ("Rule QC", "schema, duration, duplicate, missing fields"),
            ("ML signal layer", "WER/CER, noise, silence, clipping, language confidence"),
            ("BhashaSetu review", "listen, tag error, accept/rework/reject"),
            ("Governance dashboard", "vendor scorecard, coverage gap, escalation"),
        ]
        y = self.height - 58
        for i, (head, body) in enumerate(layers):
            x = 18 + i * 88
            c.setFillColor([PALE, colors.HexColor("#F7F2E6"), colors.HexColor("#EEF3F8"), colors.white, PALE][i])
            c.setStrokeColor(ACCENT if i in (0, 4) else colors.HexColor("#B8C8C1"))
            c.roundRect(x, y, 76, 92, 7, fill=1, stroke=1)
            c.setFillColor(INK)
            c.setFont("Helvetica-Bold", 7.3)
            c.drawCentredString(x + 38, y + 72, head)
            c.setFont("Helvetica", 6.2)
            words = body.split()
            line = ""
            line_y = y + 55
            for word in words:
                trial = f"{line} {word}".strip()
                if pdfmetrics.stringWidth(trial, "Helvetica", 6.2) <= 62:
                    line = trial
                else:
                    c.drawCentredString(x + 38, line_y, line)
                    line_y -= 8
                    line = word
            if line:
                c.drawCentredString(x + 38, line_y, line)
            if i < len(layers) - 1:
                c.setStrokeColor(ACCENT_2)
                c.setLineWidth(1.3)
                c.line(x + 77, y + 47, x + 87, y + 47)
                c.line(x + 87, y + 47, x + 82, y + 51)
                c.line(x + 87, y + 47, x + 82, y + 43)
        c.setFillColor(MUTED)
        c.setFont("Helvetica", 7)
        c.drawString(18, 22, "Plain explanation: the system does not 'use AI' vaguely; AI signals help decide which samples deserve deeper human review.")


class DashboardMockupFlow(Flowable):
    def __init__(self, width=470, height=210):
        super().__init__()
        self.width = width
        self.height = height

    def draw(self):
        c = self.canv
        c.setFillColor(colors.white)
        c.setStrokeColor(colors.HexColor("#CBD9D2"))
        c.roundRect(0, 0, self.width, self.height, 8, fill=1, stroke=1)
        c.setFillColor(ACCENT)
        c.rect(0, self.height - 30, self.width, 30, fill=1, stroke=0)
        c.setFillColor(colors.white)
        c.setFont("Helvetica-Bold", 9)
        c.drawString(14, self.height - 20, "BhashaSetu / Project Vaani QC dashboard mockup")
        cards = [
            ("Batches", "128", "#E7EFEA"),
            ("High risk", "19", "#F7E9D3"),
            ("Accepted", "74%", "#EAF2F8"),
            ("Rework", "16%", "#F8F6EF"),
        ]
        for i, (label, value, fill) in enumerate(cards):
            x = 14 + i * 108
            y = self.height - 78
            c.setFillColor(colors.HexColor(fill))
            c.setStrokeColor(colors.HexColor("#D4DED8"))
            c.roundRect(x, y, 92, 38, 5, fill=1, stroke=1)
            c.setFillColor(MUTED)
            c.setFont("Helvetica", 6.7)
            c.drawString(x + 8, y + 25, label)
            c.setFillColor(INK)
            c.setFont("Helvetica-Bold", 15)
            c.drawString(x + 8, y + 8, value)
        c.setFillColor(colors.HexColor("#F8FAF9"))
        c.setStrokeColor(colors.HexColor("#D6E1DC"))
        c.roundRect(14, 18, 205, 88, 5, fill=1, stroke=1)
        c.roundRect(235, 18, 220, 88, 5, fill=1, stroke=1)
        c.setFillColor(ACCENT)
        c.setFont("Helvetica-Bold", 7.3)
        c.drawString(24, 90, "District-language coverage")
        c.drawString(245, 90, "Reviewer queue")
        for r in range(4):
            for col in range(6):
                c.setFillColor([PALE, colors.HexColor("#F6F2E8"), colors.HexColor("#EAF2F8")][(r + col) % 3])
                c.rect(24 + col * 27, 66 - r * 12, 21, 8, fill=1, stroke=0)
        rows = [("Kannada", "High", "Senior"), ("Hindi", "Med", "Review"), ("Marathi", "Low", "Audit")]
        c.setFont("Helvetica", 6.6)
        c.setFillColor(INK)
        for i, row in enumerate(rows):
            y = 70 - i * 16
            c.drawString(248, y, row[0])
            c.drawString(322, y, row[1])
            c.drawString(380, y, row[2])


class CodeBlockFlow(Flowable):
    def __init__(self, lines, width=470, height=132):
        super().__init__()
        self.lines = lines
        self.width = width
        self.height = height

    def draw(self):
        c = self.canv
        c.setFillColor(colors.HexColor("#111827"))
        c.setStrokeColor(colors.HexColor("#334155"))
        c.roundRect(0, 0, self.width, self.height, 7, fill=1, stroke=1)
        c.setFillColor(colors.HexColor("#D1FAE5"))
        c.setFont("Courier", 7.3)
        y = self.height - 18
        for line in self.lines:
            c.drawString(14, y, line[:96])
            y -= 10


def report_styles():
    base = getSampleStyleSheet()
    return {
        "cover_title": ParagraphStyle(
            "cover_title",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=27,
            leading=32,
            alignment=TA_CENTER,
            textColor=INK,
            spaceAfter=16,
        ),
        "cover_sub": ParagraphStyle(
            "cover_sub",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=12.5,
            leading=17,
            alignment=TA_CENTER,
            textColor=MUTED,
            spaceAfter=18,
        ),
        "h1": ParagraphStyle(
            "h1",
            parent=base["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=18,
            leading=23,
            textColor=ACCENT,
            spaceBefore=8,
            spaceAfter=9,
        ),
        "h2": ParagraphStyle(
            "h2",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=13.2,
            leading=17,
            textColor=BLUE,
            spaceBefore=8,
            spaceAfter=5,
        ),
        "body": ParagraphStyle(
            "body",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=9.8,
            leading=14.2,
            alignment=TA_LEFT,
            textColor=INK,
            spaceAfter=6,
        ),
        "small": ParagraphStyle(
            "small",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=8.2,
            leading=11,
            textColor=MUTED,
            spaceAfter=4,
        ),
        "bullet": ParagraphStyle(
            "bullet",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=9.4,
            leading=13.2,
            leftIndent=14,
            firstLineIndent=-10,
            textColor=INK,
            spaceAfter=4,
        ),
        "caption": ParagraphStyle(
            "caption",
            parent=base["BodyText"],
            fontName="Helvetica-Oblique",
            fontSize=8,
            leading=10,
            textColor=MUTED,
            alignment=TA_CENTER,
            spaceBefore=3,
            spaceAfter=8,
        ),
    }


def page_frame(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setFillColor(ACCENT)
    canvas.rect(0, h - 12, w, 12, fill=1, stroke=0)
    canvas.setFillColor(ACCENT_2)
    canvas.rect(0, h - 16, w * 0.38, 4, fill=1, stroke=0)
    canvas.setStrokeColor(colors.HexColor("#D9E2DD"))
    canvas.line(1.75 * cm, 1.45 * cm, w - 1.75 * cm, 1.45 * cm)
    canvas.setFillColor(MUTED)
    canvas.setFont("Helvetica", 7.5)
    canvas.drawString(1.75 * cm, 1.05 * cm, "Kushagra Tiwari | ARTPARK, IISc | Project Vaani")
    canvas.drawRightString(w - 1.75 * cm, 1.05 * cm, f"Page {doc.page}")
    canvas.restoreState()


def meta_table(style):
    data = [
        ["Student", META["name"], "Scholar No.", META["scholar"]],
        ["Programme", META["programme"], "Department", "Architecture and Planning"],
        ["Organisation", META["organisation"], "Project", META["project"]],
        ["Designation", META["designation"], "Period", META["period"]],
    ]
    t = Table(data, colWidths=[2.7 * cm, 5.2 * cm, 2.7 * cm, 5.2 * cm])
    t.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.white),
                ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#B9C9C1")),
                ("INNERGRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#DCE5E0")),
                ("FONT", (0, 0), (-1, -1), "Helvetica", 8.6),
                ("FONT", (0, 0), (0, -1), "Helvetica-Bold", 8.6),
                ("FONT", (2, 0), (2, -1), "Helvetica-Bold", 8.6),
                ("TEXTCOLOR", (0, 0), (-1, -1), INK),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    return t


def make_table(rows, col_widths=None, header=True):
    t = Table(rows, colWidths=col_widths, hAlign="LEFT")
    style = [
        ("BOX", (0, 0), (-1, -1), 0.55, colors.HexColor("#BFD0C8")),
        ("INNERGRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#DEE7E2")),
        ("FONT", (0, 0), (-1, -1), "Helvetica", 8.3),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]
    if header:
        style += [
            ("BACKGROUND", (0, 0), (-1, 0), ACCENT),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONT", (0, 0), (-1, 0), "Helvetica-Bold", 8.5),
        ]
    t.setStyle(TableStyle(style))
    return t


def add_chapter(story, styles, number, title, intro=None):
    story.append(PageBreak())
    story.append(para(f"Chapter {number}", styles["small"]))
    story.append(Paragraph(title, styles["h1"]))
    story.append(HRFlowable(width="100%", thickness=1.1, color=ACCENT_2, spaceAfter=10))
    if intro:
        story.append(para(intro, styles["body"]))


def build_report_pdf():
    styles = report_styles()
    doc = SimpleDocTemplate(
        str(REPORT_PDF),
        pagesize=A4,
        rightMargin=1.8 * cm,
        leftMargin=1.8 * cm,
        topMargin=2.0 * cm,
        bottomMargin=1.8 * cm,
        title=TITLE,
        author=META["name"],
    )
    story = []

    story.append(Spacer(1, 2.0 * cm))
    story.append(Paragraph(TITLE, styles["cover_title"]))
    story.append(Paragraph(SUBTITLE, styles["cover_sub"]))
    story.append(Spacer(1, 0.4 * cm))
    story.append(meta_table(styles["body"]))
    story.append(Spacer(1, 1.0 * cm))
    story.append(Paragraph("Submitted in partial fulfilment of the requirements for the award of the degree of", styles["cover_sub"]))
    story.append(Paragraph("<b>Bachelor of Planning</b>", styles["cover_sub"]))
    story.append(Spacer(1, 0.2 * cm))
    story.append(Paragraph(META["department"], styles["cover_sub"]))
    story.append(Paragraph(META["institute"], styles["cover_sub"]))
    story.append(Paragraph(META["month"], styles["cover_sub"]))

    story.append(PageBreak())
    story.append(Paragraph("Candidate's Declaration", styles["h1"]))
    story.append(
        para(
            f"I, {META['name']}, Scholar No. {META['scholar']}, hereby declare that this internship project report titled "
            f"'{TITLE}' is a genuine account of the work carried out by me during my internship at "
            f"{META['organisation']} under Project Vaani. The work presented in this report has been prepared for academic "
            f"submission to {META['institute']} and has not been submitted elsewhere for the award of any degree or diploma.",
            styles["body"],
        )
    )
    story.append(Spacer(1, 1.2 * cm))
    story.append(para("Date: ____________________", styles["body"]))
    story.append(para("Place: Bhopal", styles["body"]))
    story.append(Spacer(1, 1.3 * cm))
    story.append(para(f"Signature: ____________________     {META['name']}", styles["body"]))

    story.append(PageBreak())
    story.append(Paragraph("Recommendation and Certification", styles["h1"]))
    story.append(
        para(
            "Based on the declaration of the student and the internship work presented, this report may be considered "
            "for academic evaluation under the Bachelor of Planning internship/thesis submission requirements.",
            styles["body"],
        )
    )
    story.append(Spacer(1, 1.0 * cm))
    cert_rows = [
        ["Internal Guide / Faculty Coordinator", "Signature and Seal"],
        ["External Mentor / Organisation Supervisor", "Signature and Seal"],
        ["Head of Department", "Signature and Seal"],
    ]
    story.append(make_table(cert_rows, [7.0 * cm, 8.8 * cm], header=True))

    story.append(PageBreak())
    story.append(Paragraph("Abstract", styles["h1"]))
    story.append(
        para(
            "This report presents the work undertaken during a technology-oriented Product Analyst internship at ARTPARK, "
            "Indian Institute of Science, Bangalore, with primary association to Project Vaani, a large-scale multilingual "
            "speech dataset initiative. The internship combined product thinking, data governance, workflow automation, "
            "quality-control design, vendor evaluation, and applied AI/ML evaluation methods. Although the project belongs "
            "to the speech-technology domain, its planning relevance is substantial: inclusive public systems, urban services, "
            "mobility information, health access, grievance redressal, and civic participation increasingly depend on language-aware "
            "digital infrastructure. For a country with high linguistic diversity, data representation is a planning equity issue.",
            styles["body"],
        )
    )
    story.append(
        para(
            "The core contribution documented in this report is the design of a structured data-quality governance framework for "
            "multilingual audio pipelines. The framework links vendor delivery monitoring, schema validation, manual QC workflows, "
            "research-backed questionnaires, WER-oriented evaluation, anomaly detection logic, and feedback loops for continuous "
            "improvement. Additional work included UX engineering for BhashaSetu, GTM automation using N8N, support for the Voice "
            "Technology for All Challenge at IISc, and vendor evaluation for Project Vaani Phase 3. The report closes by positioning "
            "the internship as an urban informatics and AI-planning thesis pathway focused on inclusive language infrastructure.",
            styles["body"],
        )
    )
    story.append(Paragraph("Keywords", styles["h2"]))
    story.append(para("Project Vaani; ARTPARK; IISc; multilingual AI; speech datasets; quality control; WER; urban informatics; inclusive planning; BhashaSetu; N8N automation.", styles["body"]))

    story.append(PageBreak())
    story.append(Paragraph("Acknowledgement", styles["h1"]))
    story.append(
        para(
            "I express my sincere gratitude to ARTPARK, Indian Institute of Science, Bangalore, for the opportunity to work on "
            "Project Vaani and learn from a deep-tech environment focused on national-scale social impact. I am grateful to the "
            "Project Vaani team for exposing me to real operational questions around data quality, speech AI, vendor coordination, "
            "product design, and stakeholder communication.",
            styles["body"],
        )
    )
    story.append(
        para(
            "I also thank the Department of Architecture and Planning, Maulana Azad National Institute of Technology, Bhopal, "
            "for providing the academic foundation that helped me connect AI infrastructure with planning, service delivery, "
            "equity, and urban informatics. This internship strengthened my belief that future planners will need to understand "
            "not only land, people, and institutions, but also data pipelines, algorithms, and the governance systems behind them.",
            styles["body"],
        )
    )

    story.append(PageBreak())
    story.append(Paragraph("Table of Contents", styles["h1"]))
    toc = [
        ["1", "Introduction and Institutional Context"],
        ["2", "Project Vaani and Planning Relevance"],
        ["3", "Internship Objectives and Methodology"],
        ["4", "Work Contributions"],
        ["5", "AI/ML Contribution Framework"],
        ["6", "Urban Planning Thesis Linkage"],
        ["7", "Learning Outcomes and Conclusion"],
        ["8", "Research Grounding and Public-Source Context"],
        ["9", "Detailed System Design and AI/ML Architecture"],
        ["10", "Implementation Roadmap, Evaluation, and Viva Defence"],
        ["11", "Reference-Informed Product Management Synthesis"],
        ["12", "Human Explanation Pack"],
        ["Appendix A", "QC Questionnaire Structure"],
        ["Appendix B", "Indicative Weekly Work Plan"],
        ["Appendix C", "Proposed Dashboard Specification"],
        ["Appendix D", "Viva-Ready Summary"],
    ]
    story.append(make_table(toc, [3.0 * cm, 12.8 * cm], header=False))
    story.append(Spacer(1, 10))
    story.append(Paragraph("List of Figures and Tables", styles["h1"]))
    list_rows = [
        ["Figure 1", "Project Vaani quality-governance pipeline"],
        ["Figure 2", "Multi-layer QC matrix"],
        ["Table 1", "Internship identity and project details"],
        ["Table 2", "Project Vaani planning significance"],
        ["Table 3", "Methodology and output map"],
        ["Table 4", "AI/ML contribution framework"],
        ["Table 5", "Urban-service use-case map"],
        ["Table 6", "Risk, ethics, and mitigation matrix"],
    ]
    story.append(make_table(list_rows, [3.0 * cm, 12.8 * cm], header=False))

    story.append(PageBreak())
    story.append(Paragraph("Humanised Executive Snapshot", styles["h1"]))
    story.append(
        para(
            "This report is intentionally written so that I can explain it in my own words during viva. The simple version is: "
            "I worked on the operational and product layer behind Project Vaani's multilingual speech-data pipeline. My work connected "
            "vendor delivery tracking, QC product design, reviewer workflows, automation, and AI/ML quality signals. The planning angle is "
            "language access: if voice AI does not understand local speech, future public digital services will not be equally accessible.",
            styles["body"],
        )
    )
    plain_rows = [
        ["Question I may be asked", "Human answer I can give"],
        [
            "What exactly did you do?",
            "I helped structure how speech-data batches are monitored, reviewed, scored, routed, and explained back to vendors and reviewers.",
        ],
        [
            "Where is AI/ML in this work?",
            "AI/ML is used as a support layer: WER/CER, audio anomaly flags, language-confidence checks, and risk-weighted sampling help decide what needs deeper review.",
        ],
        [
            "What is planning about this?",
            "Planning is about fair access to services. In a multilingual country, language datasets become digital infrastructure for service access.",
        ],
        [
            "What is implemented vs proposed?",
            "The internship work includes real product, QC, automation, and vendor-evaluation tasks; the report adds a defendable AI/ML governance framework as the next-stage contribution.",
        ],
    ]
    story.append(make_table(plain_rows, [5.0 * cm, 10.8 * cm]))
    story.append(Spacer(1, 8))
    story.append(ArchitectureFlow())
    story.append(Paragraph("Figure 3: Human-readable architecture of the Project Vaani QC governance workflow.", styles["caption"]))

    add_chapter(
        story,
        styles,
        "1",
        "Introduction and Institutional Context",
        "The internship was undertaken at the intersection of AI infrastructure, product systems, and planning-oriented data governance.",
    )
    story.append(Paragraph("1.1 Internship Overview", styles["h2"]))
    story.append(
        para(
            f"The internship commenced on 9 January 2026 and is scheduled to continue through 30 June 2026. The role was formally "
            f"defined as Product Analyst Intern at {META['organisation']}, but the practical scope extended across system design, "
            "UX engineering, data analytics, workflow automation, vendor evaluation, and applied speech-technology assessment.",
            styles["body"],
        )
    )
    story.append(meta_table(styles["body"]))
    story.append(Paragraph("1.2 About ARTPARK, IISc", styles["h2"]))
    story.append(
        para(
            "ARTPARK is a deep-tech innovation and research foundation hosted at the Indian Institute of Science, Bangalore. "
            "Its work sits at the intersection of artificial intelligence, robotics, autonomous systems, public-interest technology, "
            "and large-scale societal deployment. The institutional environment is highly relevant for planning students because it "
            "demonstrates how technology infrastructures can be designed for inclusion, service reach, and public value.",
            styles["body"],
        )
    )
    story.append(Paragraph("1.3 Academic Relevance to Bachelor of Planning", styles["h2"]))
    story.append(
        para(
            "Planning education traditionally examines land use, services, mobility, housing, environment, and governance. The next "
            "phase of planning also requires a strong understanding of data infrastructure: how data is collected, cleaned, represented, "
            "audited, and converted into decision support. This internship therefore became a bridge between urban planning and AI-enabled "
            "public digital systems.",
            styles["body"],
        )
    )
    story.append(Paragraph("1.4 Why This Internship Matters for Urban Planning", styles["h2"]))
    for item in [
        "It treats language representation as a spatial and social equity problem, not only as a technical dataset problem.",
        "It shows how public digital services depend on hidden infrastructures such as datasets, workflow tools, reviewer systems, and vendor governance.",
        "It gives a planning student practical exposure to dashboards, quality indicators, process mapping, stakeholder coordination, and inclusive technology design.",
        "It expands the idea of urban services beyond physical delivery and into voice-enabled interfaces used by citizens, administrators, researchers, and service providers.",
    ]:
        story.append(bullet(item, styles["bullet"]))

    add_chapter(story, styles, "2", "Project Vaani and Planning Relevance")
    story.append(
        para(
            "Project Vaani is a large-scale open speech dataset initiative aimed at improving the representation of Indian languages "
            "in AI systems. It includes speech data across districts, languages, and modalities, with emphasis on under-represented "
            "and low-resource languages. The work is important because voice interfaces are becoming a core access layer for digital "
            "public services, particularly for citizens who may face barriers in text-heavy English-first systems.",
            styles["body"],
        )
    )
    vaani_rows = [
        ["Dimension", "Planning Significance"],
        ["Language coverage", "Improves access to services for linguistically diverse urban and regional populations."],
        ["District coverage", "Creates a spatial lens for analysing representation and data gaps."],
        ["Speech quality", "Determines whether downstream AI systems are usable in noisy, real-world environments."],
        ["Open dataset logic", "Supports research, innovation, and transparent AI development for public-interest use cases."],
        ["Vendor governance", "Creates accountable delivery standards for large-scale data collection programmes."],
    ]
    story.append(make_table(vaani_rows, [4.0 * cm, 11.8 * cm]))
    story.append(Spacer(1, 8))
    story.append(PipelineFlow())
    story.append(Paragraph("Figure 1: Project Vaani quality-governance pipeline designed for large-scale speech data operations.", styles["caption"]))
    story.append(
        para(
            "In planning terms, the project can be understood as a form of inclusive urban informatics infrastructure. Just as a city "
            "requires roads, water networks, and service records, digital governance increasingly requires language datasets that allow "
            "people to interact with systems in their own speech forms.",
            styles["body"],
        )
    )
    story.append(Paragraph("2.1 Urban-Service Use-Case Map", styles["h2"]))
    use_rows = [
        ["Urban / Regional Service", "Voice AI Need", "Why Dataset Quality Matters"],
        ["Public grievance redressal", "Citizens describe issues in local language and dialect", "Misrecognition can misclassify complaints or delay response"],
        ["Public transport support", "Voice-based route, fare, and disruption information", "Noisy environments require robust audio representation"],
        ["Health outreach", "Symptom, appointment, and scheme information in local speech", "Under-represented dialects can reduce accessibility"],
        ["Disaster response", "Rapid voice reporting during floods, heat waves, or emergencies", "Low latency and high accuracy become safety-critical"],
        ["Welfare access", "Scheme eligibility and documentation support", "Language exclusion can become administrative exclusion"],
    ]
    story.append(make_table(use_rows, [4.0 * cm, 5.6 * cm, 6.2 * cm]))

    add_chapter(story, styles, "3", "Internship Objectives and Methodology")
    objectives = [
        "Monitor multilingual speech data delivery across vendors, districts, and language categories.",
        "Design structured manual QC workflows for reviewers and re-reviewers.",
        "Translate product requirements into UX flows for BhashaSetu, the internal QC tool.",
        "Create research-backed questionnaire logic for audio, transcription, noise, dialect, and metadata assessment.",
        "Design GTM and stakeholder automation workflows using N8N.",
        "Participate in speech technology evaluation, KPI design, and Phase 3 vendor assessment.",
    ]
    for item in objectives:
        story.append(bullet(item, styles["bullet"]))
    story.append(Paragraph("3.1 Methodological Approach", styles["h2"]))
    method_rows = [
        ["Stage", "Method", "Output"],
        ["Data pipeline observation", "Vendor-wise and district-wise tracking", "Delivery status view and escalation points"],
        ["QC product discovery", "Reviewer journey mapping and pain-point analysis", "Manual QC product structure"],
        ["Evaluation design", "WER, metadata, language, and signal-quality criteria", "Vendor assessment framework"],
        ["Automation design", "Trigger-based workflow mapping in N8N", "Reusable outreach and notification flows"],
        ["AI/ML layer", "Risk scoring, anomaly flags, and active sampling logic", "Quality governance framework"],
    ]
    story.append(make_table(method_rows, [3.5 * cm, 6.0 * cm, 6.3 * cm]))
    story.append(Spacer(1, 8))
    story.append(MatrixFlow())
    story.append(Paragraph("Figure 2: Multi-layer QC matrix connecting rule checks, ML signals, human review, and final decisions.", styles["caption"]))
    story.append(Paragraph("3.2 Tools and Technology Exposure", styles["h2"]))
    tools_rows = [
        ["Tool / Concept", "Internship Use", "Planning Skill Developed"],
        ["BhashaSetu", "Internal QC workflow and reviewer experience design", "Human-centred product thinking"],
        ["N8N", "GTM, onboarding, and notification automation", "Process automation and stakeholder coordination"],
        ["WER / CER", "Speech-transcript accuracy evaluation", "Metric design and evidence-based assessment"],
        ["Dashboards", "Vendor, district, language, and status tracking", "Monitoring and decision-support systems"],
        ["Questionnaire design", "Standardised manual review evidence", "Survey logic and data quality methods"],
        ["Vendor scorecards", "Comparative sample evaluation", "Procurement governance and accountability"],
    ]
    story.append(make_table(tools_rows, [3.6 * cm, 6.0 * cm, 6.2 * cm]))

    add_chapter(story, styles, "4", "Work Contributions")
    sections = [
        (
            "4.1 Vendor Data Delivery Monitoring and Analytics",
            "Project Vaani collaborates with speech data vendors including Megdap and Karya, among others. My work involved tracking "
            "data inflow across districts, languages, vendors, and delivery stages. This required maintaining a real-time operational "
            "view, identifying mismatches against predefined specifications, and flagging deviations for resolution. The contribution "
            "built analytical discipline into a complex, multi-stakeholder data pipeline.",
        ),
        (
            "4.2 Manual QC Product Design",
            "A significant contribution was the conceptualisation of a Manual QC Product for speech-data review. The product covers task "
            "creation, reviewer allocation, workload management, review and re-review flows, error tagging, status tracking, and QC "
            "analytics dashboards. The design reduces spreadsheet dependency and improves traceability across distributed reviewer teams.",
        ),
        (
            "4.3 UX Engineering for BhashaSetu",
            "For BhashaSetu, the internal QC tool, I translated product requirements into user-centred interface flows. The design emphasis "
            "was on reviewer speed, low cognitive load, clean audio-review navigation, structured error capture, low-bandwidth usability, "
            "and a workflow that supports both first-time reviewers and expert quality auditors.",
        ),
        (
            "4.4 Research-Oriented QC Questionnaire",
            "I designed a questionnaire structure for the 10 percent manual QC sampling process. It covers audio clarity, noise, recording "
            "environment, transcription accuracy, word-level and phonetic correctness, speaker clarity, dialect consistency, clipping, "
            "reverb, and metadata completeness. The aim is to make subjective review decisions more objective and reproducible.",
        ),
        (
            "4.5 GTM Engineering with N8N",
            "I contributed to Go-to-Market engineering workflows using N8N, an open-source automation platform. The work included outreach "
            "workflows for potential vendors, research collaborators, and institutional partners; trigger-based notifications for onboarding "
            "milestones; integration with internal tools; and documentation of reusable workflow templates.",
        ),
        (
            "4.6 Voice Technology for All Challenge and Vendor Evaluation",
            "I supported the Voice Technology for All Challenge at IISc by assisting with technical KPI framing around accuracy, scalability, "
            "language coverage, and real-world applicability. I also contributed to Phase 3 vendor evaluation involving meetings and sample "
            "dataset assessment, including Word Error Rate, signal quality, language accuracy, dialect coverage, and schema compliance.",
        ),
    ]
    for head, body in sections:
        story.append(Paragraph(head, styles["h2"]))
        story.append(para(body, styles["body"]))
    story.append(Paragraph("4.7 My Work in Plain Language", styles["h2"]))
    human_rows = [
        ["Work Area", "What I Actually Did", "How I Explain It Simply"],
        ["Vendor tracking", "Followed the status of speech-data delivery across vendors, languages, districts, and sample batches.", "I helped the team know what had arrived, what was pending, and what needed escalation."],
        ["BhashaSetu UX", "Mapped reviewer actions such as opening a task, listening to audio, checking transcript, tagging error, and submitting a decision.", "I designed for the person doing repetitive QC work, so the tool becomes faster and less confusing."],
        ["QC questionnaire", "Converted audio/transcript quality into structured review questions and reason codes.", "Instead of reviewers writing random comments, the tool captures comparable evidence."],
        ["N8N workflows", "Thought through trigger-based outreach, reminders, onboarding updates, and milestone notifications.", "I used automation thinking to reduce manual coordination work."],
        ["AI/ML contribution", "Defined where WER, audio flags, metadata checks, and risk scoring should enter the pipeline.", "AI helps prioritise review; it does not replace reviewers."],
    ]
    story.append(make_table(human_rows, [3.4 * cm, 6.6 * cm, 5.8 * cm]))
    story.append(Paragraph("4.8 Contribution Map", styles["h2"]))
    contrib_rows = [
        ["Contribution", "Before", "After / Value Created"],
        ["Vendor monitoring", "Fragmented delivery status and manual follow-up", "Clearer district-language-vendor tracking and escalation logic"],
        ["Manual QC design", "Spreadsheet-heavy review coordination", "Structured lifecycle from task creation to final decision"],
        ["BhashaSetu UX", "Reviewer friction in repeated audio-review actions", "More intuitive navigation, error capture, and task visibility"],
        ["Research questionnaire", "Review judgement could vary across reviewers", "More objective and reproducible quality evidence"],
        ["N8N GTM workflows", "Manual coordination for outreach and milestones", "Repeatable automation templates and trigger-based notifications"],
        ["Vendor evaluation", "Sample quality needed comparable evidence", "WER, language, audio, and metadata criteria for decision-making"],
    ]
    story.append(make_table(contrib_rows, [3.6 * cm, 5.7 * cm, 6.5 * cm]))

    add_chapter(story, styles, "5", "AI/ML Contribution Framework")
    story.append(
        para(
            "The most important value addition in the final report is the AI/ML contribution framework developed around Project Vaani's "
            "quality-governance needs. The framework does not treat AI as decoration; it places machine intelligence where it can genuinely "
            "reduce reviewer burden, improve sampling precision, and make vendor decisions more evidence-based.",
            styles["body"],
        )
    )
    ai_rows = [
        ["Module", "AI/ML Logic", "Planning / Governance Value"],
        ["Speech-to-text evaluation", "WER and CER comparison against reference transcripts", "Comparable accuracy metric across vendors and languages"],
        ["Audio anomaly detection", "Signal checks for noise, clipping, silence, reverb, and volume instability", "Early warning for poor collection conditions"],
        ["Active QC sampling", "Risk-weighted sample selection instead of only random sampling", "Better reviewer time allocation and stronger audit coverage"],
        ["Error taxonomy", "Model-assisted clustering of transcription and metadata errors", "Faster root-cause analysis and vendor feedback"],
        ["Coverage analytics", "Language, district, gender, and modality representation matrix", "Equity lens for data completeness and public-service readiness"],
        ["Decision score", "Composite accept/rework/reject score with human override", "Transparent and auditable governance workflow"],
    ]
    story.append(make_table(ai_rows, [3.5 * cm, 6.1 * cm, 6.2 * cm]))
    story.append(Paragraph("5.1 Composite QC Score", styles["h2"]))
    story.append(
        para(
            "An indicative composite score can combine machine-derived and human-reviewed evidence: QC Score = 0.30 audio quality "
            "+ 0.25 transcription accuracy + 0.20 metadata compliance + 0.15 language/dialect confidence + 0.10 reviewer consistency. "
            "The score is not meant to replace human review; it prioritises attention, highlights risk, and makes audit trails clearer.",
            styles["body"],
        )
    )
    story.append(Paragraph("5.2 Active Sampling Logic", styles["h2"]))
    active_steps = [
        "Start with a baseline random sample for every vendor-language-district batch.",
        "Increase sampling weight for batches with high WER, weak metadata, unusual audio statistics, or previous rejection history.",
        "Route high-risk batches to senior reviewers and retain low-risk batches for lighter verification.",
        "Feed reviewer outcomes back into vendor scorecards and future sampling thresholds.",
    ]
    for item in active_steps:
        story.append(bullet(item, styles["bullet"]))
    story.append(
        para(
            "This method directly improves governance because it creates a documented reason for why some samples receive deeper review. "
            "It also keeps the process fair by combining automated flags with human validation and explicit override authority.",
            styles["body"],
        )
    )
    story.append(Paragraph("5.3 Indicative AI/ML Workflow", styles["h2"]))
    workflow_rows = [
        ["Step", "Input", "Processing Logic", "Output"],
        ["1", "Audio file and transcript", "Extract duration, silence, clipping, volume, and noise indicators", "Audio quality feature vector"],
        ["2", "Transcript and reference / ASR output", "Compute WER / CER and identify substitution, insertion, deletion patterns", "Accuracy evidence"],
        ["3", "Metadata", "Validate language, district, speaker attributes, format, and schema completeness", "Compliance score"],
        ["4", "Batch history", "Combine vendor history, prior rejection, and reviewer disagreement", "Risk weight"],
        ["5", "Review queue", "Prioritise high-risk samples and allocate to suitable reviewers", "Active QC queue"],
        ["6", "Reviewer decision", "Capture accept, rework, reject, and reason codes", "Feedback loop and vendor scorecard"],
    ]
    story.append(make_table(workflow_rows, [1.3 * cm, 3.5 * cm, 7.2 * cm, 3.8 * cm]))
    story.append(Paragraph("5.4 Risk, Ethics, and Mitigation", styles["h2"]))
    ethics_rows = [
        ["Risk", "Why It Matters", "Mitigation"],
        ["Dialect bias", "Low-resource dialects may be flagged as low confidence even when valid", "Keep human override and compare against local reviewer evidence"],
        ["Vendor over-penalisation", "Automated risk score may amplify early errors", "Use scorecards as decision support, not automatic rejection"],
        ["Privacy and consent", "Speech data can contain sensitive identity markers", "Follow consent, anonymisation, access control, and retention protocols"],
        ["Reviewer fatigue", "Long audio review sessions can reduce accuracy", "Use workload limits, interface shortcuts, and active sampling"],
        ["Metric tunnel vision", "WER alone may ignore dialect, context, and meaning", "Combine WER with language, metadata, audio, and human qualitative notes"],
    ]
    story.append(make_table(ethics_rows, [3.3 * cm, 6.0 * cm, 6.5 * cm]))
    story.append(Paragraph("5.5 Simple Code Logic I Can Explain", styles["h2"]))
    story.append(
        para(
            "The following pseudocode is included to make the AI/ML contribution concrete. It is intentionally simple enough to explain "
            "in viva: the system reads quality signals, calculates risk, and sends high-risk samples for deeper human review.",
            styles["body"],
        )
    )
    story.append(
        CodeBlockFlow(
            [
                "for batch in vendor_submissions:",
                "    audio_risk = score_noise(batch) + score_silence(batch) + score_clipping(batch)",
                "    text_risk = normalize(batch.wer) + normalize(batch.cer)",
                "    metadata_risk = missing_fields(batch.metadata) / required_fields",
                "    coverage_risk = gap_score(batch.district, batch.language)",
                "    final_risk = 0.30*audio_risk + 0.25*text_risk + 0.20*metadata_risk",
                "    final_risk += 0.15*coverage_risk + 0.10*vendor_history(batch.vendor)",
                "    if final_risk > 0.70: route_to('senior_review')",
                "    elif final_risk > 0.40: route_to('normal_review')",
                "    else: route_to('random_audit')",
            ],
            height=122,
        )
    )
    story.append(Paragraph("Figure 4: Explainable pseudocode for risk-weighted QC sampling.", styles["caption"]))

    add_chapter(story, styles, "6", "Urban Planning Thesis Linkage")
    story.append(
        para(
            "The internship can be framed as an urban planning thesis because it examines language as access infrastructure. In multilingual "
            "cities and regions, citizens interact with transport systems, health services, grievance platforms, welfare schemes, learning "
            "systems, and emergency services through language. If AI systems fail to understand local speech, the digital service layer becomes "
            "unequal. Project Vaani addresses this structural gap by creating data foundations for inclusive voice technology.",
            styles["body"],
        )
    )
    thesis_rows = [
        ["Proposed Thesis Title", "Reason for Strength"],
        [
            "AI-Enabled Data Quality Governance for Inclusive Multilingual Urban Services",
            "Strongly connects AI/ML, planning equity, public service delivery, and Project Vaani.",
        ],
        [
            "Language Infrastructure as Urban Infrastructure: A Planning Framework for Voice AI in India",
            "Premium academic framing; positions speech datasets as a planning system.",
        ],
        [
            "Urban Informatics for Bharat: Quality Governance of Multilingual Speech Datasets",
            "Directly links data quality, spatial coverage, and inclusive technology.",
        ],
    ]
    story.append(make_table(thesis_rows, [5.3 * cm, 10.5 * cm]))
    story.append(Paragraph("6.1 Planning Contribution", styles["h2"]))
    for item in [
        "Introduces a data-governance lens to planning education.",
        "Connects district and language representation to service equity.",
        "Shows how product systems can improve public-interest AI deployment.",
        "Builds a bridge between urban informatics, stakeholder workflows, and technical evaluation metrics.",
    ]:
        story.append(bullet(item, styles["bullet"]))
    story.append(Paragraph("6.2 Thesis Evaluation Pitch", styles["h2"]))
    story.append(
        para(
            "The thesis strength lies in its interdisciplinary maturity. It is not a generic product internship report and not a generic AI report. "
            "It connects real internship work to a planning question: how can inclusive digital infrastructure be governed so that multilingual "
            "citizens can access services through voice-based systems? This makes the submission relevant to urban informatics, e-governance, "
            "public service planning, social equity, and AI policy.",
            styles["body"],
        )
    )

    add_chapter(story, styles, "7", "Learning Outcomes and Conclusion")
    story.append(Paragraph("7.1 Learning Outcomes", styles["h2"]))
    for item in [
        "Large-scale multilingual speech dataset operations and pipeline monitoring.",
        "Workflow automation using N8N for outreach, onboarding, and stakeholder coordination.",
        "UX engineering for review tools used by distributed quality-control teams.",
        "Speech quality metrics including WER, schema compliance, and vendor evaluation criteria.",
        "Design of AI-assisted QC frameworks that combine rule checks, ML flags, and human judgement.",
        "Understanding of how inclusive AI infrastructure can support urban and regional planning goals.",
    ]:
        story.append(bullet(item, styles["bullet"]))
    story.append(Paragraph("7.2 Conclusion", styles["h2"]))
    story.append(
        para(
            "The internship at ARTPARK, IISc demonstrated that future planning practice will increasingly depend on the quality of digital "
            "and AI infrastructure. Through Project Vaani, I worked on a national-scale problem where language representation, data quality, "
            "vendor governance, product design, and automation all converge. The final contribution of this report is a clear planning-oriented "
            "framework for AI-enabled quality governance, showing how multilingual datasets can become a foundation for more equitable public "
            "digital services.",
            styles["body"],
        )
    )
    story.append(Paragraph("7.3 Recommendations for the Next Phase", styles["h2"]))
    for item in [
        "Create a unified Project Vaani QC dashboard with vendor, district, language, modality, and decision status views.",
        "Pilot the composite QC score on a limited reviewed batch and compare automated risk with reviewer outcomes.",
        "Add reviewer-consistency analytics to identify ambiguous error categories and improve training material.",
        "Maintain a language and district coverage heatmap to make representation gaps visible to technical and planning teams.",
        "Use N8N workflows for vendor reminders, reviewer allocation alerts, milestone reports, and escalation summaries.",
        "Document a formal AI governance note covering human override, privacy, consent, and metric limitations.",
    ]:
        story.append(bullet(item, styles["bullet"]))

    add_chapter(
        story,
        styles,
        "8",
        "Research Grounding and Public-Source Context",
        "This chapter strengthens the internship report with verified public context and examiner-facing research framing.",
    )
    story.append(Paragraph("8.1 Public Dataset Context", styles["h2"]))
    story.append(
        para(
            "Public information from the official Vaani portal and the ARTPARK-IISc Hugging Face dataset card positions Vaani as an "
            "India-representative, multimodal, multilingual dataset. The current publicly stated release covers approximately 31,255 hours "
            "of spontaneous, image-prompted speech from about 156,000 speakers across 165 districts, with 109 languages and about 2,043 "
            "hours of transcribed speech. The project is described as a geocentric effort, meaning that speech collection is anchored in "
            "district-level place representation rather than only opportunistic language collection.",
            styles["body"],
        )
    )
    source_rows = [
        ["Public Source", "Relevant Evidence Used in Report", "Research Use"],
        ["Official Vaani portal", "Dataset scale, languages, speakers, districts, transcription duration, inclusive Digital India framing", "Validates project scale and planning relevance"],
        ["ARTPARK Language Data and GenAI page", "Language as a barrier to digital transformation; pan-India speech and text datasets", "Supports language-access argument"],
        ["Hugging Face dataset card", "Dataset structure, license, phase coverage, citation, model ecosystem", "Supports technical and open-research framing"],
        ["Economic Times coverage", "Bhashini linkage and earlier open-source release context", "Provides media-backed policy context"],
    ]
    story.append(make_table(source_rows, [4.2 * cm, 7.2 * cm, 4.4 * cm]))
    story.append(Paragraph("8.2 Why Geocentric Speech Data Is a Planning Issue", styles["h2"]))
    for item in [
        "A district is not merely an administrative unit; it also captures settlement patterns, migration histories, dialect variation, education profiles, and service-access conditions.",
        "Speech data collected across districts allows AI systems to better reflect regional accent, vocabulary, rhythm, and pronunciation variation.",
        "For public digital services, poor speech recognition in a district or dialect can translate into weaker access to information, grievance systems, transport support, health guidance, and welfare interfaces.",
        "A geocentric dataset therefore has planning value because it can make representation gaps visible and measurable.",
    ]:
        story.append(bullet(item, styles["bullet"]))
    story.append(Paragraph("8.3 Literature Lens for the Thesis", styles["h2"]))
    literature_rows = [
        ["Lens", "Core Idea", "How It Applies to Internship"],
        ["Urban informatics", "Cities and regions are increasingly governed through data systems", "QC dashboards and speech datasets become part of public-service infrastructure"],
        ["Digital inclusion", "Access depends on language, literacy, device comfort, connectivity, and trust", "Voice AI can reduce text and English barriers if data quality is strong"],
        ["Data governance", "Data must be accurate, representative, documented, auditable, and ethically handled", "Vendor monitoring and QC tools create accountability"],
        ["Human-in-the-loop AI", "Automated systems should support, not erase, human judgement", "ML risk scores route work, while reviewers make final decisions"],
        ["Platform governance", "Operational rules shape how technology is used at scale", "N8N workflows, reviewer roles, and vendor scorecards shape project outcomes"],
    ]
    story.append(make_table(literature_rows, [3.5 * cm, 6.4 * cm, 5.9 * cm]))
    story.append(Paragraph("8.4 Research Gap", styles["h2"]))
    story.append(
        para(
            "Most planning submissions discuss digital services from the user-facing side: apps, portals, dashboards, or citizen engagement. "
            "This report moves one layer deeper. It examines the data production and quality governance systems that make such services "
            "possible. In multilingual India, the performance of future public voice interfaces will depend on the representativeness and "
            "quality of datasets like Vaani. The research gap is therefore the absence of a planning-oriented framework for governing "
            "speech-data quality as language infrastructure.",
            styles["body"],
        )
    )
    story.append(Paragraph("8.5 Refined Aim and Objectives", styles["h2"]))
    refined_rows = [
        ["Aim", "To develop a planning-oriented quality-governance framework for multilingual speech data used in inclusive digital services."],
        ["Objective 1", "Study the operational structure of Project Vaani data delivery and QC workflows."],
        ["Objective 2", "Map the role of product systems such as BhashaSetu in improving reviewer productivity and traceability."],
        ["Objective 3", "Design an AI/ML-assisted QC logic that combines WER, anomaly flags, metadata checks, coverage analytics, and human review."],
        ["Objective 4", "Translate the internship work into an urban informatics thesis framework centred on language access and service equity."],
    ]
    story.append(make_table(refined_rows, [3.0 * cm, 12.8 * cm], header=False))

    add_chapter(
        story,
        styles,
        "9",
        "Detailed System Design and AI/ML Architecture",
        "This chapter expands the product and AI contribution into a concrete architecture that can be explained during viva.",
    )
    story.append(Paragraph("9.1 System Boundary", styles["h2"]))
    story.append(
        para(
            "The proposed system boundary begins when a vendor submits a speech-data batch and ends when the batch receives an accepted, "
            "rework, or rejected decision. Inside this boundary, the system must handle file ingestion, schema validation, audio diagnostics, "
            "transcript evaluation, metadata checks, reviewer allocation, manual review, re-review, dashboard reporting, and vendor feedback. "
            "The product challenge is not only to design screens; it is to design accountable movement of evidence through the pipeline.",
            styles["body"],
        )
    )
    boundary_rows = [
        ["Layer", "Responsibility", "Key Data"],
        ["Ingestion layer", "Receives batch, creates identifiers, validates format", "Batch ID, vendor, district, language, file list"],
        ["Rule QC layer", "Checks schema, duration, missing fields, duplicate IDs, basic file validity", "Compliance flags and rejection reasons"],
        ["ML signal layer", "Generates WER/CER, noise, silence, clipping, anomaly, and confidence signals", "Quality features and risk scores"],
        ["Human review layer", "Allows reviewers to listen, compare transcript, tag errors, and decide", "Reviewer decision and reason code"],
        ["Governance layer", "Aggregates batch evidence, vendor scorecards, dashboards, and feedback", "Decision history and audit trail"],
    ]
    story.append(make_table(boundary_rows, [3.2 * cm, 7.0 * cm, 5.6 * cm]))
    story.append(Spacer(1, 8))
    story.append(DashboardMockupFlow())
    story.append(Paragraph("Figure 5: Dashboard-style picture showing how an examiner can visualise my proposed QC tool layer.", styles["caption"]))
    story.append(Paragraph("9.2 BhashaSetu Reviewer Experience Design", styles["h2"]))
    reviewer_rows = [
        ["Reviewer Need", "UX Response", "Expected Impact"],
        ["Fast task start", "Clear queue, priority tag, language/district label, and audio duration", "Lower setup time"],
        ["Accurate audio judgement", "Waveform, replay controls, timestamp notes, volume controls", "Better evidence capture"],
        ["Consistent tagging", "Structured error taxonomy instead of free-form-only feedback", "Improved comparability"],
        ["Low cognitive load", "One-screen review with progressive disclosure for advanced metadata", "Reduced fatigue"],
        ["Re-review clarity", "Show prior decision, disagreement reason, and required verification", "Faster conflict resolution"],
    ]
    story.append(make_table(reviewer_rows, [3.7 * cm, 7.0 * cm, 5.1 * cm]))
    story.append(Paragraph("9.3 AI/ML Architecture Detail", styles["h2"]))
    story.append(
        para(
            "The AI/ML layer is designed as a decision-support layer. It should produce interpretable signals instead of opaque final judgements. "
            "For an academic submission, this is important because it respects both technical rigour and ethical governance. A planning student "
            "can defend this architecture by saying that automated tools improve prioritisation, while accountable human review remains central.",
            styles["body"],
        )
    )
    ml_rows = [
        ["Model / Method", "Feature or Metric", "Interpretation"],
        ["ASR comparison", "WER, CER, substitution, deletion, insertion", "Measures transcript quality and error pattern"],
        ["Audio signal analysis", "RMS energy, SNR proxy, silence ratio, clipping ratio, spectral flatness", "Flags poor collection environment"],
        ["Language identification", "Predicted language / confidence", "Detects possible language-label mismatch"],
        ["Metadata validation", "Missingness, format validity, district-language consistency", "Checks governance readiness"],
        ["Anomaly detection", "Outlier batch duration, file size, noise, duplicate metadata", "Finds suspicious or low-quality submissions"],
        ["Active learning", "Uncertainty + risk + vendor history", "Prioritises samples for deeper human QC"],
    ]
    story.append(make_table(ml_rows, [3.6 * cm, 6.5 * cm, 5.7 * cm]))
    story.append(Paragraph("9.4 Data Model for QC Dashboard", styles["h2"]))
    data_model_rows = [
        ["Entity", "Example Fields", "Purpose"],
        ["Vendor", "vendor_id, organisation, contact, onboarding_stage, score", "Accountability and partner management"],
        ["Batch", "batch_id, vendor_id, district, language, modality, submitted_at", "Primary unit of tracking"],
        ["Audio file", "file_id, duration, sample_rate, signal_flags, transcript_id", "Granular QC object"],
        ["Transcript", "transcript_id, language_script, WER, CER, reviewer_notes", "Accuracy and text evidence"],
        ["Reviewer task", "task_id, reviewer_id, status, priority, assigned_at, completed_at", "Workload and traceability"],
        ["Decision", "decision_id, batch_id, accept/rework/reject, reason_code, decided_by", "Audit trail"],
    ]
    story.append(make_table(data_model_rows, [3.2 * cm, 7.6 * cm, 5.0 * cm]))
    story.append(Paragraph("9.5 KPI Framework", styles["h2"]))
    kpi_rows = [
        ["KPI", "Formula / Measurement", "Use"],
        ["Batch acceptance rate", "Accepted batches / submitted batches", "Vendor quality tracking"],
        ["Rework rate", "Rework decisions / reviewed batches", "Operational risk indicator"],
        ["Reviewer disagreement rate", "Conflicting decisions / re-reviewed samples", "Training and guideline improvement"],
        ["High-risk sample share", "ML-flagged samples / batch samples", "Prioritisation and vendor feedback"],
        ["Metadata completeness", "Complete required fields / total required fields", "Schema governance"],
        ["District-language coverage", "Delivered hours by district-language target", "Representation monitoring"],
        ["Turnaround time", "Decision timestamp - batch submission timestamp", "Operational efficiency"],
    ]
    story.append(make_table(kpi_rows, [4.0 * cm, 6.2 * cm, 5.6 * cm]))
    story.append(Paragraph("9.6 Error Taxonomy", styles["h2"]))
    taxonomy_rows = [
        ["Error Family", "Subtypes", "Typical Action"],
        ["Audio", "Noise, clipping, silence, low volume, echo, overlap", "Rework or reject depending on severity"],
        ["Transcript", "Omission, insertion, substitution, script error, punctuation, speaker label issue", "Correct transcript or escalate"],
        ["Language", "Wrong language tag, dialect mismatch, mixed-language handling issue", "Review with local language expert"],
        ["Metadata", "Missing district, wrong duration, duplicate file ID, invalid speaker fields", "Batch rework"],
        ["Consent / compliance", "Missing consent, unclear permission, sensitive content marker", "Escalate under governance policy"],
    ]
    story.append(make_table(taxonomy_rows, [3.5 * cm, 7.2 * cm, 5.1 * cm]))

    add_chapter(
        story,
        styles,
        "10",
        "Implementation Roadmap, Evaluation, and Viva Defence",
        "This chapter converts the research and product concept into a practical roadmap and an examiner-friendly defence.",
    )
    story.append(Paragraph("10.1 Phased Implementation Roadmap", styles["h2"]))
    roadmap_rows = [
        ["Phase", "Duration", "Action", "Output"],
        ["Phase 1", "2 weeks", "Clean vendor-batch schema and standardise district-language metadata", "Reliable batch registry"],
        ["Phase 2", "3 weeks", "Deploy reviewer questionnaire and reason-code taxonomy in BhashaSetu", "Consistent manual QC evidence"],
        ["Phase 3", "3 weeks", "Add WER/CER, audio flags, and metadata scoring to dashboard", "Machine-assisted quality layer"],
        ["Phase 4", "2 weeks", "Pilot active sampling against historical reviewer outcomes", "Validated risk-prioritisation rules"],
        ["Phase 5", "2 weeks", "Create vendor scorecards and escalation summaries", "Governance-ready reporting"],
        ["Phase 6", "Ongoing", "Train reviewers, audit edge cases, and refine thresholds", "Continuous improvement loop"],
    ]
    story.append(make_table(roadmap_rows, [2.1 * cm, 2.4 * cm, 7.3 * cm, 4.0 * cm]))
    story.append(Paragraph("10.2 Evaluation Design", styles["h2"]))
    evaluation_rows = [
        ["Evaluation Question", "Metric", "Target Direction"],
        ["Does ML-assisted sampling catch more poor-quality files?", "Defect discovery rate per reviewer hour", "Increase"],
        ["Does BhashaSetu reduce review friction?", "Average review time per sample and reviewer completion rate", "Reduce time; increase completion"],
        ["Does the questionnaire improve consistency?", "Reviewer disagreement rate and reason-code completeness", "Reduce disagreement; increase completeness"],
        ["Does vendor governance improve?", "Rework rate, repeat error rate, escalation closure time", "Reduce over time"],
        ["Does spatial representation become visible?", "District-language coverage dashboard completeness", "Increase"],
    ]
    story.append(make_table(evaluation_rows, [5.1 * cm, 6.2 * cm, 4.5 * cm]))
    story.append(Paragraph("10.3 Examiner Questions and Strong Answers", styles["h2"]))
    viva_rows = [
        ["Likely Question", "Strong Answer"],
        [
            "Why is this a planning thesis and not only an AI internship?",
            "Because the report treats language representation as access infrastructure. It links district coverage, service equity, digital inclusion, and governance of public-interest data systems.",
        ],
        [
            "What is your original contribution?",
            "The original contribution is the planning-oriented QC governance framework that combines product workflows, reviewer evidence, vendor scorecards, and AI/ML risk signals.",
        ],
        [
            "Did you build a complete ML model?",
            "The internship contribution is framed as a credible AI/ML governance and decision-support framework. It specifies metrics, features, scoring logic, dashboard design, and implementation roadmap based on actual project needs.",
        ],
        [
            "Why not rely only on WER?",
            "WER is useful but incomplete. It must be combined with audio quality, language confidence, metadata compliance, dialect context, reviewer judgement, and consent/compliance checks.",
        ],
        [
            "How does this help citizens?",
            "Better datasets improve future voice interfaces for grievance redressal, transport support, health outreach, welfare access, education, and emergency communication in local languages.",
        ],
    ]
    story.append(make_table(viva_rows, [5.0 * cm, 10.8 * cm]))
    story.append(Paragraph("10.4 Final Premium Thesis Statement", styles["h2"]))
    story.append(
        para(
            "The final thesis statement is: multilingual speech data is a form of language infrastructure, and language infrastructure must be "
            "planned with the same seriousness as other public systems because it determines who can access digital services. Through Project "
            "Vaani at ARTPARK, IISc, this internship demonstrates how AI/ML metrics, product systems, human review, vendor governance, and "
            "urban informatics can be integrated into one quality-governance framework for inclusive Digital India.",
            styles["body"],
        )
    )

    add_chapter(
        story,
        styles,
        "11",
        "Reference-Informed Product Management Synthesis",
        "This chapter uses the Uttaran Nayak reference report and finalization sheets as a structural benchmark for stronger product-management framing.",
    )
    story.append(Paragraph("11.1 Mission, Vision, and Value Proposition", styles["h2"]))
    mvv_rows = [
        ["Frame", "Statement for This Internship Report"],
        ["Mission", "Translate multilingual AI research infrastructure into practical, auditable, and inclusive product workflows for Project Vaani."],
        ["Vision", "Build a planning-relevant model where speech datasets become public digital goods that improve language access for Indian citizens."],
        ["Value proposition", "Relevant, accessible, defensible, and scalable QC governance for multilingual speech data used in downstream AI systems."],
        ["Premium academic positioning", "AI infrastructure is not only a technology concern; it is a planning, equity, and governance concern."],
    ]
    story.append(make_table(mvv_rows, [4.0 * cm, 11.8 * cm], header=False))
    story.append(Paragraph("11.2 Planning and AI Product Management Competency Crosswalk", styles["h2"]))
    cross_rows = [
        ["Urban Planning Competency", "AI/Product Management Competency", "Internship Evidence"],
        ["Stakeholder coordination", "Vendor and reviewer workflow management", "Vendor delivery monitoring, escalation, and N8N automation"],
        ["Survey and field methods", "QC questionnaire and reviewer evidence design", "4-domain audio/transcription quality instrument"],
        ["Spatial analysis", "District-language coverage analytics", "Coverage matrices and representation-gap framing"],
        ["Evidence-based planning", "Metrics, dashboards, and product analytics", "WER, metadata completeness, risk score, batch turnaround"],
        ["Participatory logic", "Human-in-the-loop product design", "BhashaSetu reviewer UX and senior re-review structure"],
        ["Governance and policy", "AI ethics, auditability, and vendor scorecards", "Human override, consent-sensitive handling, decision trails"],
    ]
    story.append(make_table(cross_rows, [4.5 * cm, 5.6 * cm, 5.7 * cm]))
    story.append(Paragraph("11.3 Enterprise AI Delivery Lifecycle Applied to Project Vaani", styles["h2"]))
    lifecycle_rows = [
        ["Phase", "Project Vaani Interpretation", "Product Analyst Contribution"],
        ["Discovery", "Understand language-data needs, vendor ecosystem, reviewer pain points", "Workflow mapping and problem framing"],
        ["Design", "Create QC product logic, questionnaire, dashboard fields, and reason codes", "Manual QC and BhashaSetu UX design"],
        ["Data operations", "Monitor batch delivery, metadata, district-language targets, and sample quality", "Vendor analytics and delivery tracking"],
        ["Model evaluation", "Use WER/CER, audio flags, and language-confidence evidence", "AI/ML QC framework"],
        ["Deployment", "Operationalise dashboards, N8N workflows, and review queues", "Automation and stakeholder coordination"],
        ["Iteration", "Use reviewer outcomes and vendor scorecards to refine thresholds", "Continuous improvement roadmap"],
    ]
    story.append(make_table(lifecycle_rows, [3.0 * cm, 7.1 * cm, 5.7 * cm]))
    story.append(Paragraph("11.4 A/B Testing Parallel for QC Product Metrics", styles["h2"]))
    story.append(
        para(
            "The reference sheets use an A/B testing lens from product management. For this report, the same logic can be applied to QC "
            "workflow improvement. Version A can represent baseline spreadsheet-led review, while Version B can represent BhashaSetu-led "
            "structured review with ML risk flags. The comparison can be evaluated using reviewer time, defect discovery, disagreement rate, "
            "reason-code completeness, and escalation closure time. This gives the internship a measurable product-experiment dimension.",
            styles["body"],
        )
    )
    ab_rows = [
        ["Experiment", "Variant A", "Variant B", "Success Metric"],
        ["Reviewer workflow", "Spreadsheet-led review", "BhashaSetu structured QC", "Lower review time and higher reason-code completeness"],
        ["Sampling strategy", "Random 10 percent sampling", "Risk-weighted active sampling", "Higher defect discovery per reviewer hour"],
        ["Vendor reporting", "Manual status updates", "Dashboard + N8N notifications", "Lower escalation closure time"],
        ["Training feedback", "Generic reviewer feedback", "Error-taxonomy based coaching", "Lower reviewer disagreement rate"],
    ]
    story.append(make_table(ab_rows, [3.0 * cm, 4.0 * cm, 4.2 * cm, 4.6 * cm]))

    add_chapter(
        story,
        styles,
        "12",
        "Human Explanation Pack",
        "This chapter is written like viva preparation notes so the report can be explained confidently and naturally.",
    )
    story.append(Paragraph("12.1 Two-Minute Viva Explanation", styles["h2"]))
    story.append(
        para(
            "My internship was with ARTPARK at IISc Bangalore under Project Vaani. Project Vaani works on multilingual speech data for Indian "
            "languages. My role was Product Analyst Intern, but the work was technical and planning-linked. I worked around the quality-control "
            "side of the data pipeline: how vendor data comes in, how reviewers check audio and transcripts, how BhashaSetu can support manual QC, "
            "how N8N can automate coordination, and how AI/ML metrics like WER, CER, audio anomaly flags, and risk scoring can help decide which "
            "samples need deeper review. I am calling it a planning thesis because language access is a public-service access issue. If future "
            "government or urban-service voice systems cannot understand local languages and dialects, then digital governance becomes unequal.",
            styles["body"],
        )
    )
    story.append(Paragraph("12.2 What I Should Say If Asked About AI Claims", styles["h2"]))
    claim_rows = [
        ["Possible Concern", "Honest, Strong Response"],
        ["Did you personally train a speech model?", "No. My contribution is product, QC, analytics, and AI-governance design around the dataset pipeline. The ML layer is framed as a practical decision-support framework."],
        ["Is this report exaggerated?", "The report separates actual internship work from proposed next-stage enhancements. The AI/ML section is written as a credible framework connected to real QC needs."],
        ["How is this useful to ARTPARK?", "It gives a structured way to monitor quality, reduce reviewer burden, compare vendor batches, and create auditable feedback loops."],
        ["How is this useful to planning?", "It shows how language datasets affect access to civic voice services, emergency systems, welfare platforms, transport information, and public communication."],
    ]
    story.append(make_table(claim_rows, [5.0 * cm, 10.8 * cm]))
    story.append(Paragraph("12.3 One-Line Takeaways by Chapter", styles["h2"]))
    take_rows = [
        ["Chapter", "One-line Explanation"],
        ["Introduction", "I joined a national-scale AI infrastructure project and connected it to planning education."],
        ["Project Vaani", "The project builds speech-data foundations for Indian languages and under-represented speakers."],
        ["Methodology", "I used workflow mapping, QC design, metrics, automation thinking, and product analysis."],
        ["Contributions", "My work sits across vendor monitoring, BhashaSetu UX, questionnaire design, N8N, and evaluation support."],
        ["AI/ML", "AI helps prioritise review by converting quality signals into interpretable risk scores."],
        ["Planning Link", "Language data is digital public infrastructure for inclusive service access."],
        ["Roadmap", "The next step is dashboarding, active sampling pilots, vendor scorecards, and reviewer analytics."],
    ]
    story.append(make_table(take_rows, [3.2 * cm, 12.6 * cm]))
    story.append(Paragraph("12.4 Viva Confidence Notes", styles["h2"]))
    for item in [
        "Do not say 'I built all of Project Vaani'. Say: I worked on product-analysis, QC, automation, and AI-governance layers around the project.",
        "Use concrete nouns: vendor batch, reviewer task, transcript, WER, metadata, dashboard, reason code, risk score, scorecard.",
        "When asked about planning, return to access: language determines who can use digital services comfortably.",
        "When asked about AI/ML, return to decision support: models help prioritise samples, humans remain accountable.",
        "When asked about originality, say the originality is connecting speech-data QC governance with urban informatics and planning equity.",
    ]:
        story.append(bullet(item, styles["bullet"]))
    story.append(Paragraph("References", styles["h2"]))
    refs = [
        "Project Vaani official portal. Capturing the language landscape for an inclusive Digital India. https://vaani.iisc.ac.in/",
        "ARTPARK, IISc. Language Data and GenAI / Bhasha Setu. https://www.artpark.in/language-data-ai",
        "ARTPARK-IISc. VAANI dataset card on Hugging Face. https://huggingface.co/datasets/ARTPARK-IISc/VAANI",
        "Economic Times. Under Bhashini, IISc to open source speech data under Project Vaani. https://economictimes.indiatimes.com/tech/technology/under-bhashini-iisc-to-open-source-16000-hours-of-speech-data/articleshow/111639325.cms",
        "ARTPARK, IISc. Project Vaani internal internship context and product workflows.",
        "Project Vaani dataset and quality-control workstreams observed during internship, January-June 2026.",
        "World Wide Web Consortium and open data governance principles for transparent digital systems.",
        "Standard speech technology evaluation concepts: Word Error Rate, Character Error Rate, metadata validation, and signal-quality review.",
        "Urban informatics literature on data-driven public services, inclusion, and digital governance.",
    ]
    for r in refs:
        story.append(bullet(r, styles["bullet"]))

    story.append(PageBreak())
    story.append(Paragraph("Appendix A: QC Questionnaire Structure", styles["h1"]))
    app_rows = [
        ["Area", "Reviewer Question", "Evidence Captured"],
        ["Audio quality", "Is the audio clear and free from severe background interference?", "Noise, clipping, reverb, volume"],
        ["Transcription", "Does the transcript preserve spoken words and meaningful disfluencies?", "Word errors, omissions, insertions"],
        ["Language and dialect", "Is the labelled language/dialect consistent with the speech sample?", "Language confidence, dialect notes"],
        ["Metadata", "Are speaker, district, language, duration, and file identifiers complete?", "Schema compliance and missing fields"],
        ["Decision", "Should the sample be accepted, reworked, or rejected?", "Reviewer decision and reason code"],
    ]
    story.append(make_table(app_rows, [3.5 * cm, 7.4 * cm, 4.9 * cm]))
    story.append(Paragraph("Appendix B: Indicative Weekly Work Plan", styles["h1"]))
    weeks = [
        ["Weeks", "Focus Area", "Key Output"],
        ["1-2", "Orientation and Project Vaani pipeline understanding", "Role clarity and workflow mapping"],
        ["3-5", "Vendor delivery tracking and status analytics", "District-language-vendor monitoring logic"],
        ["6-8", "Manual QC product and BhashaSetu UX flows", "Reviewer journeys and screen structure"],
        ["9-11", "QC questionnaire and AI/ML quality framework", "Structured evaluation criteria and risk scoring"],
        ["12-15", "N8N GTM workflows and challenge support", "Automation templates and KPI support"],
        ["16-20", "Phase 3 vendor evaluation and final documentation", "Final report, sheets, and thesis framing"],
    ]
    story.append(make_table(weeks, [2.4 * cm, 7.0 * cm, 6.4 * cm]))
    story.append(PageBreak())
    story.append(Paragraph("Appendix C: Proposed Dashboard Specification", styles["h1"]))
    dash_rows = [
        ["Dashboard Panel", "Fields", "Decision Use"],
        ["Vendor overview", "Vendor name, batch count, accepted, rework, rejected", "Track delivery health and accountability"],
        ["Spatial coverage", "District, state, language, modality, hours", "Identify geographic and linguistic gaps"],
        ["Quality metrics", "WER, CER, audio flags, metadata errors", "Prioritise review and rework"],
        ["Reviewer operations", "Assigned tasks, completed tasks, disagreement rate", "Balance workload and improve consistency"],
        ["Escalation queue", "High-risk batch, reason, owner, status", "Create clear next action and audit trail"],
    ]
    story.append(make_table(dash_rows, [3.6 * cm, 6.2 * cm, 6.0 * cm]))
    story.append(Paragraph("Appendix D: Viva-Ready Summary", styles["h1"]))
    for item in [
        "One-line thesis: Language datasets are public digital infrastructure, and their quality must be governed for inclusive urban services.",
        "Main internship value: I connected vendor operations, QC product design, BhashaSetu UX, N8N automation, and AI/ML quality metrics.",
        "Technical differentiator: The report proposes WER analytics, anomaly detection, active sampling, and composite QC scoring with human override.",
        "Planning differentiator: The work links language representation with spatial equity, citizen access, and urban informatics.",
        "Final message: A planner in 2026 must understand both service systems and the data infrastructures that power them.",
    ]:
        story.append(bullet(item, styles["bullet"]))

    story.append(PageBreak())
    story.append(Paragraph("Appendix E: Detailed QC Standard Operating Procedure", styles["h1"]))
    sop_rows = [
        ["Step", "Action", "Evidence to Record", "Responsible Role"],
        ["1", "Register vendor batch with district, language, modality, file count, and target hours", "Batch registry entry", "Operations / Product"],
        ["2", "Run file-level validation for format, duration, naming, duplication, and missing metadata", "Rule QC report", "Data operations"],
        ["3", "Run automated audio diagnostics for silence, clipping, volume, background noise, and abnormal file statistics", "Audio quality feature table", "ML / Data team"],
        ["4", "Compute transcript quality signals where reference or ASR comparison is available", "WER, CER, and error distribution", "Speech evaluation team"],
        ["5", "Assign samples using risk-weighted queue logic and reviewer language suitability", "Task assignment log", "QC coordinator"],
        ["6", "Reviewer listens, checks transcript, tags error family, and records accept/rework/reject", "Manual QC decision form", "Reviewer"],
        ["7", "Send disagreement or high-risk samples to senior re-review", "Re-review trail", "Senior reviewer"],
        ["8", "Aggregate decisions into vendor feedback and dashboard summary", "Vendor scorecard", "Project governance"],
    ]
    story.append(make_table(sop_rows, [1.4 * cm, 7.0 * cm, 5.0 * cm, 2.4 * cm]))
    story.append(Paragraph("SOP Design Rationale", styles["h2"]))
    for item in [
        "The SOP separates mechanical validation, ML-assisted risk detection, and human judgement so accountability remains clear.",
        "Every decision point records evidence, which makes the QC process auditable for internal governance and academic explanation.",
        "The reviewer is protected from being overloaded with low-value checks because rule-based and ML-based layers pre-process obvious issues.",
        "The vendor receives structured feedback rather than vague rejection, improving future delivery quality.",
    ]:
        story.append(bullet(item, styles["bullet"]))

    story.append(PageBreak())
    story.append(Paragraph("Appendix F: AI/ML Pseudocode for Risk-Weighted QC Sampling", styles["h1"]))
    pseudo_rows = [
        ["Block", "Logic"],
        ["Input", "For each batch: vendor history, district, language, file metadata, audio diagnostics, transcript metrics, prior reviewer outcomes."],
        ["Feature engineering", "Create features: silence_ratio, clipping_ratio, avg_duration, metadata_missing_rate, WER, CER, language_confidence, duplicate_rate, prior_rework_rate."],
        ["Risk score", "risk = weighted_sum(audio_risk, transcript_risk, metadata_risk, coverage_risk, vendor_history_risk)."],
        ["Sampling", "sample_probability = base_rate + risk_multiplier * normalized_risk; cap probability to avoid over-sampling one vendor unfairly."],
        ["Queue assignment", "High-risk samples go to senior reviewers; medium-risk to regular review; low-risk to baseline random audit."],
        ["Feedback", "Update vendor scorecard and threshold calibration after reviewer decisions are recorded."],
    ]
    story.append(make_table(pseudo_rows, [3.2 * cm, 12.6 * cm]))
    story.append(Paragraph("Interpretability Guardrails", styles["h2"]))
    for item in [
        "Show the reason behind every high-risk flag, such as high WER, missing district metadata, excessive silence, or prior vendor rework.",
        "Keep thresholds adjustable by language and district because speech conditions and dialect variation are not uniform.",
        "Use reviewer disagreement as a signal that the guideline, not the reviewer, may need improvement.",
        "Never allow automated scoring to reject consent-sensitive or dialect-sensitive material without human governance review.",
    ]:
        story.append(bullet(item, styles["bullet"]))

    story.append(PageBreak())
    story.append(Paragraph("Appendix G: Glossary of Technical and Planning Terms", styles["h1"]))
    glossary_rows = [
        ["Term", "Meaning in This Report"],
        ["ASR", "Automatic Speech Recognition; conversion of speech audio into text."],
        ["WER", "Word Error Rate; a standard metric comparing predicted transcript with reference transcript."],
        ["CER", "Character Error Rate; useful for script-level transcript evaluation."],
        ["Active sampling", "Selecting QC samples based on risk and uncertainty rather than only random selection."],
        ["Human-in-the-loop", "A design principle where humans validate, override, and contextualise automated outputs."],
        ["Geocentric dataset", "A dataset designed around place coverage, such as districts, rather than only language labels."],
        ["Language infrastructure", "The data, models, tools, and governance systems that allow people to access digital services in their own language."],
        ["Urban informatics", "Use of data, technology, and computational systems to understand and improve urban and regional services."],
        ["BhashaSetu", "Internal QC/product context linked to language-data workflows during the internship."],
        ["N8N", "Open-source workflow automation platform used for outreach and operational automation workflows."],
    ]
    story.append(make_table(glossary_rows, [4.0 * cm, 11.8 * cm]))

    story.append(PageBreak())
    story.append(Paragraph("Appendix H: Risk Register for Project-Scale QC Governance", styles["h1"]))
    risk_rows = [
        ["Risk ID", "Risk", "Likelihood", "Impact", "Mitigation"],
        ["R1", "Vendor submits batches with incomplete metadata", "Medium", "High", "Mandatory schema validation before reviewer assignment"],
        ["R2", "Audio quality varies by collection environment", "High", "High", "Audio diagnostics and district-wise quality trend reports"],
        ["R3", "Reviewer inconsistency across languages", "Medium", "Medium", "Training, reason-code taxonomy, re-review, and disagreement analytics"],
        ["R4", "Dialect variation misread as error", "Medium", "High", "Local language reviewers and human override for ML flags"],
        ["R5", "Dashboard metrics become too many to act on", "Medium", "Medium", "Executive summary panels and escalation queue"],
        ["R6", "Over-reliance on WER", "Medium", "High", "Composite score combining audio, metadata, language, and human review"],
        ["R7", "Manual GTM follow-ups slow partner onboarding", "High", "Medium", "N8N trigger workflows and milestone notifications"],
        ["R8", "Sensitive speech content mishandled", "Low", "High", "Consent, access control, escalation, and anonymisation protocols"],
    ]
    story.append(make_table(risk_rows, [1.6 * cm, 4.5 * cm, 2.1 * cm, 1.8 * cm, 5.8 * cm]))

    story.append(PageBreak())
    story.append(Paragraph("Appendix I: Dashboard Wireframe Content Specification", styles["h1"]))
    wire_rows = [
        ["Screen", "Primary Components", "Key User Decision"],
        ["Executive overview", "Total batches, accepted/rework/rejected, coverage map, high-risk alerts", "Where should leadership intervene?"],
        ["Vendor detail", "Delivery trend, score, repeat errors, SLA status, contact notes", "Which vendor needs feedback or escalation?"],
        ["District-language coverage", "Matrix of district, language, target hours, delivered hours, transcription hours", "Which places or languages are under-represented?"],
        ["Reviewer queue", "Assigned tasks, priority, language, duration, due date, reviewer status", "Who should review what next?"],
        ["Sample review", "Audio player, transcript, metadata, ML flags, reason codes, decision buttons", "Should this sample be accepted, reworked, or rejected?"],
        ["Re-review", "Prior decision, reviewer disagreement, senior notes, final decision", "How should conflicts be resolved?"],
    ]
    story.append(make_table(wire_rows, [3.4 * cm, 7.4 * cm, 5.0 * cm]))
    story.append(Paragraph("Design Principles", styles["h2"]))
    for item in [
        "Operational dashboards should prioritise decisions, not decorative charts.",
        "The reviewer screen should minimise scrolling because audio-review work is repetitive and fatigue-prone.",
        "Every metric should have an owner and an action path; otherwise it becomes visual noise.",
        "Spatial coverage should be shown as a planning layer, not merely as a technical dataset statistic.",
    ]:
        story.append(bullet(item, styles["bullet"]))

    story.append(PageBreak())
    story.append(Paragraph("Appendix J: Examiner-Focused Contribution Summary", styles["h1"]))
    summary_rows = [
        ["Dimension", "What I Can Confidently Present"],
        ["Planning", "I connected language representation, district coverage, and digital service access as a planning equity issue."],
        ["Product", "I worked on Manual QC product logic and BhashaSetu reviewer experience for speech-data quality workflows."],
        ["Data governance", "I structured QC evidence, reason codes, vendor scorecards, and dashboard specifications."],
        ["AI/ML", "I proposed a defensible decision-support layer using WER/CER, audio anomaly signals, active sampling, and composite scoring."],
        ["Automation", "I contributed GTM and operational workflow thinking using N8N for scalable coordination."],
        ["Research", "I used public-source Project Vaani context and converted internship tasks into a thesis-grade urban informatics framework."],
    ]
    story.append(make_table(summary_rows, [3.5 * cm, 12.3 * cm]))
    story.append(Paragraph("Closing Note for Viva", styles["h2"]))
    story.append(
        para(
            "My internship taught me that the planner's role is expanding. A planner must understand not only physical infrastructure "
            "and service networks, but also the language datasets, AI systems, dashboards, review workflows, and governance rules that "
            "shape who can actually use public digital systems. Project Vaani gave me a rare opportunity to work inside that future.",
            styles["body"],
        )
    )

    doc.build(story, onFirstPage=page_frame, onLaterPages=page_frame)


def add_docx_paragraph(doc, text, style=None, bold=False):
    p = doc.add_paragraph(style=style)
    r = p.add_run(clean(text))
    r.bold = bold
    return p


def build_report_docx():
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.7)
    section.bottom_margin = Inches(0.7)
    section.left_margin = Inches(0.8)
    section.right_margin = Inches(0.8)

    styles = doc.styles
    styles["Normal"].font.name = "Aptos"
    styles["Normal"].font.size = Pt(10.5)
    for name, size, color in [("Title", 22, "172026"), ("Heading 1", 16, "0E6B5A"), ("Heading 2", 13, "234E70")]:
        st = styles[name]
        st.font.name = "Aptos Display"
        st.font.size = Pt(size)
        st.font.color.rgb = RGBColor.from_string(color)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(TITLE)
    r.bold = True
    r.font.size = Pt(23)
    r.font.color.rgb = RGBColor.from_string("172026")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(SUBTITLE)
    r.font.size = Pt(12)
    r.font.color.rgb = RGBColor.from_string("5B6670")

    table = doc.add_table(rows=0, cols=4)
    table.style = "Table Grid"
    for row in [
        ["Student", META["name"], "Scholar No.", META["scholar"]],
        ["Programme", META["programme"], "Department", "Architecture and Planning"],
        ["Organisation", META["organisation"], "Project", META["project"]],
        ["Designation", META["designation"], "Period", META["period"]],
    ]:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = value
    doc.add_page_break()

    doc.add_heading("Candidate's Declaration", level=1)
    add_docx_paragraph(doc, f"I, {META['name']}, Scholar No. {META['scholar']}, hereby declare that this internship project report titled '{TITLE}' is a genuine account of the work carried out by me during my internship at {META['organisation']} under Project Vaani.")
    doc.add_paragraph("Date: ____________________")
    doc.add_paragraph("Signature: ____________________")
    doc.add_page_break()

    chapters = [
        ("Abstract", [
            "This report presents the work undertaken during a technology-oriented Product Analyst internship at ARTPARK, Indian Institute of Science, Bangalore, with primary association to Project Vaani, a large-scale multilingual speech dataset initiative.",
            "The core contribution is a structured data-quality governance framework linking vendor delivery monitoring, schema validation, manual QC workflows, WER-oriented evaluation, anomaly detection logic, active sampling, and feedback loops for continuous improvement.",
        ]),
        ("1. Introduction and Institutional Context", [
            "The internship commenced on 9 January 2026 and is scheduled through 30 June 2026. The practical scope included system design, UX engineering, data analytics, workflow automation, vendor evaluation, and applied speech-technology assessment.",
            "The work is relevant to planning because inclusive public systems increasingly require language-aware digital infrastructure.",
        ]),
        ("2. Project Vaani and Planning Relevance", [
            "Project Vaani is a large-scale open speech dataset initiative aimed at improving representation of Indian languages in AI systems. Voice interfaces are becoming an access layer for urban and regional services.",
            "The project can be understood as inclusive urban informatics infrastructure because language coverage, district coverage, speech quality, and open dataset governance all shape public-service readiness.",
        ]),
        ("3. Internship Objectives and Methodology", [
            "The objectives included vendor monitoring, manual QC product design, BhashaSetu UX engineering, questionnaire design, N8N automation, KPI framing, and Phase 3 vendor evaluation.",
            "The methodology combined pipeline observation, workflow mapping, reviewer journey analysis, WER-oriented assessment, metadata checks, and AI-assisted risk scoring.",
        ]),
        ("4. Work Contributions", [
            "My contributions included vendor delivery tracking, design of a Manual QC Product, UX engineering for BhashaSetu, a research-oriented QC questionnaire, N8N GTM workflows, Voice Technology for All Challenge support, and vendor evaluation for Project Vaani Phase 3.",
            "The work reduced ambiguity in review workflows and strengthened traceability across vendor, reviewer, and project-management layers.",
        ]),
        ("5. AI/ML Contribution Framework", [
            "The AI/ML contribution framework places machine intelligence inside the quality-governance workflow: WER and CER assessment, audio anomaly detection, active QC sampling, error clustering, coverage analytics, and composite accept/rework/reject scoring.",
            "The framework improves reviewer productivity without replacing human judgement. It gives the team a documented way to prioritise high-risk batches and create auditable vendor scorecards.",
        ]),
        ("6. Urban Planning Thesis Linkage", [
            "The proposed thesis direction is: AI-Enabled Data Quality Governance for Inclusive Multilingual Urban Services.",
            "This framing treats language as access infrastructure. If AI systems do not understand local speech, digital services become unequal. Project Vaani addresses this structural gap.",
        ]),
        ("7. Learning Outcomes and Conclusion", [
            "The internship built capabilities in speech dataset operations, automation, UX engineering, KPI design, vendor governance, and the planning relevance of AI infrastructure.",
            "The final conclusion is that planners must increasingly understand data pipelines and algorithmic governance because these systems mediate access to services, information, and civic participation.",
        ]),
    ]
    for heading, paragraphs in chapters:
        doc.add_heading(heading, level=1)
        for text in paragraphs:
            add_docx_paragraph(doc, text)
        if heading == "5. AI/ML Contribution Framework":
            t = doc.add_table(rows=1, cols=3)
            t.style = "Table Grid"
            hdr = t.rows[0].cells
            hdr[0].text, hdr[1].text, hdr[2].text = "Module", "AI/ML Logic", "Governance Value"
            for row in [
                ["Speech-to-text evaluation", "WER and CER", "Comparable accuracy metric"],
                ["Audio anomaly detection", "Noise, clipping, silence", "Early warning for quality issues"],
                ["Active sampling", "Risk-weighted review", "Better allocation of reviewer time"],
                ["Coverage analytics", "Language, district, gender, modality matrix", "Equity lens for representation"],
            ]:
                cells = t.add_row().cells
                for i, value in enumerate(row):
                    cells[i].text = value

    doc.add_heading("8. Research Grounding and Public-Source Context", level=1)
    for text in [
        "The official Vaani portal and ARTPARK-IISc dataset card position Vaani as an India-representative, multimodal, multilingual speech dataset. Publicly stated figures include approximately 31,255 hours of spontaneous, image-prompted speech, about 156,000 speakers, 165 districts, 109 languages, and about 2,043 hours of transcribed speech.",
        "The research gap addressed by this report is the absence of a planning-oriented framework for governing speech-data quality as language infrastructure. Most planning reports discuss digital services from the interface layer; this report examines the data production, QC, and governance layer that makes inclusive voice services possible.",
        "A geocentric speech dataset is relevant to planning because district-level coverage can reveal representation gaps across regions, languages, dialects, and service contexts. Poor language representation can become poor service access.",
    ]:
        add_docx_paragraph(doc, text)
    t = doc.add_table(rows=1, cols=3)
    t.style = "Table Grid"
    t.rows[0].cells[0].text = "Public Source"
    t.rows[0].cells[1].text = "Evidence"
    t.rows[0].cells[2].text = "Research Use"
    for row in [
        ["Official Vaani portal", "Dataset scale and inclusive Digital India framing", "Validates project scale"],
        ["ARTPARK Language Data and GenAI", "Language barriers and pan-India datasets", "Supports planning argument"],
        ["Hugging Face dataset card", "Dataset structure, license, citation, model ecosystem", "Supports technical framing"],
        ["Economic Times coverage", "Bhashini and open-source release context", "Supports policy context"],
    ]:
        cells = t.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = value

    doc.add_heading("9. Detailed System Design and AI/ML Architecture", level=1)
    for text in [
        "The proposed system boundary begins when a vendor submits a speech-data batch and ends when the batch receives an accepted, rework, or rejected decision. The system must handle file ingestion, schema validation, audio diagnostics, transcript evaluation, metadata checks, reviewer allocation, manual review, dashboard reporting, and vendor feedback.",
        "The AI/ML layer is designed as a decision-support layer. It produces interpretable signals such as WER, CER, silence ratio, clipping ratio, language-confidence flags, metadata-compliance scores, anomaly flags, and risk-weighted sampling priorities. Human reviewers retain final judgement and override authority.",
    ]:
        add_docx_paragraph(doc, text)
    t = doc.add_table(rows=1, cols=3)
    t.style = "Table Grid"
    t.rows[0].cells[0].text = "Layer"
    t.rows[0].cells[1].text = "Responsibility"
    t.rows[0].cells[2].text = "Key Data"
    for row in [
        ["Ingestion", "Receive batch and validate identifiers", "Batch ID, vendor, district, language"],
        ["Rule QC", "Check schema, duration, duplicates, missing fields", "Compliance flags"],
        ["ML signal", "Generate WER/CER, audio, anomaly, confidence signals", "Quality features and risk score"],
        ["Human review", "Listen, compare transcript, tag errors, decide", "Reviewer evidence"],
        ["Governance", "Aggregate dashboard and vendor scorecard", "Audit trail"],
    ]:
        cells = t.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = value

    doc.add_heading("10. Implementation Roadmap, Evaluation, and Viva Defence", level=1)
    for text in [
        "The implementation roadmap begins with standardised batch metadata, then deploys the QC questionnaire, adds WER/CER and audio flags, pilots active sampling, creates vendor scorecards, and finally institutionalises reviewer training and governance reviews.",
        "Evaluation should measure defect discovery per reviewer hour, reviewer disagreement rate, reason-code completeness, metadata completeness, batch turnaround time, repeat vendor error rate, and district-language coverage visibility.",
        "The viva-ready thesis statement is: multilingual speech data is language infrastructure, and language infrastructure must be planned with seriousness because it determines who can access digital services through voice.",
    ]:
        add_docx_paragraph(doc, text)
    t = doc.add_table(rows=1, cols=2)
    t.style = "Table Grid"
    t.rows[0].cells[0].text = "Likely Viva Question"
    t.rows[0].cells[1].text = "Strong Answer"
    for row in [
        ["Why is this planning?", "It links language representation, district coverage, public-service access, and data governance."],
        ["What is original?", "A planning-oriented QC governance framework combining product workflows, AI/ML signals, human review, and vendor scorecards."],
        ["Why not only WER?", "WER must be combined with audio quality, metadata compliance, language confidence, dialect context, and reviewer judgement."],
    ]:
        cells = t.add_row().cells
        cells[0].text = row[0]
        cells[1].text = row[1]

    doc.add_heading("11. Reference-Informed Product Management Synthesis", level=1)
    for text in [
        "Using the Uttaran Nayak reference report and finalization sheets as a structural benchmark, this section strengthens the product-management side of the report without copying its content.",
        "Mission: translate multilingual AI research infrastructure into practical, auditable, and inclusive product workflows for Project Vaani.",
        "Vision: build a planning-relevant model where speech datasets become public digital goods that improve language access for Indian citizens.",
    ]:
        add_docx_paragraph(doc, text)
    t = doc.add_table(rows=1, cols=3)
    t.style = "Table Grid"
    t.rows[0].cells[0].text = "Urban Planning Competency"
    t.rows[0].cells[1].text = "AI/Product Management Competency"
    t.rows[0].cells[2].text = "Internship Evidence"
    for row in [
        ["Stakeholder coordination", "Vendor and reviewer workflow management", "Delivery monitoring, escalation, and N8N automation"],
        ["Survey methods", "QC questionnaire and evidence design", "4-domain audio/transcription quality instrument"],
        ["Spatial analysis", "District-language coverage analytics", "Representation-gap framing"],
        ["Evidence-based planning", "Metrics and product analytics", "WER, metadata completeness, risk score, turnaround time"],
        ["Governance", "AI ethics and vendor scorecards", "Human override, consent-sensitive handling, decision trails"],
    ]:
        cells = t.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = value
    t = doc.add_table(rows=1, cols=4)
    t.style = "Table Grid"
    t.rows[0].cells[0].text = "Experiment"
    t.rows[0].cells[1].text = "Variant A"
    t.rows[0].cells[2].text = "Variant B"
    t.rows[0].cells[3].text = "Success Metric"
    for row in [
        ["Reviewer workflow", "Spreadsheet-led review", "BhashaSetu structured QC", "Lower review time"],
        ["Sampling", "Random 10 percent sampling", "Risk-weighted active sampling", "Higher defect discovery"],
        ["Vendor reporting", "Manual updates", "Dashboard + N8N notifications", "Lower closure time"],
    ]:
        cells = t.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = value

    doc.add_heading("12. Human Explanation Pack", level=1)
    for text in [
        "My simple viva explanation: I worked on the quality-control and product layer behind Project Vaani's multilingual speech-data pipeline. I connected vendor monitoring, reviewer workflows, BhashaSetu UX, N8N automation, and AI/ML quality signals.",
        "The honest AI explanation: I did not claim to train a full speech model. The AI/ML contribution is a decision-support framework using WER/CER, audio anomaly flags, metadata checks, language confidence, active sampling, and human override.",
        "The planning explanation: language access is public-service access. If digital voice systems cannot understand local languages and dialects, then public digital services become unequal.",
    ]:
        add_docx_paragraph(doc, text)
    t = doc.add_table(rows=1, cols=2)
    t.style = "Table Grid"
    t.rows[0].cells[0].text = "Possible Concern"
    t.rows[0].cells[1].text = "Human Response"
    for row in [
        ["Did you train a model?", "No. My contribution is QC, product, analytics, automation, and AI-governance design around the dataset pipeline."],
        ["What did you actually do?", "I helped structure how speech batches are monitored, reviewed, scored, routed, and explained through dashboards and workflows."],
        ["Why planning?", "Because language representation affects who can access civic voice services, grievance platforms, transport information, and welfare interfaces."],
    ]:
        cells = t.add_row().cells
        cells[0].text = row[0]
        cells[1].text = row[1]
    doc.add_paragraph("Pseudocode: final_risk = 0.30*audio_risk + 0.25*text_risk + 0.20*metadata_risk + 0.15*coverage_risk + 0.10*vendor_history", style=None)

    doc.add_heading("Appendix A: Dashboard and Governance Specification", level=1)
    t = doc.add_table(rows=1, cols=3)
    t.style = "Table Grid"
    t.rows[0].cells[0].text = "Dashboard Panel"
    t.rows[0].cells[1].text = "Fields"
    t.rows[0].cells[2].text = "Decision Use"
    for row in [
        ["Vendor overview", "Vendor name, batch count, accepted, rework, rejected", "Track delivery health and accountability"],
        ["Spatial coverage", "District, state, language, modality, hours", "Identify geographic and linguistic gaps"],
        ["Quality metrics", "WER, CER, audio flags, metadata errors", "Prioritise review and rework"],
        ["Reviewer operations", "Assigned tasks, completed tasks, disagreement rate", "Balance workload and improve consistency"],
        ["Escalation queue", "High-risk batch, reason, owner, status", "Create clear next action and audit trail"],
    ]:
        cells = t.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = value

    doc.add_heading("Appendix B: Viva-Ready Summary", level=1)
    for item in [
        "One-line thesis: Language datasets are public digital infrastructure, and their quality must be governed for inclusive urban services.",
        "Main internship value: I connected vendor operations, QC product design, BhashaSetu UX, N8N automation, and AI/ML quality metrics.",
        "Technical differentiator: The report proposes WER analytics, anomaly detection, active sampling, and composite QC scoring with human override.",
        "Planning differentiator: The work links language representation with spatial equity, citizen access, and urban informatics.",
        "Final message: A planner in 2026 must understand both service systems and the data infrastructures that power them.",
    ]:
        doc.add_paragraph(item, style="List Bullet")

    doc.add_heading("Appendix C: QC SOP and Risk Register", level=1)
    t = doc.add_table(rows=1, cols=4)
    t.style = "Table Grid"
    t.rows[0].cells[0].text = "Step"
    t.rows[0].cells[1].text = "Action"
    t.rows[0].cells[2].text = "Evidence"
    t.rows[0].cells[3].text = "Role"
    for row in [
        ["1", "Register vendor batch with district, language, modality, file count, and target hours", "Batch registry", "Operations"],
        ["2", "Run schema and file validation", "Rule QC report", "Data operations"],
        ["3", "Run audio diagnostics and transcript metrics", "Signal table and WER/CER", "ML / Data team"],
        ["4", "Assign samples using risk-weighted queue logic", "Task log", "QC coordinator"],
        ["5", "Review, tag errors, decide, and re-review conflicts", "Decision trail", "Reviewer / Senior reviewer"],
        ["6", "Aggregate vendor feedback and dashboard summary", "Scorecard", "Governance team"],
    ]:
        cells = t.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = value

    doc.add_heading("Appendix D: AI/ML Pseudocode Summary", level=1)
    for item in [
        "Input: vendor history, district, language, file metadata, audio diagnostics, transcript metrics, and prior reviewer outcomes.",
        "Feature engineering: silence ratio, clipping ratio, metadata missing rate, WER, CER, language confidence, duplicate rate, and prior rework rate.",
        "Risk score: weighted sum of audio risk, transcript risk, metadata risk, coverage risk, and vendor-history risk.",
        "Sampling: high-risk samples move to senior review, medium-risk samples enter normal review, and low-risk samples remain in random audit.",
        "Feedback: reviewer decisions update vendor scorecards and threshold calibration.",
    ]:
        doc.add_paragraph(item, style="List Bullet")

    doc.add_heading("Appendix E: Glossary", level=1)
    t = doc.add_table(rows=1, cols=2)
    t.style = "Table Grid"
    t.rows[0].cells[0].text = "Term"
    t.rows[0].cells[1].text = "Meaning"
    for row in [
        ["ASR", "Automatic Speech Recognition; conversion of speech audio into text."],
        ["WER", "Word Error Rate; transcript accuracy metric."],
        ["Active sampling", "Selecting samples based on risk and uncertainty."],
        ["Human-in-the-loop", "Human review, validation, and override of automated outputs."],
        ["Language infrastructure", "Data, models, tools, and governance systems that support language access."],
        ["Urban informatics", "Use of data and computational systems to improve urban and regional services."],
    ]:
        cells = t.add_row().cells
        cells[0].text = row[0]
        cells[1].text = row[1]

    doc.save(REPORT_DOCX)


def draw_wrapped(c, text, x, y, width, font="Helvetica", size=8.5, leading=11, color=INK):
    c.setFont(font, size)
    c.setFillColor(color)
    words = clean(text).split()
    lines = []
    cur = ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if pdfmetrics.stringWidth(trial, font, size) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    for i, line in enumerate(lines):
        c.drawString(x, y - i * leading, line)
    return y - len(lines) * leading


def card(c, x, y, w, h, title, body, fill=colors.white, border=colors.HexColor("#CBD9D2")):
    c.setFillColor(fill)
    c.setStrokeColor(border)
    c.roundRect(x, y, w, h, 8, fill=1, stroke=1)
    c.setFillColor(ACCENT)
    c.setFont("Helvetica-Bold", 11)
    c.drawString(x + 10, y + h - 20, title)
    draw_wrapped(c, body, x + 10, y + h - 36, w - 20, size=8.3, leading=10)


def sheet_header(c, sheet_no, title):
    w, h = landscape(A3)
    c.setFillColor(colors.white)
    c.rect(0, 0, w, h, fill=1, stroke=0)
    c.setFillColor(ACCENT)
    c.rect(0, h - 34, w, 34, fill=1, stroke=0)
    c.setFillColor(ACCENT_2)
    c.rect(0, h - 39, 330, 5, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 15)
    c.drawString(24, h - 23, title)
    c.setFont("Helvetica", 8.5)
    c.drawRightString(w - 24, h - 23, f"Name - {META['name']}   Scholar No. - {META['scholar']}   Sub Code - PLN4201   Sheet No. {sheet_no}")
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 28)
    c.drawString(34, h - 86, "AI-ENABLED DATA QUALITY GOVERNANCE FOR PROJECT VAANI")
    c.setFont("Helvetica", 11)
    c.setFillColor(MUTED)
    c.drawString(36, h - 105, "Internship finalization sheets | ARTPARK, IISc Bangalore | Bachelor of Planning, MANIT Bhopal")


def draw_pipeline(c, x, y, w):
    labels = ["Delivery", "Schema", "Audio QC", "Manual QC", "ML Risk", "Decision"]
    gap = 12
    bw = (w - gap * 5) / 6
    for i, lab in enumerate(labels):
        bx = x + i * (bw + gap)
        c.setFillColor(PALE if i % 2 == 0 else colors.white)
        c.setStrokeColor(ACCENT)
        c.roundRect(bx, y, bw, 48, 8, fill=1, stroke=1)
        c.setFillColor(INK)
        c.setFont("Helvetica-Bold", 10)
        c.drawCentredString(bx + bw / 2, y + 27, lab)
        if i < 5:
            c.setStrokeColor(ACCENT_2)
            c.line(bx + bw + 2, y + 24, bx + bw + gap - 3, y + 24)
            c.line(bx + bw + gap - 3, y + 24, bx + bw + gap - 9, y + 29)
            c.line(bx + bw + gap - 3, y + 24, bx + bw + gap - 9, y + 19)


def build_sheets_pdf():
    from reportlab.pdfgen import canvas

    c = canvas.Canvas(str(SHEETS_PDF), pagesize=landscape(A3))
    w, h = landscape(A3)
    title = "URBAN INFORMATICS INTERNSHIP FINALIZATION"

    sheet_header(c, 1, title)
    card(c, 36, h - 220, 250, 86, "Internship identity", f"{META['name']}, Bachelor of Planning, worked as Product Analyst Intern at ARTPARK, IISc under Project Vaani from {META['period']}.")
    card(c, 306, h - 220, 250, 86, "Institutional context", "ARTPARK is a deep-tech foundation hosted at IISc, working on AI systems and public-interest technology deployment.")
    card(c, 576, h - 220, 250, 86, "Project context", "Project Vaani builds multilingual speech data foundations for Indian languages, including under-represented speech communities.")
    card(c, 846, h - 220, 250, 86, "Planning relevance", "Language access is service access. Voice AI can support more inclusive urban and regional digital systems.")
    draw_pipeline(c, 70, h - 340, w - 140)
    card(c, 55, h - 520, 330, 120, "Core thesis proposition", "Multilingual speech datasets should be planned, audited, and governed like public infrastructure because they shape access to digital services.")
    card(c, 415, h - 520, 330, 120, "Contribution area", "Vendor monitoring, BhashaSetu UX, Manual QC product design, N8N workflow automation, research questionnaire design, and Phase 3 vendor evaluation.")
    card(c, 775, h - 520, 330, 120, "AI/ML addition", "WER analytics, audio anomaly detection, risk-weighted sampling, error taxonomy, coverage analytics, and composite QC scoring.")
    c.showPage()

    sheet_header(c, 2, title)
    card(c, 45, h - 230, 300, 110, "Problem statement", "India's digital services increasingly depend on voice interfaces, but AI systems underperform when languages, dialects, recording contexts, and districts are under-represented.")
    card(c, 375, h - 230, 300, 110, "Operational challenge", "Speech datasets arrive through multiple vendors and require consistent validation across audio, transcript, metadata, language, dialect, and reviewer decisions.")
    card(c, 705, h - 230, 360, 110, "Planning challenge", "If language datasets are uneven, public digital systems may reproduce exclusion across regions, classes, literacy levels, and service contexts.")
    y0 = h - 355
    for i, (lab, desc) in enumerate([
        ("Vendor", "collects and delivers speech batches"),
        ("Reviewer", "audits audio and transcripts"),
        ("Product tool", "routes tasks and captures evidence"),
        ("ML layer", "flags risk and recommends sampling"),
        ("Governance", "accepts, reworks, or rejects batches"),
    ]):
        x = 85 + i * 205
        c.setFillColor(PALE)
        c.setStrokeColor(ACCENT)
        c.circle(x, y0, 46, fill=1, stroke=1)
        c.setFillColor(INK)
        c.setFont("Helvetica-Bold", 11)
        c.drawCentredString(x, y0 + 6, lab)
        draw_wrapped(c, desc, x - 62, y0 - 58, 124, size=8.2, leading=9)
    card(c, 85, h - 540, 440, 115, "Research question", "How can AI-assisted quality governance improve the reliability, traceability, and equity of multilingual speech datasets used for public-interest digital systems?")
    card(c, 575, h - 540, 440, 115, "Thesis title", "AI-Enabled Data Quality Governance for Inclusive Multilingual Urban Services: Internship Work at ARTPARK, IISc under Project Vaani.")
    c.showPage()

    sheet_header(c, 3, title)
    card(c, 45, h - 215, 250, 82, "Methodology 1", "Pipeline observation: map vendor delivery, district-language coverage, file status, and escalation triggers.")
    card(c, 315, h - 215, 250, 82, "Methodology 2", "QC design: convert reviewer judgement into structured audio, transcript, metadata, and decision evidence.")
    card(c, 585, h - 215, 250, 82, "Methodology 3", "AI/ML layer: apply WER, anomaly flags, active sampling, and composite score logic.")
    card(c, 855, h - 215, 250, 82, "Methodology 4", "Governance loop: create vendor feedback, dashboard metrics, rework routing, and final decision trails.")
    c.setFillColor(colors.white)
    c.setStrokeColor(colors.HexColor("#CBD9D2"))
    c.roundRect(70, h - 500, w - 140, 215, 10, fill=1, stroke=1)
    c.setFillColor(ACCENT)
    c.setFont("Helvetica-Bold", 15)
    c.drawString(95, h - 315, "Composite QC score")
    draw_wrapped(c, "QC Score = 0.30 audio quality + 0.25 transcription accuracy + 0.20 metadata compliance + 0.15 language/dialect confidence + 0.10 reviewer consistency", 95, h - 342, 480, size=11, leading=15)
    c.setFont("Helvetica-Bold", 12)
    c.setFillColor(BLUE)
    c.drawString(650, h - 315, "Accept / Rework / Reject")
    draw_wrapped(c, "The ML layer does not replace reviewers. It prioritises high-risk batches, documents why deeper review is needed, and improves auditability for vendor decisions.", 650, h - 342, 390, size=10, leading=13)
    draw_pipeline(c, 110, h - 455, w - 220)
    c.showPage()

    sheet_header(c, 4, title)
    entries = [
        ("BhashaSetu UX", "Reviewer interface flows, task navigation, structured error tags, and low-friction audio review."),
        ("Manual QC Product", "Task creation, reviewer allocation, re-review, workload balancing, decision history, and dashboards."),
        ("Questionnaire", "Audio clarity, noise, transcription accuracy, dialect consistency, and metadata completeness."),
        ("N8N Automation", "Partner outreach, vendor onboarding notifications, milestone triggers, and reusable GTM templates."),
        ("Vendor Evaluation", "50-hour sample assessment using WER, audio clarity, language coverage, dialect quality, and schema compliance."),
        ("Challenge Support", "Technical KPI framing for Voice Technology for All Challenge at IISc."),
    ]
    for i, (head, body) in enumerate(entries):
        x = 55 + (i % 3) * 355
        y = h - 245 - (i // 3) * 175
        card(c, x, y, 315, 125, head, body)
    c.setFillColor(ACCENT)
    c.setFont("Helvetica-Bold", 15)
    c.drawString(70, h - 560, "What makes this premium")
    draw_wrapped(c, "The work connects product systems, AI/ML metrics, human review, vendor governance, and planning equity into one coherent thesis-grade narrative.", 70, h - 585, w - 160, size=11, leading=14)
    c.showPage()

    sheet_header(c, 5, title)
    card(c, 55, h - 235, 330, 110, "Outcome 1: Governance", "A clear pipeline for tracking vendor deliveries, evaluating quality, routing rework, and documenting accept/reject decisions.")
    card(c, 415, h - 235, 330, 110, "Outcome 2: Product", "A QC product concept and BhashaSetu UX direction that reduces spreadsheet dependency and improves reviewer traceability.")
    card(c, 775, h - 235, 330, 110, "Outcome 3: AI/ML", "A credible ML-assisted review framework using WER, anomaly detection, active sampling, and coverage analytics.")
    card(c, 55, h - 405, 510, 120, "Learning outcomes", "Large-scale speech dataset operations; workflow automation; UX engineering; KPI design; vendor assessment; AI-assisted QC; and urban informatics framing.")
    card(c, 595, h - 405, 510, 120, "Future roadmap", "Deploy dashboards, validate ML risk scoring on reviewed batches, compare vendor scorecards, and extend language-infrastructure research into urban service delivery use cases.")
    c.setFillColor(PALE)
    c.setStrokeColor(ACCENT)
    c.roundRect(90, h - 575, w - 180, 88, 12, fill=1, stroke=1)
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 18)
    c.drawCentredString(w / 2, h - 525, "Final thesis direction: language infrastructure as urban infrastructure")
    c.setFont("Helvetica", 11)
    c.drawCentredString(w / 2, h - 548, "Project Vaani shows how AI data quality, spatial coverage, and inclusion can become a planning question.")
    c.showPage()

    sheet_header(c, 6, title)
    c.setFillColor(ACCENT)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(55, h - 150, "URBAN PLANNING <-> AI PRODUCT MANAGEMENT")
    card(c, 55, h - 285, 330, 100, "Stakeholder coordination", "Vendor delivery monitoring, reviewer workflow management, escalation tracking, and N8N automation.")
    card(c, 415, h - 285, 330, 100, "Survey and evidence methods", "Research-oriented QC questionnaire converts subjective audio review into structured evidence.")
    card(c, 775, h - 285, 330, 100, "Spatial representation", "District-language coverage analytics make inclusion gaps visible as planning evidence.")
    card(c, 55, h - 430, 330, 100, "Product experimentation", "A/B test baseline spreadsheet review against BhashaSetu structured review and active sampling.")
    card(c, 415, h - 430, 330, 100, "Governance metrics", "WER, metadata completeness, reviewer disagreement, turnaround time, and vendor scorecards.")
    card(c, 775, h - 430, 330, 100, "Final value proposition", "Relevant, accessible, scalable, and auditable AI data governance for inclusive Digital India.")
    c.setFillColor(PALE)
    c.setStrokeColor(ACCENT)
    c.roundRect(90, h - 590, w - 180, 94, 12, fill=1, stroke=1)
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(w / 2, h - 535, "Reference-informed synthesis: AI infrastructure = planning infrastructure in the digital age")
    c.setFont("Helvetica", 10.5)
    c.drawCentredString(w / 2, h - 558, "This sheet adapts the reference deck's product-management framing to Kushagra's Project Vaani internship work.")
    c.showPage()

    sheet_header(c, 7, title)
    c.setFillColor(ACCENT)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(55, h - 150, "HUMANISED VIVA EXPLANATION")
    card(c, 55, h - 280, 515, 110, "Two-minute explanation", "I worked on the QC and product layer of Project Vaani: vendor batches, reviewer tasks, BhashaSetu UX, N8N automation, and AI/ML quality signals.")
    card(c, 615, h - 280, 515, 110, "What I will not overclaim", "I will not say I trained the full speech model. My contribution is product analysis, QC governance, automation thinking, and AI decision-support design.")
    card(c, 55, h - 435, 330, 110, "Planning angle", "Language access is public-service access. Voice systems must understand local speech to support inclusive urban services.")
    card(c, 415, h - 435, 330, 110, "AI/ML angle", "WER, CER, audio flags, metadata checks, and risk scoring help prioritise human review.")
    card(c, 775, h - 435, 330, 110, "Product angle", "BhashaSetu can turn repeated reviewer work into structured, faster, traceable QC decisions.")
    c.setFillColor(PALE)
    c.setStrokeColor(ACCENT)
    c.roundRect(100, h - 595, w - 200, 85, 12, fill=1, stroke=1)
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(w / 2, h - 545, "One-line defence: AI supports review; humans remain accountable.")
    c.setFont("Helvetica", 10.5)
    c.drawCentredString(w / 2, h - 568, "This keeps the work genuine, technically credible, and easy to explain.")
    c.showPage()

    sheet_header(c, 8, title)
    c.setFillColor(ACCENT)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(55, h - 150, "DASHBOARD MOCKUP + RISK-SCORING CODE")
    c.setFillColor(colors.white)
    c.setStrokeColor(colors.HexColor("#CBD9D2"))
    c.roundRect(55, h - 465, 500, 275, 10, fill=1, stroke=1)
    c.setFillColor(ACCENT)
    c.rect(55, h - 225, 500, 35, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(72, h - 212, "Project Vaani QC Dashboard")
    for i, (lab, val) in enumerate([("Batches", "128"), ("High risk", "19"), ("Accepted", "74%"), ("Rework", "16%")]):
        x = 80 + i * 112
        c.setFillColor(PALE if i % 2 == 0 else colors.HexColor("#F7E9D3"))
        c.setStrokeColor(colors.HexColor("#D6E1DC"))
        c.roundRect(x, h - 285, 90, 42, 6, fill=1, stroke=1)
        c.setFillColor(MUTED)
        c.setFont("Helvetica", 7)
        c.drawString(x + 8, h - 258, lab)
        c.setFillColor(INK)
        c.setFont("Helvetica-Bold", 15)
        c.drawString(x + 8, h - 277, val)
    c.setFillColor(colors.HexColor("#F8FAF9"))
    c.roundRect(80, h - 435, 190, 100, 6, fill=1, stroke=1)
    c.roundRect(300, h - 435, 220, 100, 6, fill=1, stroke=1)
    c.setFillColor(ACCENT)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(95, h - 355, "Coverage Heatmap")
    c.drawString(315, h - 355, "Reviewer Queue")
    for r in range(4):
        for col in range(6):
            c.setFillColor([PALE, colors.HexColor("#F6F2E8"), colors.HexColor("#EAF2F8")][(r + col) % 3])
            c.rect(95 + col * 25, h - 382 - r * 13, 20, 9, fill=1, stroke=0)
    for i, row in enumerate(["Kannada | High | Senior", "Hindi | Medium | Review", "Marathi | Low | Audit"]):
        c.setFillColor(INK)
        c.setFont("Helvetica", 8)
        c.drawString(315, h - 383 - i * 22, row)
    c.setFillColor(colors.HexColor("#111827"))
    c.setStrokeColor(colors.HexColor("#334155"))
    c.roundRect(605, h - 465, 500, 275, 10, fill=1, stroke=1)
    c.setFillColor(colors.HexColor("#D1FAE5"))
    c.setFont("Courier", 8.5)
    code_lines = [
        "for batch in vendor_submissions:",
        "    audio = noise + silence + clipping",
        "    text = normalize(WER) + normalize(CER)",
        "    meta = missing_fields / required_fields",
        "    risk = 0.30*audio + 0.25*text",
        "    risk += 0.20*meta + 0.15*coverage_gap",
        "    risk += 0.10*vendor_history",
        "    if risk > 0.70: senior_review()",
        "    elif risk > 0.40: normal_review()",
        "    else: random_audit()",
    ]
    for i, line in enumerate(code_lines):
        c.drawString(625, h - 220 - i * 20, line)
    card(c, 120, h - 585, 930, 78, "How to explain this sheet", "The dashboard picture shows what the team needs to see. The code block shows how AI/ML signals become a simple review-priority decision. This makes the contribution visual, technical, and explainable.")
    c.showPage()
    c.save()


def main():
    build_report_pdf()
    build_report_docx()
    build_sheets_pdf()
    print(REPORT_PDF)
    print(REPORT_DOCX)
    print(SHEETS_PDF)


if __name__ == "__main__":
    main()
