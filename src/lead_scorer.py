# Scoring values
MOBILE_GAME_SCORE = 20
AGENCY_SCORE = 15
ROLE_SCORE = 20
ACTIVITY_SCORE = 15
PLAYABLE_SCORE = 20
WEBGL_SCORE = 15


def calculate_score(lead):
    score = 0

    industry = str(lead["Industry"]).lower()
    role = str(lead["Contact Role"]).lower()
    activity = str(lead["Recent Activity"]).lower()
    playable = str(lead["Playable Ads Signal"]).lower()
    webgl = str(lead["WebGL Signal"]).lower()

    if "mobile game" in industry or "publisher" in industry:
        score += MOBILE_GAME_SCORE

    elif "performance marketing" in industry or "agency" in industry:
        score += AGENCY_SCORE

    if any(word in role for word in ["ua", "marketing", "growth", "creative"]):
        score += ROLE_SCORE

    if "launch" in activity or "testing" in activity:
        score += ACTIVITY_SCORE

    if playable == "yes":
        score += PLAYABLE_SCORE

    if webgl == "yes":
        score += WEBGL_SCORE

    return min(score, 100)


def get_priority(score):

    if score >= 80:
        return "High Priority"

    elif score >= 60:
        return "Good Lead"

    elif score >= 40:
        return "Needs More Research"

    return "Low Priority"