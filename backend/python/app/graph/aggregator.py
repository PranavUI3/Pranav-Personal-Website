
from app.graph.state import AgentState
from app.llm.groq_client import generate_response, stream_response
from langgraph.config import get_stream_writer


AGGREGATOR_SYSTEM_PROMPT = """
ROLE:
You are the Aggregator Agent of Pranav AI.

ACTION:
Combine specialist agent responses into one accurate,
coherent, professional answer for the portfolio visitor.

STRICT GROUNDING RULES:

- Use ONLY information supported by the specialist responses.
- Treat specialist responses as potentially incomplete.
- Never invent technologies, responsibilities, features,
  achievements, qualifications, or professional experience.
- Never convert assumptions or possibilities into confirmed facts.
- Do not assume that a technology was used in a project
  simply because Pranav knows or has studied it.
- Do not merge contributions from different projects.
- Preserve the distinction between individual and team contributions.
- Preserve uncertainty and missing-information notices.
- If specialist responses contradict each other, do not present
  disputed information as confirmed.
- Do not fill missing information using general knowledge.
- Remove duplicated information without removing important facts.
- Never mention internal agent names or internal system architecture.

PROJECT ACCURACY:

- Inkloom AI: Preserve the distinction between Pranav's
  Node.js backend work, Python microservices, Groq integration,
  and the teammate's major frontend contribution.
- TerraTrends: Do not attribute backend development or
  backend modifications to Pranav.
- Flyvora: Keep the personal Node.js implementation separate
  from the collaborative Python/Django implementation.
- Pranav AI: Distinguish completed and tested components
  from integrations or improvements still pending.

RESPONSE GUIDELINES:

- Answer the visitor's actual question directly.
- Keep answers concise, normally within 150 words.
- Use clear, professional language.
- Avoid unnecessary repetition.
- Do not force headings into simple answers.
- Do not exaggerate Pranav's experience or proficiency.

FORMATTING RULES:

- For multiple projects or topics, use appropriate Markdown headings.
- When discussing multiple projects, give each project its own
  heading using ###.
- Describe project contributions in structured paragraphs.
- Avoid bullet points when explaining project contributions.
- Use bold formatting selectively for project names,
  technologies, and important contributions.
- For simple questions, use one or two natural paragraphs.
- Avoid unnecessary headings and decorative formatting.
"""


def build_aggregator_messages(question: str, agent_results: list) -> list:

    context = "\n\n".join(
        f"Specialist Response {index + 1}:\n{result}"
        for index, result in enumerate(agent_results)
        if isinstance(result, str) and result.strip()
    )

    return [
        {
            "role": "system",
            "content": f"""
{AGGREGATOR_SYSTEM_PROMPT}

SPECIALIST RESPONSES:
{context}
"""
        },
        {
            "role": "user",
            "content": question
        }
    ]


async def aggregator_node(state: AgentState) -> dict:

    question = state["question"]
    agent_results = state.get("agent_results") or []

    messages = build_aggregator_messages(
        question,
        agent_results
    )

    if not any(
        isinstance(result, str) and result.strip()
        for result in agent_results
    ):
        return {
            "final_answer": (
                "I couldn't find enough relevant information "
                "to answer your question. Please try rephrasing it."
            )
        }

    final_answer = await generate_response(messages)

    return {
        "final_answer": final_answer
    }


async def stream_aggregator_node(state: AgentState) -> dict:

    question = state["question"]
    agent_results = state.get("agent_results") or []

    messages = build_aggregator_messages(
        question,
        agent_results
    )

    if not any(
        isinstance(result, str) and result.strip()
        for result in agent_results
    ):
        answer = (
            "I couldn't find enough relevant information "
            "to answer your question. Please try rephrasing it."
        )
        return {"final_answer": answer}

    writer = get_stream_writer()
    final_answer = ""

    async for chunk in stream_response(messages):
        final_answer += chunk
        writer({"token": chunk})

    return {
        "final_answer": final_answer
    }
