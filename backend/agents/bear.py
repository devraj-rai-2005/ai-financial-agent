from backend.utils.llm import get_llm
from backend.utils.timeline import start_step, end_step

llm = get_llm()


def bear_agent(state):

    timer = start_step(state, "Bear Agent")

    prompt = f"""
You are the bearish member of the investment committee.

Use ONLY these inputs.

Market

{state["market"]["analysis"]}

Technical

{state["technical"]["analysis"]}

News

{state["news"]["analysis"]}

Risk

{state["risk"]["analysis"]}

Return

• Downside risks

• Valuation concerns

• Reasons NOT to buy

Professional report only.
"""

    response = llm.invoke(prompt)

    state["bear"] = response.text

    end_step(
        state,
        "Bear Agent",
        timer,
        "Generated bearish investment thesis."
    )

    return state