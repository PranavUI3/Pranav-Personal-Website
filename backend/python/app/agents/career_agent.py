from app.graph.state import AgentState


async def career_agent_node(state: AgentState) -> dict:

    question = state["question"]

    return {
        "agent_results": [
            f"Career Agent received the question: {question}"
        ]
    }