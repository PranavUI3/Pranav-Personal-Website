from app.graph.state import AgentState


async def profile_agent_node(state: AgentState) -> dict:

    question = state["question"]

    return {
        "agent_results": [
            f"Profile Agent received the question: {question}"
        ]
    }