import asyncio

from app.agents.supervisor import supervisor_node


async def main():

    test_questions = [
        "Tell me about your education and technical skills.",
        "Explain your TerraTrend project.",
        "What AI engineering concepts have you learned?",
        "What kind of internship are you looking for?",
        "Tell me about your background and projects."
    ]

    for question in test_questions:

        state = {
            "question": question,
            "conversation_id": None,
            "intent": None,
            "selected_agents": [],
            "agent_results": [],
            "final_answer": None
        }

        result = await supervisor_node(state)

        print("\nQuestion:", question)
        print("Intent:", result["intent"])
        print("Selected Agents:", result["selected_agents"])
        print("-" * 60)


if __name__ == "__main__":
    asyncio.run(main())