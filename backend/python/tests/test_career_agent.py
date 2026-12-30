import asyncio

from app.agents.career_agent import career_agent_node


async def main():
    state = {
        "question": "What are Pranav's career goals and what kind of internship is he looking for?",
        "conversation_id": None,
        "intent": "career_information",
        "selected_agents": ["career_agent"],
        "agent_results": [],
        "final_answer": None,
    }

    result = await career_agent_node(state)

    print("\nCareer Agent Test Result:")
    print(result["agent_results"][0])


if __name__ == "__main__":
    asyncio.run(main())