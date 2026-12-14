from io import BytesIO
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_career_pdf(
    student_name,
    career_results,
    ai_guidance=None
):
    """Generate a downloadable PDF career report."""

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph(
            "CareerAI - Career Intelligence Report",
            styles["Title"]
        )
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            f"Student Name: {student_name}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "Recommended Careers",
            styles["Heading2"]
        )
    )

    table_data = [
        ["Career", "Field", "Match Score"]
    ]

    for career in career_results[:10]:

        table_data.append([
            str(career.get("career", "")),
            str(career.get("field", "")),
            f"{career.get('match_score', 0)}%"
        ])

    table = Table(
        table_data,
        repeatRows=1,
        colWidths=[180, 150, 100]
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#183153")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))

    story.append(table)

    if ai_guidance:

        story.append(Spacer(1, 20))

        story.append(
            Paragraph(
                "AI Career Guidance",
                styles["Heading2"]
            )
        )

        safe_guidance = (
            str(ai_guidance)
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace("\n", "<br/>")
        )

        story.append(
            Paragraph(
                safe_guidance,
                styles["BodyText"]
            )
        )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "Disclaimer: CareerAI provides educational "
            "guidance. Career matches are estimates and "
            "do not guarantee employment or success.",
            styles["Italic"]
        )
    )

    document.build(story)

    buffer.seek(0)

    return buffer.getvalue()