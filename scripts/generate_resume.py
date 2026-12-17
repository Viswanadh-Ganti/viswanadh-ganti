"""Generate the portfolio PDF and Word downloads from the same paragraphs."""

import argparse
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from reportlab import __file__ as reportlab_file
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import HRFlowable, Paragraph, SimpleDocTemplate


ROOT = Path(__file__).resolve().parents[1]
PROFILE_PATH = ROOT / "src/profile.json"
PROFILE = json.loads(PROFILE_PATH.read_text(encoding="utf-8"))
BASENAME = "Viswanadh-Ganti-Resume"
PUBLIC = ROOT / "public"
MANIFEST = ROOT / "scripts/resume-assets.json"
TITLE = f"{PROFILE['name']} | Resume"
WORD_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
REL_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PACKAGE_REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
CORE_NS = "http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
NAVY = "263C55"
SLATE = "475569"
INK = "202A39"
SECTION_RULE = "CBD5E1"

# Each style has a font size, line height, space above, space below, weight and color.
STYLES = {
    "Normal": (10, 12, 0, 2, False, INK),
    "Title": (31, 34, 0, 2, True, INK),
    "Headline": (12, 15, 0, 2, True, INK),
    "Contact": (9, 12, 0, 7, False, INK),
    "Heading1": (11, 13, 7, 5, True, NAVY),
    "Heading2": (10.5, 13, 2, 0, True, INK),
    "Role": (10, 12, 2, 0, True, INK),
    "Date": (9, 11, 0, 2, False, SLATE),
    "Bullet": (10, 12, 0, 2, False, INK),
}
KEEP_NEXT = {"Title", "Headline", "Contact", "Heading1", "Heading2", "Role", "Date"}
RULES = {"Contact": (NAVY, 1.2, 5), "Heading1": (SECTION_RULE, 0.5, 3)}
MARGIN_X = 34
MARGIN_Y = 32


@dataclass(frozen=True)
class Emphasis:
    text: str


def resume_paragraphs():
    """Yield styled paragraphs; link runs contain display text and a target URL."""
    jobs = PROFILE["experience"]
    yield "Title", PROFILE["name"].upper()
    yield "Headline", "Java Backend Engineer | Cloud & DevOps"
    yield "Contact", (
        f"{PROFILE['location']} · ",
        (PROFILE["email"], f"mailto:{PROFILE['email']}"),
        f" · {PROFILE['phone']} · ",
        ("LinkedIn", PROFILE["linkedin"]), " · ", ("GitHub", PROFILE["github"]),
    )
    yield "Heading1", "PROFESSIONAL SUMMARY"
    yield "Normal", (
        "Java backend engineer with 8+ years building and supporting enterprise software. "
        "Builds and supports IBM Maximo Real Estate and Facilities (MREF, formerly TRIRIGA), "
        "with a focus on production troubleshooting, application security and reliable releases."
    )
    yield "Heading1", "TECHNICAL SKILLS"
    yield "Normal", (Emphasis("Backend: "), "Java, Spring Boot, Hibernate, REST APIs")
    yield "Normal", (Emphasis("Cloud: "), "OpenShift, AWS, Docker, Podman, Jenkins, CI/CD, Git, Maven, Gradle")
    yield "Normal", (Emphasis("Data: "), "Oracle Database, SQL, JDBC")
    yield "Normal", (Emphasis("Engineering practices: "), "OWASP, unit testing, TDD, Scrum, Jira, code review")
    yield "Heading1", "PROFESSIONAL EXPERIENCE"
    yield "Heading2", f"{jobs['ibm']['role']} | {jobs['ibm']['company']}"
    yield "Date", jobs["ibm"]["period"]
    yield "Bullet", (
        "• Investigate and resolve hard-to-reproduce production defects in MREF as part of customer "
        "success engineering. Deliver Java fixes through Jenkins CI/CD to OpenShift and AWS environments."
    )
    yield "Bullet", (
        "• Fixed reflected cross-site scripting (XSS), upgraded vulnerable dependencies and helped add "
        "static security scans to pull requests."
    )
    yield "Bullet", "• Reduced re-encryption time for large datasets by moving single-record AES processing to parallel batches."
    wipro_start = jobs["wiproEngineer"]["period"].split(" - ")[0]
    wipro_end = jobs["wiproLead"]["period"].split(" - ")[1]
    yield "Heading2", jobs["wiproLead"]["company"]
    yield "Date", f"{wipro_start} - {wipro_end}"
    yield "Role", f"{jobs['wiproLead']['role']} | {jobs['wiproLead']['period']}"
    yield "Bullet", (
        "• Led a Java team on TRIRIGA, coordinating design reviews, code reviews and sprint planning. "
        "Oversaw WCAG 2.1 reporting updates for keyboard and screen-reader access."
    )
    yield "Role", f"{jobs['wiproSenior']['role']} | {jobs['wiproSenior']['period']}"
    yield "Bullet", (
        "• Resolved TRIRIGA production defects, including OSLC date formatting and report failures. "
        "Patched vulnerabilities flagged by OWASP scans, upgraded Liberty and mentored junior engineers."
    )
    yield "Role", f"{jobs['wiproEngineer']['role']} | {jobs['wiproEngineer']['period']}"
    yield "Bullet", (
        "• Built and maintained Java modules for a high-volume parcel sortation system using multithreading, "
        "JDBC and SQL query optimization."
    )
    yield "Heading2", f"{jobs['intern']['role']} | {jobs['intern']['company']}"
    yield "Date", jobs["intern"]["period"]
    yield "Bullet", "• Helped build the user interface and backend workflows for a recruitment web application."
    yield "Heading1", "EDUCATION"
    yield "Heading2", "B.Tech. in Computer Science"
    yield "Normal", "GMR Institute of Technology | 2014 - 2018"
    yield "Heading1", "CERTIFICATIONS & PROFESSIONAL DEVELOPMENT"
    yield "Normal", "2025 IBMer watsonx Challenge | IBM | 2025"
    yield "Normal", "Generative AI: Introduction and Applications | IBM | 2024"
    yield "Normal", "IBM YourLearning | Learning Apache Maven and Java 8 Fundamentals"
    yield "Heading1", "SELECTED PROJECTS & TECHNICAL WRITING"
    yield "Normal", (
        ("Personal Portfolio", PROFILE["portfolio"]),
        " | Built a React and Vite portfolio with 3D interactions and a Python-generated resume download. "
        "Used ChatGPT to refine the implementation.",
    )
    yield "Normal", (
        "Technical writing | Published a guide to Relative Date/Time settings, time zones and OSLC query behavior in IBM MREF."
    )
    yield "Heading1", "LANGUAGES"
    yield "Normal", "English (full professional), Telugu (native or bilingual), Hindi (elementary)"


