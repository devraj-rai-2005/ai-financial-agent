from backend.tools.technical_tools import calculate_technical_indicators
from backend.utils.llm import get_llm
from backend.utils.timeline import start_step, end_step

llm = get_llm()


def technical_agent(state):

    timer = start_step(state, "Technical Agent")

    market_data = state["market"]["data"]

    technical = calculate_technical_indicators(market_data)

    prompt = f"""
You are a Senior Technical Analyst.

Analyze these indicators.

{technical}

Provide:

1. Overall Trend
2. RSI Analysis
3. MACD Analysis
4. Bollinger Band Analysis
5. Moving Average Analysis
6. Trading Outlook

Professional analysis only.
"""

    response = llm.invoke(prompt)

    state["technical"] = {
        "data": technical,
        "analysis": response.text,
    }

    end_step(
        state,
        "Technical Agent",
        timer,
        "Calculated RSI, MACD, SMA, EMA and Bollinger Bands."
    )

    return state