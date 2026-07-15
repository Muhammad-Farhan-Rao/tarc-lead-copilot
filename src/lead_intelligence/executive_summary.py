from src.config import (
    HIGH_PRIORITY_SCORE,
    GOOD_PRIORITY_SCORE
)
def generate_executive_summary(lead):
    """
    Generate a professional executive summary for a lead.
    """

    company = lead["Company Name"]

    service = lead["Recommended Service"]

    score = lead["Lead Score"]

    confidence = lead["Confidence Score"]

    status = lead["Verification Status"]

    product = lead.get("Current Product/Game", "")

    activity = lead.get("Recent Activity", "")

    playable = lead.get("Playable Ads Signal", "")

    webgl = lead.get("WebGL/HTML5 Signal", "")

    notes = lead.get("Notes", "")

    # -------------------------
    # Opportunity
    # -------------------------

    if score >= HIGH_PRIORITY_SCORE:
        opportunity = "★★★★★ Excellent"

    elif score >= GOOD_PRIORITY_SCORE:
        opportunity = "★★★★☆ High"

    elif score >= 60:
        opportunity = "★★★☆☆ Medium"

    else:
        opportunity = "★★☆☆☆ Low"

    summary = f"""
Company:
{company}

Overall Opportunity:
{opportunity}

Recommended Service:
{service}

Lead Score:
{score}/100

Confidence:
{confidence}%

Verification:
{status}
"""

    # -------------------------
    # Business Summary
    # -------------------------

    business = []

    if product:
        business.append(
            f"Current Product/Game: {product}"
        )

    if activity:
        business.append(
            f"Recent Activity: {activity}"
        )

    if playable:
        business.append(
            f"Playable Ads Signal: {playable}"
        )

    if webgl:
        business.append(
            f"WebGL / HTML5 Signal: {webgl}"
        )

    if notes:
        business.append(
            f"Notes: {notes}"
        )

    if business:

        summary += "\n\nBusiness Intelligence\n"

        summary += "\n".join(business)

    return summary