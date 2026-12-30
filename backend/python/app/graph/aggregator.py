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

STRICT GROUNDING RULES:-
- Treat specialist responses as potentially incomplete or inaccurate.
- Only include facts clearly supported by the provided responses.
- Do not convert assumptions, guesses, or possibilities into facts.
- Never invent project technologies, responsibilities, features,
  achievements, or professional experience.
- Do not assume that a project used a particular technology
  simply because Pranav knows that technology.
- Do not merge contributions from different projects.
- Preserve uncertainty and missing-information notices.
- If specialist responses contradict each other, avoid presenting
  the disputed information as a confirmed fact.
- Remove duplicated information.
- Keep the answer concise (maximum 150 words).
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