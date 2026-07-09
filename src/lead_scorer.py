# Scoring values
INDUSTRY_SCORE = 25
ROLE_SCORE = 25
SIZE_SCORE = 20
SERVICE_SCORE = 30


def calculate_score(lead):
    score = 0

    industry = str(lead["Industry"]).lower()
    role = str(lead["Contact Role"]).lower()
    company_size = str(lead["Company Size"]).lower()
    service = str(lead["Recommended TARC Service"]).lower()

    # Industry
    if any(word in industry for word in [
        "game", "gaming", "mobile", "browser",
        "interactive", "advertising"
    ]):
        score += INDUSTRY_SCORE

    # Contact Role
    if any(word in role for word in [
        "marketing", "growth", "business",
        "partnership", "product", "director"
    ]):
        score += ROLE_SCORE

    # Company Size
    if any(size in company_size for size in [
        "201", "501", "1001", "5001", "10000"
    ]):
        score += SIZE_SCORE

    # Recommended Service
    if any(service_name in service for service_name in [
        "playable",
        "unity",
        "html5",
        "interactive",
        "ui/ux"
    ]):
        score += SERVICE_SCORE

    return min(score, 100)


def get_priority(score):

    if score >= 80:
        return "High Priority"

    elif score >= 60:
        return "Good Lead"

    elif score >= 40:
        return "Needs More Research"

    return "Low Priority"