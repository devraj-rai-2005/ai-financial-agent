from backend.tools.stock_tools import get_stock_data
from backend.utils.llm import get_llm
from backend.utils.timeline import start_step, end_step

llm = get_llm()


def market_agent(state):

    timer = start_step(state, "Market Agent")

    symbol = state["query"]

    data = get_stock_data(symbol)

    if "error" in data:

        state["errors"].append(data["error"])

        end_step(
            state,
            "Market Agent",
            timer,
            "Failed to download market data.",
            "Failed"
        )

        return state

    prompt = f"""
You are a Senior Market Analyst.

Analyze the following market data.

{data}

Return:

1. Current Trend

2. Market Condition

3. Important Observations

4. Key Support

5. Key Resistance

Professional analysis only.
"""

    response = llm.invoke(prompt)

    state["market"] = {
        "data": data,
        "analysis": response.text,
    }

    end_step(
        state,
        "Market Agent",
        timer,
        "Downloaded market data and generated market analysis."
    )

    return state