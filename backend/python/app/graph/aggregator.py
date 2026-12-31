from app.graph.state import AgentState
from app.llm.groq_client import generate_response, stream_response
from langgraph.config import get_stream_writer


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


async def stream_aggregator_node(state: AgentState) -> dict:

    question = state["question"]
    agent_results = state["agent_results"]

    if not agent_results:
        answer = (
            "I couldn't find enough relevant information "
            "to answer your question. Please try rephrasing it."
        )
        return {"final_answer": answer}

    context = "\n\n".join(
        f"Specialist Agent Response {index + 1}:\n{result}"
        for index, result in enumerate(agent_results)
    )

    messages = [
        {
            "role": "system",
            "content": f"""
ROLE: You are the Aggregator Agent of Pranav AI.

ACTION: Combine specialist responses into one accurate answer.

STRICT GROUNDING RULES:
- Only include facts supported by specialist responses.
- Never invent technologies, responsibilities, features or achievements.
- Do not merge contributions from different projects.
- Remove duplicated information.
- Keep the answer concise (maximum 150 words).
- Never mention internal agent names.

FORMATTING RULES:
- Organize answers using clear Markdown headings when discussing multiple topics or projects.
- When discussing projects, give each project its own heading using ###.
- Under each project heading, write a well-structured descriptive paragraph.
- Do not use bullet points or numbered lists when describing projects.
- Use bold formatting only for important technologies, project names, or key contributions within paragraphs.
- Separate different sections with a single blank line.
- Avoid unnecessary headings and excessive spacing.
- For simple questions, answer naturally in one or two paragraphs without forcing headings.
- Do not use decorative asterisks.

Specialist Agent Responses:
{context}
"""
        },
        {
            "role": "user",
            "content": question
        }
    ]

    writer = get_stream_writer()
    final_answer = ""

    async for chunk in stream_response(messages):
        final_answer += chunk
        writer({"token": chunk})

    return {"final_answer": final_answer}