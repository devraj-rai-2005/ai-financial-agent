from backend.utils.llm import get_llm
from backend.utils.timeline import start_step, end_step

llm = get_llm()


def judge_agent(state):

    timer = start_step(state, "Judge Agent")

    prompt = f"""
You are the Chief Investment Officer.

Bull Thesis

{state["bull"]}

Bear Thesis

{state["bear"]}

Technical

{state["technical"]["analysis"]}

Risk

{state["risk"]["analysis"]}

Decide:

1. Which side is stronger?

2. Final Recommendation

3. Why?

4. Confidence

Professional investment committee decision only.
"""

    response = llm.invoke(prompt)

    state["judge"] = response.text

    end_step(
        state,
        "Judge Agent",
        timer,
        "Compared bull and bear thesis and produced final committee decision."
    )

    return state