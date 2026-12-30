from langgraph.types import Send

from app.graph.state import AgentState


def route_to_agents(state: AgentState):

    selected_agents = state["selected_agents"]

    allowed_agents = {
        "profile_agent",
        "projects_agent",
        "learning_agent",
        "career_agent",
    }

    valid_agents = [
        agent
        for agent in selected_agents
        if agent in allowed_agents
    ]

    if not valid_agents:
        return [Send("fallback", state)]

    return [
        Send(agent, state)
        for agent in valid_agents
    ]