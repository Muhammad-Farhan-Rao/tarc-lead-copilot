def calculate_confidence(row):
    """
    Calculate confidence score based on available research.
    """

    score = 0

    # Website exists
    if str(row.get("Company Website", "")).strip():
        score += 20

    # Contact found
    if str(row.get("Contact Name", "")).strip():
        score += 20

    # LinkedIn found
    if str(row.get("Contact LinkedIn", "")).strip():
        score += 20

    # Source available
    if str(row.get("Source URL", "")).strip():
        score += 20

    # Recent activity found
    if str(row.get("Recent Activity", "")).strip():
        score += 20

    return score