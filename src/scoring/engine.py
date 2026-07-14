def explain_score(row):
    """
    Returns a detailed score breakdown.
    """

    breakdown = {}

    # Industry
    if row["Industry"] in [
        "Gaming",
        "Mobile Games",
        "Game Development"
    ]:
        breakdown["Industry Match"] = 20
    else:
        breakdown["Industry Match"] = 10

    # Company Size
    size = str(row.get("Company Size", "")).lower()

    if "500" in size or "1000" in size:
        breakdown["Company Size"] = 10
    else:
        breakdown["Company Size"] = 5

    # Lead Score
    breakdown["Current Score"] = row["Lead Score"]

    return breakdown