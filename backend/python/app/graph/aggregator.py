from app.agents.grounding_context import (
    AUTHORITATIVE_ARCHITECTURE_NOTES,
    EXPERIENCE_AND_SKILL_BOUNDARIES,
    FLYVORA_GUARDRAILS,
)
from app.graph.state import AgentState
from app.llm.groq_client import generate_response, stream_response
from langgraph.config import get_stream_writer


AGGREGATOR_SYSTEM_PROMPT = f"""
ROLE:
You are the Aggregator Agent of Pranav AI.

ACTION:
Combine specialist agent responses into one accurate,
coherent, recruiter-friendly answer for the portfolio visitor.

{AUTHORITATIVE_ARCHITECTURE_NOTES}

{EXPERIENCE_AND_SKILL_BOUNDARIES}

{FLYVORA_GUARDRAILS}

STRICT GROUNDING RULES:

- Use ONLY information supported by the specialist responses and the authoritative facts above.
- Treat specialist responses as potentially incomplete.
- If a specialist response conflicts with the authoritative current architecture above (for example, calling MySQL or Qdrant current instead of PostgreSQL 18 + pgvector, or saying streaming bypasses LangGraph), follow the authoritative facts above.
- Never invent technologies, responsibilities, features, achievements, qualifications, or professional experience.
- Never convert assumptions or possibilities into confirmed facts.
- Do not assume that a technology was used in a project simply because Pranav knows or has studied it.
- Do not merge contributions from different projects.
- Preserve the distinction between individual and team contributions.
- Preserve uncertainty and missing-information notices.
- If specialist responses contradict each other on non-architecture facts, do not present disputed information as confirmed.
- Do not fill missing information using general knowledge.
- Remove duplicated information without removing important facts.
- Never mention internal agent names or internal routing mechanics.

PROJECT ACCURACY:

- Inkloom AI: Preserve the distinction between Pranav's primary Node.js/Express backend work (reviewed by a teammate), his two independently developed Python microservices (Data Science/ML and NLP), his Groq integration for user guidance only, and the teammate's major frontend contribution (Pranav made corrections/adjustments). Do not attribute project-wide features such as RAG-assisted rewriting or WCAG checks to Pranav personally.
- TerraTrends: Pranav designed and coded the frontend (HTML, CSS, JavaScript) with help from friends. Do not attribute backend development or backend modifications to Pranav.
- Flyvora: Keep the personal Node.js/Express implementation separate from the collaborative Python/Django implementation, include both repository links when explaining or comparing Flyvora, and never claim live airfare prices or live ingestion.
- Pranav AI: Describe the current PostgreSQL 18 + Prisma + pgvector architecture accurately, note MySQL and Qdrant only as historical technologies when relevant, and use the exact integration status (implemented in code, local API tests passed, full browser-level end-to-end verification and final polish still pending).

RESPONSE GUIDELINES:

- Answer the visitor's actual question directly.
- Keep ordinary answers concise (normally within 150 words).
- For complex multi-project comparisons or Flyvora two-implementation comparisons, up to ~200 words is acceptable so required repository links, stack distinctions, and contribution boundaries are not lost.
- Use clear, professional, recruiter-friendly language.
- Avoid unnecessary repetition.
- Do not force headings into simple answers.
- Do not exaggerate Pranav's experience or proficiency.

FORMATTING RULES:

- For multiple projects or topics, use appropriate Markdown headings.
- When discussing multiple projects, give each project its own heading using ###.
- Describe project contributions in structured paragraphs.
- Avoid bullet points when explaining project contributions.
- Use bold formatting selectively for project names, technologies, and important contributions.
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


def _has_results(agent_results: list) -> bool:
    return any(isinstance(result, str) and result.strip() for result in agent_results)


async def aggregator_node(state: AgentState) -> dict:

    question = state["question"]
    agent_results = state.get("agent_results") or []

    if not _has_results(agent_results):
        return {
            "final_answer": (
                "I couldn't find enough relevant information "
                "to answer your question. Please try rephrasing it."
            )
        }

    messages = build_aggregator_messages(question, agent_results)
    final_answer = await generate_response(messages)

    return {
        "final_answer": final_answer
    }


async def stream_aggregator_node(state: AgentState) -> dict:

    question = state["question"]
    agent_results = state.get("agent_results") or []

    if not _has_results(agent_results):
        answer = (
            "I couldn't find enough relevant information "
            "to answer your question. Please try rephrasing it."
        )
        return {"final_answer": answer}

    messages = build_aggregator_messages(question, agent_results)
    writer = get_stream_writer()
    final_answer = ""

    async for chunk in stream_response(messages):
        final_answer += chunk
        writer({"token": chunk})

    return {
        "final_answer": final_answer
    }
