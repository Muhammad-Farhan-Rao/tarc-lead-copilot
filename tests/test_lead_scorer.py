from src.lead_scorer import calculate_score


def test_mobile_game_company():

    lead = {
        "Industry": "Mobile Game Studio",
        "Contact Role": "UA Manager",
        "Recent Activity": "Launching new game",
        "Playable Ads Signal": "Yes",
        "WebGL Signal": "Yes"
    }

    score = calculate_score(lead)

    assert score == 90