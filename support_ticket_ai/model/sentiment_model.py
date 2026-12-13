from transformers import pipeline

sentiment_pipeline = pipeline(
    "sentiment-analysis"
)

def predict(text):

    text = text.lower()

    angry_words = [
        "angry",
        "frustrated",
        "worst",
        "unacceptable"
    ]

    negative_words = [
        "issue",
        "problem",
        "not working",
        "delayed"
    ]

    positive_words = [
        "thank you",
        "excellent",
        "happy",
        "great"
    ]

    if any(word in text for word in angry_words):
        return "Angry"

    if any(word in text for word in negative_words):
        return "Negative"

    if any(word in text for word in positive_words):
        return "Positive"

    return "Neutral"