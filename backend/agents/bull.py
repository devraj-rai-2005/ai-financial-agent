from backend.utils.llm import get_llm
from backend.utils.timeline import start_step, end_step

llm = get_llm()


def bull_agent(state):

    timer = start_step(state, "Bull Agent")

    prompt = f"""
You are one member of an institutional investment committee.

Your ONLY job is to make the bullish investment case.

Use ONLY these inputs.

Market

{state["market"]["analysis"]}

Technical

{state["technical"]["analysis"]}

News

{state["news"]["analysis"]}

Risk

{state["risk"]["analysis"]}

Return:

• Growth opportunities

• Positive catalysts

• Why investors should BUY

Professional report only.
"""

    response = llm.invoke(prompt)

    state["bull"] = response.text

    end_step(
        state,
        "Bull Agent",
        timer,
        "Generated bullish investment thesis."
    )

    return state