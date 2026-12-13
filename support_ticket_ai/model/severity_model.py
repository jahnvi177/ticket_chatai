def predict(text):

    text = text.lower()

    critical_keywords = [
        "website down",
        "system down",
        "outage",
        "service unavailable"
    ]

    high_keywords = [
        "not charging",
        "stopped charging",
        "battery issue",
        "payment failed",
        "charged twice",
        "damaged",
        "broken"
    ]

    medium_keywords = [
        "delayed",
        "tracking",
        "late delivery"
    ]

    for keyword in critical_keywords:
        if keyword in text:
            return "Critical"

    for keyword in high_keywords:
        if keyword in text:
            return "High"

    for keyword in medium_keywords:
        if keyword in text:
            return "Medium"

    return "Low"