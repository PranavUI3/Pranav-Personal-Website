from app.graph.state import AgentState
from app.llm.groq_client import generate_response


async def aggregator_node(state: AgentState) -> dict:

    question = state["question"]
    agent_results = state["agent_results"]

    if not agent_results:
        return {
            "final_answer": (
                "I couldn't find enough relevant information "
                "to answer your question. Please try rephrasing it."
            )
        }

    context = "\n\n".join(
        f"Specialist Agent Response {index + 1}:\n{result}"
        for index, result in enumerate(agent_results)
    )

    messages = [
        {
            "role": "system",
            "content": f"""
You are the Aggregator Agent of Pranav AI.

Your responsibility is to combine responses from multiple
specialist agents into one accurate and professional answer.

Rules:
- Use only the information provided by specialist agents.
- Combine relevant information into one coherent response.
- Remove unnecessary repetition.
- Preserve important technical details.
- Never invent personal information, project features,
  achievements, skills or work experience.
- If specialist responses contain insufficient information,
  clearly mention the limitation.
- Do not mention internal agent names or system architecture
  to the visitor.
- Answer naturally and professionally.

Specialist Agent Responses:
{context}
"""
        },
        {
            "role": "user",
            "content": question
        }
    ]

    final_answer = await generate_response(messages)

    return {
        "final_answer": final_answer
    }