import asyncio

from app.agents.learning_agent import learning_agent_node


async def main():
    state = {
        "question": "What AI Engineering concepts has Pranav studied?",
        "conversation_id": None,
        "intent": "learning_information",
        "selected_agents": ["learning_agent"],
        "agent_results": [],
        "final_answer": None,
    }

    result = await learning_agent_node(state)

    print("\nLearning Agent Test Result:")
    print(result["agent_results"][0])


if __name__ == "__main__":
    asyncio.run(main())