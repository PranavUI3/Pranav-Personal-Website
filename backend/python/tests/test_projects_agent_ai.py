import asyncio

from app.agents.projects_agent import projects_agent_node


async def main():
    state = {
        "question": "Explain TerraTrends and the technologies used to build it.",
        "conversation_id": None,
        "intent": "project_information",
        "selected_agents": ["projects_agent"],
        "agent_results": [],
        "final_answer": None,
    }

    result = await projects_agent_node(state)

    print("\nProjects Agent AI Test Result:")
    print(result["agent_results"][0])


if __name__ == "__main__":
    asyncio.run(main())