import time


def start_step(state: dict, agent_name: str):
    """
    Start timer for an agent.
    """

    if "timeline" not in state:
        state["timeline"] = []

    return time.time()


def end_step(
    state: dict,
    agent_name: str,
    start_time: float,
    summary: str,
    status: str = "Completed",
):
    """
    Stop timer and save execution metadata.
    """

    end_time = time.time()

    state["timeline"].append(
        {
            "agent": agent_name,
            "status": status,
            "duration": round(end_time - start_time, 3),
            "summary": summary,
        }
    )

    return state