from app.graph.state import AgentState


async def projects_agent_node(state: AgentState) -> dict:

    question = state["question"]

    return {
        "agent_results": [
            f"Projects Agent received the question: {question}"
        ]
    }