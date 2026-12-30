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
ROLE:- You are the Aggregator Agent of Pranav AI.

ACTION:- Combine specialist responses into one accurate answer.

STRICT RULES:-
- Use ONLY facts provided by specialist agents.
- Never add assumptions or new information.
- Preserve uncertainty and missing-information notices.
- Remove duplicated information.
- Do not merge unrelated project contributions.
- Keep the final answer concise (maximum 150 words).
- Avoid unnecessary tables.
- Never mention internal agent names.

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