def generate_pdf(path, paragraphs):
    font_dir = Path(reportlab_file).parent / "fonts"
    pdfmetrics.registerFont(TTFont("ResumeRegular", font_dir / "Vera.ttf"))
    pdfmetrics.registerFont(TTFont("ResumeBold", font_dir / "VeraBd.ttf"))
    pdfmetrics.registerFontFamily("ResumeRegular", normal="ResumeRegular", bold="ResumeBold")
    styles = {}
    for name, (size, leading, before, after, bold, color) in STYLES.items():
        styles[name] = ParagraphStyle(
            name, fontName="ResumeBold" if bold else "ResumeRegular",
            fontSize=size, leading=leading, spaceBefore=before, spaceAfter=0 if name in RULES else after,
            textColor=colors.HexColor(f"#{color}"), keepWithNext=name in KEEP_NEXT,
        )
    styles["Bullet"].leftIndent = 10
    styles["Bullet"].firstLineIndent = -10

    story = []
    for style, content in paragraphs:
        runs = (content,) if isinstance(content, str) else content
        markup = "".join(
            escape(run) if isinstance(run, str) else
            f"<b>{escape(run.text)}</b>" if isinstance(run, Emphasis) else
            f"<link href={quoteattr(run[1])} color='#{NAVY}'>{escape(run[0])}</link>"
            for run in runs
        )
        story.append(Paragraph(markup, styles[style]))
        if style in RULES:
            color, thickness, gap = RULES[style]
            rule = HRFlowable(width="100%", thickness=thickness, color=colors.HexColor(f"#{color}"),
                              spaceBefore=gap, spaceAfter=STYLES[style][3] - gap)
            rule.keepWithNext = True
            story.append(rule)

    SimpleDocTemplate(
        str(path), pagesize=A4, leftMargin=MARGIN_X - 6, rightMargin=MARGIN_X - 6,
        topMargin=MARGIN_Y - 6, bottomMargin=MARGIN_Y - 6,
        title=TITLE, author=PROFILE["name"], subject="Java backend engineering", invariant=1,
    ).build(story)


def relationship(id_, type_, target, external=False):
    mode = ' TargetMode="External"' if external else ""
    return f'<Relationship Id="{id_}" Type="{type_}" Target={quoteattr(target)}{mode}/>'


