from src.config import (
    HIGH_PRIORITY_SCORE,
    GOOD_PRIORITY_SCORE,
    HIGH_CONFIDENCE
)
def generate_opportunity_insights(lead):
    """
    Generate business insights and recommended actions.
    """

    score = lead["Lead Score"]
    confidence = lead["Confidence Score"]

    insights = []

    # Opportunity
    if score >= HIGH_PRIORITY_SCORE:
        insights.append(
            "🟢 This company is an excellent candidate for immediate outreach."
        )

    elif score >= GOOD_PRIORITY_SCORE:
        insights.append(
            "🟡 This company shows strong potential but may require additional qualification."
        )

    else:
        insights.append(
            "🔴 This lead should be researched further before outreach."
        )

    # Confidence
    if confidence >= HIGH_CONFIDENCE:
        insights.append(
            "✅ Research confidence is high."
        )

    else:
        insights.append(
            "⚠ Research confidence is limited. Verify additional information."
        )

    # Contact
    if str(lead.get("Contact Name", "")).strip():
        insights.append("✅ A decision-maker or contact has been identified.")
    else:
        insights.append("❌ No verified contact has been found.")

    # Source
    if str(lead.get("Source URL", "")).strip():
        insights.append("✅ Business information is supported by a source.")
    else:
        insights.append("⚠ No source URL available.")

    # Next Action
        # Next Action
        if (
                score >= HIGH_PRIORITY_SCORE
                and confidence >= HIGH_CONFIDENCE
        ):
            next_action = (
                "Recommended Next Action:\n"
                "Send a personalized LinkedIn request followed by a cold email."
            )

        elif score >= GOOD_PRIORITY_SCORE:
            next_action = (
                "Recommended Next Action:\n"
                "Research the company further before beginning outreach."
            )

        else:
            next_action = (
                "Recommended Next Action:\n"
                "Keep this lead in the database for future review."
            )