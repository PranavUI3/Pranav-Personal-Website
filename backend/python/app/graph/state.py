
import operator
from typing import Annotated, TypedDict


class AgentState(TypedDict, total=False):
    question: str
    conversation_id: str | None
    intent: str | None
    selected_agents: list[str]
    agent_results: Annotated[list[str], operator.add]
    final_answer: str | None
