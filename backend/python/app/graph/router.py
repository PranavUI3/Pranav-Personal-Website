
from langgraph.types import Send

from app.graph.state import AgentState


ALLOWED_AGENTS = {
    "profile_agent",
    "projects_agent",
    "learning_agent",
    "career_agent",
}


def route_to_agents(state: AgentState):

    selected_agents = state.get("selected_agents") or []

    if not isinstance(selected_agents, list):
        selected_agents = []

    valid_agents = list(dict.fromkeys(
        agent
        for agent in selected_agents
        if isinstance(agent, str) and agent in ALLOWED_AGENTS
    ))

    if not valid_agents:
        return [Send("fallback", state)]

    return [
        Send(agent, state)
        for agent in valid_agents
    ]
