import asyncio

from app.graph.builder import graph


async def main():

    initial_state = {
        "question": "Tell me about your education and technical skills.",
        "conversation_id": None,
        "intent": None,
        "selected_agents": [],
        "agent_results": [],
        "final_answer": None
    }

    result = await graph.ainvoke(initial_state)

    print("\n--- LangGraph Execution Result ---")
    print("Question:", result["question"])
    print("Intent:", result["intent"])
    print("Selected Agents:", result["selected_agents"])


if __name__ == "__main__":
    asyncio.run(main())