import os
import requests
from dotenv import load_dotenv
from textblob import TextBlob

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")


def get_news(query: str):

    url = (
        "https://newsapi.org/v2/everything?"
        f"q={query}"
        "&language=en"
        "&sortBy=publishedAt"
        "&pageSize=5"
        f"&apiKey={NEWS_API_KEY}"
    )

    response = requests.get(url)
    data = response.json()

    if "articles" not in data:
        return {
            "articles": [],
            "sentiment": {
                "score": 0,
                "label": "Neutral"
            }
        }

    articles = []

    sentiment_scores = []

    for article in data["articles"]:

        title = article.get("title", "")

        description = article.get("description", "")

        text = title + " " + description

        polarity = TextBlob(text).sentiment.polarity

        sentiment_scores.append(polarity)

        articles.append({
            "title": title,
            "description": description,
            "source": article["source"]["name"]
        })

    if sentiment_scores:

        score = round(sum(sentiment_scores) / len(sentiment_scores), 2)

    else:

        score = 0

    if score > 0.2:
        label = "Positive"
    elif score < -0.2:
        label = "Negative"
    else:
        label = "Neutral"

    return {

        "articles": articles,

        "sentiment": {

            "score": score,

            "label": label

        }

    }