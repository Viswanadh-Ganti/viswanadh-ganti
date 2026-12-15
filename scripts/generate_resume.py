"""Generate the portfolio download. Run with Python and ReportLab installed."""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import KeepTogether, Paragraph, SimpleDocTemplate


OUTPUT = Path(__file__).resolve().parents[1] / "public" / "Viswanadh-Ganti-Resume.pdf"

EXPERIENCE = [
    (
        "Software Engineer (Backend Development) | IBM",
        "November 2023 - Present",
        [
            "Investigate and resolve customer-reported production issues in IBM Maximo Real Estate and Facilities (formerly TRIRIGA), including failures that are difficult to reproduce.",
            "Fixed reflected cross-site scripting (XSS) vulnerabilities, upgraded third-party dependencies, and helped add static security scans to pull requests.",
            "Reduced re-encryption time for large datasets by replacing single-record AES processing with parallel batches. Improved email security by enabling hostname verification and updating the mail library.",
            "Deliver Java changes through Git, Jenkins CI/CD, and containerized OpenShift and AWS environments.",
        ],
    ),
    (
        "Technical Lead | Wipro Limited",
        "July 2023 - October 2023",
        [
            "Led technical delivery for a Java team on TRIRIGA, coordinating design decisions, code reviews, and sprint planning in Jira.",
            "Led reporting accessibility improvements for a financial services client, including keyboard navigation, screen reader announcements, and semantic HTML for WCAG 2.1.",
        ],
    ),
    (
        "Senior Software Engineer | Wipro Technologies",
        "August 2021 - August 2023",
        [
            "Resolved 10+ production defects in TRIRIGA, including localization errors, report template failures, and pagination issues.",
            "Patched vulnerable dependencies, upgraded the Liberty application server, and mentored junior engineers through code reviews.",
        ],
    ),
    (
        "Project Engineer | Wipro Limited",
        "November 2018 - August 2021",
        [
            "Built and maintained Java modules for the FedEx Integrated Sortation System. Used multithreading, JDBC, and SQL query optimization to support high-volume package sorting.",
        ],
    ),
    (
        "Intern | Hiferk Technologies Pvt. Ltd.",
        "December 2017 - March 2018",
        [
            "Helped build an online recruitment web application, working on the user interface and backend workflows.",
        ],
    ),
]

BODY = ParagraphStyle(
    "Body", fontName="Helvetica", fontSize=10.3, leading=12.4,
    textColor=colors.black, spaceAfter=1.6,
)
NAME = ParagraphStyle(
    "Name", parent=BODY, fontName="Helvetica-Bold", fontSize=23, leading=25,
    spaceAfter=4,
)
TITLE = ParagraphStyle(
    "Title", parent=BODY, fontName="Helvetica-Bold", fontSize=11, leading=14,
)
HEADING = ParagraphStyle(
    "Heading", parent=TITLE, spaceBefore=8, spaceAfter=3, keepWithNext=True,
)
ROLE = ParagraphStyle(
    "Role", parent=BODY, fontName="Helvetica-Bold", spaceBefore=4,
    spaceAfter=0,
)
DATE = ParagraphStyle("Date", parent=BODY, spaceAfter=2)
BULLET = ParagraphStyle("Bullet", parent=BODY, leftIndent=12, firstLineIndent=-12)


def generate_resume():
    """Write a single-column PDF in résumé reading order."""
    document = SimpleDocTemplate(
        str(OUTPUT), pagesize=A4, leftMargin=39, rightMargin=39,
        topMargin=31, bottomMargin=31, title="Viswanadh Ganti | Resume",
        author="Viswanadh Ganti", invariant=1,
    )
    story = [
        Paragraph("Viswanadh Ganti", NAME),
        Paragraph("Software Engineer | Java Backend Development", TITLE),
        Paragraph(
            'Hyderabad, Telangana, India | +91 7075452889 | '
            '<link href="mailto:viswanadh.ganti@gmail.com">viswanadh.ganti@gmail.com</link>',
            BODY,
        ),
        Paragraph(
            '<link href="https://www.linkedin.com/in/viswanadh-ganti/">linkedin.com/in/viswanadh-ganti</link> | '
            '<link href="https://github.com/Viswanadh-Ganti">github.com/Viswanadh-Ganti</link>',
            BODY,
        ),
        Paragraph("Professional Summary", HEADING),
        Paragraph(
            "Software engineer with 7+ years building and supporting enterprise Java applications. "
            "I resolve production issues and deliver backend and security fixes at IBM. Previously "
            "led a Java team at Wipro. Contributed 340+ commits across 50+ work items on TRIRIGA.",
            BODY,
        ),
        Paragraph("Technical Skills", HEADING),
        Paragraph("<b>Backend:</b> Java, Spring Boot, Hibernate, REST APIs, multithreading, unit testing", BODY),
        Paragraph("<b>Data:</b> SQL, Oracle Database, JDBC", BODY),
        Paragraph("<b>Cloud and DevOps:</b> OpenShift, AWS, Docker, Jenkins, CI/CD, Git, Maven, Gradle", BODY),
        Paragraph("<b>Additional skills:</b> React, JavaScript, application security, Agile, Jira", BODY),
        Paragraph("Professional Experience", HEADING),
    ]

    for role, dates, bullets in EXPERIENCE:
        story.append(KeepTogether([
            Paragraph(role, ROLE),
            Paragraph(dates, DATE),
            *[Paragraph(f"- {bullet}", BULLET) for bullet in bullets],
        ]))

    story.extend([
        Paragraph("Education", HEADING),
        Paragraph("Bachelor of Technology in Computer Science | GMR Institute of Technology | 2014 - 2018", BODY),
        Paragraph("Certifications and Training", HEADING),
        Paragraph("Generative AI: Introduction and Applications | 2025 IBMer watsonx Challenge", BODY),
        Paragraph("IBM YourLearning (Credly): Learning Apache Maven, Java 8 Fundamentals", BODY),
        Paragraph("Languages", HEADING),
        Paragraph("English (full professional), Telugu (native/bilingual), Hindi (elementary)", BODY),
    ])
    document.build(story)


if __name__ == "__main__":
    generate_resume()
