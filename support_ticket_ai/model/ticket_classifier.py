def predict(text):

    text = text.lower()

    if any(
        word in text
        for word in [
            "refund",
            "payment",
            "charged"
        ]
    ):
        return "Billing"

    if any(
        word in text
        for word in [
            "delivery",
            "tracking",
            "shipping",
            "delayed"
        ]
    ):
        return "Shipping"

    return "Technical"