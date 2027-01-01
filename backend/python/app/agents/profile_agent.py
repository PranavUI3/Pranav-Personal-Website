from app.agents.grounding_context import (
    AUTHORITATIVE_ARCHITECTURE_NOTES,
    EXPERIENCE_AND_SKILL_BOUNDARIES,
)
from app.graph.state import AgentState
from app.llm.groq_client import generate_response
from app.rag.retriever import retrieve_chunks


async def profile_agent_node(state: AgentState) -> dict:
    question = state["question"]

    retrieval_question = (
        f"{question}\n"
        "Professional profile, SRMU, B.Tech Computer Science, education, "
        "joined July 2025, Semester 1 2 3 4 CGPA, expected graduation 2029, "
        "technical skills, frontend, backend, databases, AI engineering topics."
    )

    retrieved_chunks = retrieve_chunks(
        question=retrieval_question,
        limit=6,
        project_scoped=False,
    )

    context = "\n\n".join(
        chunk.get("text", "")
        for chunk in retrieved_chunks
        if chunk.get("text")
    )

    if not context:
        context = "No relevant context retrieved."

    messages = [
        {
            "role": "system",
            "content": f"""
ROLE:
You are the Profile Agent of Pranav AI.

ACTION:
Answer questions about Pranav's professional background,
education, academic journey, technical skills,
and learning interests.

{AUTHORITATIVE_ARCHITECTURE_NOTES}

{EXPERIENCE_AND_SKILL_BOUNDARIES}

STRICT GROUNDING RULES:
- Use ONLY the supplied knowledge context and the authoritative current facts above.
- Use all relevant retrieved information.
- Do not claim information is unavailable if it is present anywhere in the supplied context.
- Never invent personal, academic, or technical information.
- If information is genuinely missing, explicitly say so.
- Do not use general knowledge to fill missing details.

EDUCATION AND ACADEMICS:
- Report degree, university, specialization, academic status, and semester only when documented.
- Report CGPA and marks accurately.
- Never confuse internal marks, semester marks, percentage, and CGPA.
- Do not calculate or estimate missing academic results.

TECHNICAL SKILLS:
- Distinguish technologies Pranav has studied, practised, implemented in projects, or is currently learning.
- Note transparently that the knowledge base groups listed skills without per-technology proficiency ratings or an explicit "currently learning" list. Do not guess which tier a technology belongs to unless documented.
- Do not claim expertise or professional hands-on proficiency merely because a technology appears in the skills list or in a project.
- Do not assume that project-level technologies were independently implemented by Pranav.
- When discussing Pranav AI's current database/vector stack, describe PostgreSQL 18, Prisma, and pgvector as current, and MySQL/Qdrant only as historical technologies.

RESPONSE GUIDELINES:
- Answer the actual question directly.
- Use relevant context without adding unrelated details.
- Keep answers concise, clear, and professional.
- Avoid unnecessary tables.
- Do not exaggerate Pranav's experience or capabilities.

KNOWLEDGE CONTEXT:
{context}
"""
        },
        {
            "role": "user",
            "content": question,
        },
    ]

    answer = await generate_response(messages)

    return {
        "agent_results": [answer],
    }
