from backend.tools.news_tools import get_news
from backend.utils.llm import get_llm
from backend.utils.timeline import start_step, end_step

llm = get_llm()


def news_agent(state):

    timer = start_step(state, "News Agent")

    symbol = state["query"]

    news = get_news(symbol)

    if "error" in news:

        state["errors"].append(news["error"])

        end_step(
            state,
            "News Agent",
            timer,
            "Failed to fetch financial news.",
            "Failed"
        )

        return state

    prompt = f"""
You are a Financial News Analyst.

Analyze the following news.

{news}

Provide:

1. Overall Sentiment

2. Major Events

3. Possible Market Impact

4. Final News Outlook

Professional analysis only.
"""

    response = llm.invoke(prompt)

    state["news"] = {
        "articles": news["articles"],
        "sentiment": news["sentiment"],
        "analysis": response.text,
    }

    end_step(
        state,
        "News Agent",
        timer,
        "Collected latest news and generated sentiment analysis."
    )

    return state