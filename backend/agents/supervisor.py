from backend.utils.timeline import start_step, end_step


def supervisor_agent(state):

    timer = start_step(state, "Supervisor")

    state["errors"] = []

    end_step(
        state,
        "Supervisor",
        timer,
        "Initialized financial analysis workflow."
    )

    return state