import asyncio

from app.agents.profile_agent import profile_agent_node


async def main():
    state = {
        "question": "What is Pranav's educational background?",
        "conversation_id": None,
        "intent": "profile_information",
        "selected_agents": ["profile_agent"],
        "agent_results": [],
        "final_answer": None,
    }

    result = await profile_agent_node(state)

    print("\nProfile Agent Test Result:")
    print(result["agent_results"][0])


if __name__ == "__main__":
    asyncio.run(main())