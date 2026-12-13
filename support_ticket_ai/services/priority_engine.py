class PriorityEngine:

    def calculate(
        self,
        severity,
        sentiment,
        waiting_hours,
        customer_impact
    ):

        severity_map = {
            "low": 10,
            "medium": 25,
            "high": 40,
            "critical": 50
        }

        sentiment_map = {
            "positive": 0,
            "neutral": 5,
            "negative": 15,
            "angry": 25
        }

        score = (
            severity_map[severity]
            + sentiment_map[sentiment]
            + waiting_hours
            + customer_impact
        )

        if score >= 90:
            return "Critical"

        elif score >= 70:
            return "High"

        elif score >= 40:
            return "Medium"

        return "Low"
    