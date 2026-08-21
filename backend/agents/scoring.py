def scoring_agent(state):

    technical = state["technical"]["data"]

    news = state["news"]["sentiment"]

    risk = state["risk"]

    score = 50

    if technical["trend"] == "Strong Bullish":
        score += 15

    elif technical["trend"] == "Bullish":
        score += 8

    if technical["rsi"] < 70:
        score += 10

    if technical["macd_signal"] == "Bullish":
        score += 10

    score += int(news["score"] * 15)

    score -= int(risk["score"] * 2)

    score = max(0, min(score,100))

    state["investment_score"] = score

    return state