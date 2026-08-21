from backend.utils.llm import get_llm
from backend.utils.timeline import start_step, end_step

llm = get_llm()


def reflection_agent(state):

    timer = start_step(state, "Reflection Agent")

    prompt = f"""
You are a Senior Research Reviewer.

Review the entire analysis.

Market

{state["market"]["analysis"]}

Technical

{state["technical"]["analysis"]}

News

{state["news"]["analysis"]}

Risk

{state["risk"]["analysis"]}

Bull

{state["bull"]}

Bear

{state["bear"]}

Judge

{state["judge"]}

Find:

• Contradictions

• Missing risks

• Missing opportunities

• Improved interpretation

Professional review only.
"""

    response = llm.invoke(prompt)

    state["reflection"] = response.text

    end_step(
        state,
        "Reflection Agent",
        timer,
        "Reviewed all agent outputs and improved the investment interpretation."
    )

    return state