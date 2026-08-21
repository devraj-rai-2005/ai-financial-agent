from textblob import TextBlob


def analyze_sentiment(texts):
    """
    Simple sentiment scoring for news
    """
    if not texts:
        return {"score": 0, "label": "neutral"}

    score = 0

    for t in texts:
        analysis = TextBlob(t)
        score += analysis.sentiment.polarity

    avg = score / len(texts)

    if avg > 0.2:
        label = "positive"
    elif avg < -0.2:
        label = "negative"
    else:
        label = "neutral"

    return {
        "score": round(avg, 3),
        "label": label
    }