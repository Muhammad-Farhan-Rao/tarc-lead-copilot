from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def export_pdf(df, filename):

    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    elements = []

    # Title
    elements.append(
        Paragraph(
            "TARC AI Lead Intelligence Report",
            styles["Heading1"]
        )
    )

    # Executive Summary Heading
    elements.append(
        Paragraph(
            "Executive Summary",
            styles["Heading2"]
        )
    )

    total_leads = len(df)

    avg_score = round(df["Lead Score"].mean(), 1)

    ready = len(
        df[df["Lead Status"] == "🟢 Ready for Outreach"]
    )

    research = len(
        df[df["Lead Status"] == "🟡 Needs More Research"]
    )

    weak = len(
        df[df["Lead Status"] == "🔴 Weak Lead"]
    )

    # Summary Information
    elements.append(
        Paragraph(
            f"Total Leads: {total_leads}",
            styles["BodyText"]
        )
    )

    elements.append(
        Paragraph(
            f"Average Lead Score: {avg_score}",
            styles["BodyText"]
        )
    )

    elements.append(
        Paragraph(
            f"Ready for Outreach: {ready}",
            styles["BodyText"]
        )
    )

    elements.append(
        Paragraph(
            f"Needs More Research: {research}",
            styles["BodyText"]
        )
    )

    elements.append(
        Paragraph(
            f"Weak Leads: {weak}",
            styles["BodyText"]
        )
    )

    doc.build(elements)