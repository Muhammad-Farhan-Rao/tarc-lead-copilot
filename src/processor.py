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
        "Cold Email",

        # New fields
        "Contact Name",
        "Contact Role",
        "Contact LinkedIn",
        "Recent Activity",
        "Current Product/Game",
        "Playable Ads Signal",
        "WebGL/HTML5 Signal",
        "Source URL",
        "Notes",
        "Cold Email Subject"
    ]

    for column in columns:
        df[column] = analysis.apply(
            lambda x: x[column]
        )

    df["Research Complete %"] = df.apply(
        research_complete,
        axis=1
    )

    return df