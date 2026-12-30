from app.graph.state import AgentState


def route_to_agents(state: AgentState) -> list[str]:

    selected_agents = state["selected_agents"]

    allowed_agents = {
        "profile_agent",
        "projects_agent",
        "learning_agent",
        "career_agent",
    }

    return [
        agent
        for agent in selected_agents
        if agent in allowed_agents
    ]