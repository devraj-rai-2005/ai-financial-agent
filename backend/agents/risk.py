from backend.utils.llm import get_llm
from backend.utils.timeline import start_step, end_step

llm = get_llm()


def risk_agent(state):

    timer = start_step(state, "Risk Agent")

    market = state["market"]["data"]
    news = state["news"]["sentiment"]

    volatility = market["volatility"]
    sentiment = news["score"]

    score = volatility * (1 - sentiment)

    if score < 20:
        level = "Low Risk"
    elif score < 40:
        level = "Medium Risk"
    else:
        level = "High Risk"

    prompt = f"""
You are a Financial Risk Analyst.

Risk Score : {score:.2f}

Risk Level : {level}

Volatility : {volatility}

Sentiment : {sentiment}

Provide a professional investment risk assessment.
"""

    response = llm.invoke(prompt)

    state["risk"] = {
        "score": round(score, 2),
        "level": level,
        "analysis": response.text,
    }

    end_step(
        state,
        "Risk Agent",
        timer,
        "Calculated portfolio risk and generated risk assessment."
    )

    return state