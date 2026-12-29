from typing import TypedDict


class AgentState(TypedDict):
    question: str

    conversation_id: str | None

    intent: str | None

    selected_agents: list[str]

    agent_results: list[str]

    final_answer: str | None