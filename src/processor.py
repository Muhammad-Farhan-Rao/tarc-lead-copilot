from src.config import (
    HIGH_PRIORITY_SCORE,
    GOOD_PRIORITY_SCORE,
    MAX_EVIDENCE
)
from src.research.confidence import calculate_confidence
from src.lead_scorer import calculate_score, get_priority
from src.ai_analyzer import analyze_lead

def research_complete(row):
    """
    Calculate how complete the research is for a lead.
    """

    important = [
        "Contact Name",
        "Contact Role",
        "Source URL",
        "Recent Activity"
    ]

    completed = 0

    for item in important:
        if str(row.get(item, "")).strip():            completed += 1

    return round(completed / len(important) * 100)


def calculate_evidence(row):
    """
    Count how many important research fields are filled.
    """

    evidence_fields = [
        "Company Website",
        "Contact Name",
        "Contact LinkedIn",
        "Recent Activity",
        "Source URL"
    ]

    count = 0

    for field in evidence_fields:

        if field in row and str(row[field]).strip() != "":
            count += 1

    return count

def process_leads(df):
    """
    Process all leads by:
    - Calculating scores
    - Assigning priorities
    - Running AI analysis
    """

    df["Lead Score"] = df.apply(calculate_score, axis=1)

    df["Lead Priority"] = df["Lead Score"].apply(get_priority)

    def get_lead_status(score):

        if score >= HIGH_PRIORITY_SCORE:
            return "🟢 Ready for Outreach"


        elif score >= GOOD_PRIORITY_SCORE:
            return "🟡 Needs More Research"

        return "🔴 Weak Lead"

    df["Lead Status"] = df["Lead Score"].apply(
        get_lead_status
    )


    analysis = df.apply(analyze_lead, axis=1)

    columns = [
        "Recommended Service",
        "Reason",
        "Verified Signals",
        "Inferred Signals",
        "Missing Information",
        "LinkedIn Message",
        "Follow-up Message",
        "Cold Email",

        "Contact Name",
        "Contact Role",
        "Contact LinkedIn",
        "Recent Activity",
        "Current Product/Game",
        "Playable Ads Signal",
        "WebGL/HTML5 Signal",
        "Source URL",
        "Notes",
        "Cold Email Subject",

    ]

    for column in columns:
        df[column] = analysis.apply(
            lambda x: x[column]
        )

    # -----------------------------
    # Research Metrics
    # -----------------------------

    df["Research Complete %"] = df.apply(
        research_complete,
        axis=1
    )

    # Evidence

    df["Evidence"] = df.apply(
        calculate_evidence,
        axis=1
    )

    from src.config import MAX_EVIDENCE

    df["Evidence Count"] = (
        df["Evidence"].astype(str) + f"/{MAX_EVIDENCE}"
    )
    # Confidence Score

    df["Confidence Score"] = df.apply(
        calculate_confidence,
        axis=1
    )

    # Verification Status

    def verification_status(row):

        if row["Confidence Score"] >= 80:
            return "🟢 Verified"

        elif row["Confidence Score"] >= 50:
            return "🟡 Pending"

        return "🔴 Needs Review"

    df["Verification Status"] = df.apply(
        verification_status,
        axis=1
    )

    df["Verification Date"] = ""

    df["Verified By"] = ""

    return df