from app.graph.state import AgentState


async def learning_agent_node(state: AgentState) -> dict:

    question = state["question"]

    return {
        "agent_results": [
            f"Learning Agent received the question: {question}"
        ]
    }