import re


def analyze_risk(message):
    """Identify potential phishing indicators."""

    text = message.lower()
    indicators = []
    score = 0

    patterns = {
        "Urgent language": (
            r"\b(urgent|immediately|act now)\b", 20
        ),
        "Sensitive information request": (
            r"\b(password|credentials|credit card|pin)\b", 30
        ),
        "Account verification request": (
            r"\b(verify|suspended|account recovery)\b", 20
        ),
        "External link detected": (
            r"https?://\S+|www\.\S+", 15
        ),
        "Financial incentive": (
            r"\b(prize|winner|free gift|reward)\b", 15
        )
    }

    for indicator, (pattern, weight) in patterns.items():
        if re.search(pattern, text):
            indicators.append(indicator)
            score += weight

    score = min(score, 100)

    if score >= 60:
        level = "High"
    elif score >= 30:
        level = "Medium"
    else:
        level = "Low"

    return {
        "risk_score": score,
        "risk_level": level,
        "indicators": indicators
    }
