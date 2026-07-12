from src.lead_scorer import calculate_score, get_priority
from src.ai_analyzer import analyze_lead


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

        if score >= 90:
            return "🟢 Ready for Outreach"

        elif score >= 70:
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
        "Cold Email"
    ]

    for column in columns:
        df[column] = analysis.apply(
            lambda x: x[column]
        )

    return df