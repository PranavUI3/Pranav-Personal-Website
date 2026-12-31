import asyncio

from app.graph.builder import graph


async def main():

    initial_state = {
        "question": """
Explain my AI Engineering learning journey. Which concepts and technologies have I studied, and which areas am I currently exploring?”""",
        "conversation_id": None,
        "intent": None,
        "selected_agents": [],
        "agent_results": [],
        "final_answer": None
    }

    result = await graph.ainvoke(initial_state)

    print("\n--- LangGraph Execution Result ---")

    print("\nQuestion:")
    print(result["question"])

    print("\nIntent:")
    print(result["intent"])

    print("\nSelected Agents:")
    print(result["selected_agents"])

    print("\nSpecialist Agent Results:")
    for index, answer in enumerate(result["agent_results"], start=1):
        print(f"\nAgent Result {index}:")
        print(answer)

    print("\nFinal Aggregated Answer:")
    print(result["final_answer"])


if __name__ == "__main__":
    asyncio.run(main())