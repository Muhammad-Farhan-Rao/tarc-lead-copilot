from src.config import (
    HIGH_PRIORITY_SCORE,
    GOOD_PRIORITY_SCORE
)


def analyze_lead(lead):
    """
    Generate intelligent lead analysis based on available data.
    """

    company = lead.get("Company Name", "this company")
    industry = lead.get("Industry", "")
    website = lead.get("Company Website", "")
    score = lead["Lead Score"]

    playable = lead.get("Playable Ads Signal", "")
    webgl = lead.get("WebGL/HTML5 Signal", "")
    activity = lead.get("Recent Activity", "")
    product = lead.get("Current Product/Game", "")

    # -----------------------------------
    # Recommended Service
    # -----------------------------------

    if score >= HIGH_PRIORITY_SCORE:
        service = "Playable Ads"

    elif score >= GOOD_PRIORITY_SCORE:
        service = "Creative Strategy"

    else:
        service = "Further Qualification"

    # -----------------------------------
    # Reason
    # -----------------------------------

    reasons = []

    if industry:
        reasons.append(f"{company} operates in the {industry} industry")

    if playable:
        reasons.append("shows playable advertising potential")

    if webgl:
        reasons.append("has WebGL / HTML5 capabilities")

    if activity:
        reasons.append("has recent business activity")

    if not reasons:
        reasons.append(
            "matches several business qualification signals"
        )

    reason = ". ".join(reasons) + "."

    # -----------------------------------
    # Verified Signals
    # -----------------------------------

    verified = []

    if website:
        verified.append("Company website")

    if activity:
        verified.append("Recent activity")

    if product:
        verified.append("Current product")

    if playable:
        verified.append("Playable Ads signal")

    if webgl:
        verified.append("WebGL / HTML5 signal")

    verified_signals = ", ".join(verified)

    if not verified_signals:
        verified_signals = "No verified signals available"

    # -----------------------------------
    # Inferred Signals
    # -----------------------------------

    inferred = []

    if service == "Playable Ads":
        inferred.append("Strong opportunity for playable advertising")

    if service == "Creative Strategy":
        inferred.append("Creative optimization opportunity")

    if score >= HIGH_PRIORITY_SCORE:
        inferred.append("High-value business prospect")

    inferred_signals = ", ".join(inferred)

    if not inferred_signals:
        inferred_signals = "Additional research recommended"

    # -----------------------------------
    # Missing Information
    # -----------------------------------

    missing = []

    if not lead.get("Contact Name"):
        missing.append("Decision-maker")

    if not lead.get("Source URL"):
        missing.append("Source URL")

    if not activity:
        missing.append("Recent company activity")

    if not product:
        missing.append("Current product/game")

    if not missing:
        missing_info = "Research appears complete."

    else:
        missing_info = ", ".join(missing)

    # -----------------------------------
    # Outreach Content
    # -----------------------------------

    product_text = (
        f"your product '{product}'"
        if product else
        "your products"
    )

    activity_text = (
        f"I noticed your recent activity: {activity}. "
        if activity else
        ""
    )

    linkedin = (
        f"Hi! {activity_text}"
        f"I've been learning about {company} and {product_text}. "
        f"TARC helps game and digital companies improve acquisition through "
        f"playable ads and creative strategy. "
        f"I'd love to connect and exchange ideas."
    )

    followup = (
        f"Hi! Just following up regarding my previous message. "
        f"I believe there could be opportunities for TARC to support "
        f"{company}'s growth through creative optimization and playable ads."
    )

    subject = (
        f"Idea for {company}'s User Acquisition Strategy"
    )

    email = (
        f"Hello,\n\n"
        f"{activity_text}"
        f"I've been researching {company} and was particularly interested in "
        f"{product_text}.\n\n"
        f"TARC specializes in playable advertising, creative strategy, and "
        f"user acquisition solutions for digital products and games.\n\n"
        f"If you're exploring ways to improve campaign performance, "
        f"I'd be happy to schedule a brief conversation.\n\n"
        f"Best regards,"
    )

    return {

        "Recommended Service": service,

        "Reason": reason,

        "Verified Signals": verified_signals,

        "Inferred Signals": inferred_signals,

        "Missing Information": missing_info,

        "LinkedIn Message": linkedin,

        "Follow-up Message": followup,

        "Cold Email Subject": subject,

        "Cold Email": email,

        "Contact Name": "",

        "Contact Role": "",

        "Contact LinkedIn": "",

        "Recent Activity": activity,

        "Current Product/Game": product,

        "Playable Ads Signal": playable,

        "WebGL/HTML5 Signal": webgl,

        "Source URL": lead.get("Source URL", ""),

        "Notes": ""
    }