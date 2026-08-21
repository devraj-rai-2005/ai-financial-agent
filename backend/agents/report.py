from backend.utils.llm import get_llm
from backend.utils.timeline import start_step, end_step

llm = get_llm()


def report_agent(state):

    timer = start_step(state, "Report Agent")

    prompt = f"""
Create a professional institutional investment report.

Include:

Executive Summary

Market Analysis

Technical Analysis

News Analysis

Risk Analysis

Bull Thesis

Bear Thesis

Judge Decision

Reflection

Final Recommendation

Inputs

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

Reflection

{state["reflection"]}

Professional markdown report only.
"""

    response = llm.invoke(prompt)

    state["report"] = response.text

    end_step(
        state,
        "Report Agent",
        timer,
        "Generated final institutional investment report."
    )

    return state