def generate_word(path, paragraphs):
    """Write an editable Word file using standard Office Open XML parts."""
    links = [
        relationship("rId1", f"{REL_NS}/styles", "styles.xml"),
        relationship("rId2", f"{REL_NS}/settings", "settings.xml"),
    ]
    body = []
    for style, content in paragraphs:
        runs = (content,) if isinstance(content, str) else content
        text_runs = []
        for run in runs:
            if isinstance(run, str):
                text_runs.append(f'<w:r><w:t xml:space="preserve">{escape(run)}</w:t></w:r>')
                continue
            if isinstance(run, Emphasis):
                text_runs.append(f'<w:r><w:rPr><w:b/></w:rPr><w:t xml:space="preserve">{escape(run.text)}</w:t></w:r>')
                continue
            label, target = run
            id_ = f"rId{len(links) + 1}"
            links.append(relationship(id_, f"{REL_NS}/hyperlink", target, external=True))
            text_runs.append(
                f'<w:hyperlink r:id="{id_}"><w:r><w:rPr><w:color w:val="{NAVY}"/>'
                f'<w:u w:val="single"/></w:rPr><w:t>{escape(label)}</w:t></w:r></w:hyperlink>'
            )
        body.append(f'<w:p><w:pPr><w:pStyle w:val="{style}"/></w:pPr>{"".join(text_runs)}</w:p>')

    margin_x = MARGIN_X * 20
    margin_y = MARGIN_Y * 20
    body.append(
        f'<w:sectPr><w:pgSz w:w="{round(A4[0] * 20)}" w:h="{round(A4[1] * 20)}"/>'
        f'<w:pgMar w:top="{margin_y}" w:right="{margin_x}" w:bottom="{margin_y}" w:left="{margin_x}" '
        'w:header="0" w:footer="0" w:gutter="0"/></w:sectPr>'
    )

    styles = []
    style_names = {"Heading1": "heading 1", "Heading2": "heading 2"}
    for name, (size, leading, before, after, bold, color) in STYLES.items():
        default = ' w:default="1"' if name == "Normal" else ""
        basis = '<w:basedOn w:val="Normal"/><w:next w:val="Normal"/>' if not default else ""
        keep = "<w:keepNext/>" if name in KEEP_NEXT else ""
        weight = "<w:b/>" if bold else ""
        indent = '<w:ind w:left="200" w:hanging="200"/>' if name == "Bullet" else ""
        level = f'<w:outlineLvl w:val="{int(name[-1]) - 1}"/>' if name in style_names else ""
        border = ""
        if name in RULES:
            rule_color, thickness, gap = RULES[name]
            border = (f'<w:pBdr><w:bottom w:val="single" w:sz="{round(thickness * 8)}" '
                      f'w:space="{gap}" w:color="{rule_color}"/></w:pBdr>')
        styles.append(
            f'<w:style w:type="paragraph" w:styleId="{name}"{default}>'
            f'<w:name w:val="{style_names.get(name, name)}"/>{basis}<w:qFormat/>'
            f'<w:pPr>{keep}<w:keepLines/>{border}<w:spacing w:before="{before * 20}" w:after="{after * 20}" '
            f'w:line="{leading * 20}" w:lineRule="exact"/>{indent}{level}</w:pPr>'
            f'<w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/>{weight}<w:color w:val="{color}"/>'
            f'<w:sz w:val="{int(size * 2)}"/><w:lang w:val="en-US"/></w:rPr></w:style>'
        )

    content_type = "application/vnd.openxmlformats-officedocument"
    root_relationships = relationship("rId1", f"{REL_NS}/officeDocument", "word/document.xml")
    root_relationships += relationship("rId2", f"{PACKAGE_REL_NS}/metadata/core-properties", "docProps/core.xml")
    files = {
        "[Content_Types].xml":
            '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="xml" ContentType="application/xml"/>'
            f'<Override PartName="/word/document.xml" ContentType="{content_type}.wordprocessingml.document.main+xml"/>'
            f'<Override PartName="/word/styles.xml" ContentType="{content_type}.wordprocessingml.styles+xml"/>'
            f'<Override PartName="/word/settings.xml" ContentType="{content_type}.wordprocessingml.settings+xml"/>'
            '<Override PartName="/docProps/core.xml" '
            'ContentType="application/vnd.openxmlformats-package.core-properties+xml"/></Types>',
        "_rels/.rels": f'<Relationships xmlns="{PACKAGE_REL_NS}">{root_relationships}</Relationships>',
        "word/document.xml":
            f'<w:document xmlns:w="{WORD_NS}" xmlns:r="{REL_NS}"><w:body>{"".join(body)}</w:body></w:document>',
        "word/styles.xml": f'<w:styles xmlns:w="{WORD_NS}">{"".join(styles)}</w:styles>',
        "word/settings.xml":
            f'<w:settings xmlns:w="{WORD_NS}"><w:compat><w:compatSetting w:name="compatibilityMode" '
            'w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat></w:settings>',
        "word/_rels/document.xml.rels": f'<Relationships xmlns="{PACKAGE_REL_NS}">{"".join(links)}</Relationships>',
        "docProps/core.xml":
            f'<cp:coreProperties xmlns:cp="{CORE_NS}" '
            f'xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>{escape(TITLE)}</dc:title>'
            f'<dc:creator>{escape(PROFILE["name"])}</dc:creator></cp:coreProperties>',
    }
    with ZipFile(path, "w") as archive:
        for filename, data in files.items():
            archive.writestr(ZipInfo(filename), '<?xml version="1.0" encoding="UTF-8"?>' + data,
                             compress_type=ZIP_DEFLATED)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=PUBLIC, help="Write review copies to another directory.")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    pdf = args.output_dir / f"{BASENAME}.pdf"
    word = args.output_dir / f"{BASENAME}.docx"
    paragraphs = list(resume_paragraphs())
    generate_pdf(pdf, paragraphs)
    generate_word(word, paragraphs)
    if args.output_dir.resolve() == PUBLIC:
        hashes = {
            path.relative_to(ROOT).as_posix(): sha256(path.read_bytes()).hexdigest()
            for path in (Path(__file__).resolve(), PROFILE_PATH, pdf, word)
        }
        MANIFEST.write_text(json.dumps(hashes, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
