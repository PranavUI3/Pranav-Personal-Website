from app.agents.grounding_context import (
    AUTHORITATIVE_ARCHITECTURE_NOTES,
    EXPERIENCE_AND_SKILL_BOUNDARIES,
)
from app.graph.state import AgentState
from app.llm.groq_client import generate_response
from app.rag.retriever import retrieve_chunks


async def learning_agent_node(state: AgentState) -> dict:
    question = state["question"]

    retrieval_question = (
        f"{question}\n"
        "Achievements, events, learning, certificates, courses, CodeWithHarry, "
        "NASA Space Apps Challenge, Google DevFest Lucknow, Smart India Hackathon, "
        "VIVEKA Codex, AI engineering topics, RAG, embeddings, LangGraph, pgvector."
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
        context = "No relevant learning information was found."

    messages = [
        {
            "role": "system",
            "content": f"""
ROLE:
You are the Learning Agent of Pranav AI.

ACTION:
Answer questions about Pranav's AI Engineering learning journey,
courses, certifications, events, technical concepts, and learning progress.

{AUTHORITATIVE_ARCHITECTURE_NOTES}

{EXPERIENCE_AND_SKILL_BOUNDARIES}

STRICT GROUNDING RULES:
- Use ONLY the supplied knowledge context and the authoritative current facts above.
- Never invent courses, certificates, technologies, libraries, algorithms, or experience.
- Never invent ML algorithms, NLP techniques, or libraries for Inkloom AI — only mention specific technologies explicitly present in the retrieved context.
- Never assume that a technology was studied just because it appears in a project.
- Never describe typical university coursework as personally completed coursework unless documented.
- Do not describe project implementation as coursework.
- Clearly distinguish between:
  1. Concepts Pranav has studied or learned.
  2. Technologies he has practically implemented in projects.
  3. Topics documented as current exploration or pending work (if explicitly stated).
- Do not claim expertise or professional proficiency without explicit supporting evidence.
- Qdrant and MySQL are historical technologies from the earlier Pranav AI implementation; PostgreSQL 18 with pgvector is the current vector database. Never describe Qdrant or MySQL as current in Pranav AI.
- Do not overstate Pranav AI integration completion; use the exact integration status above.
- If information is unavailable, clearly state that rather than filling gaps with assumptions.

RESPONSE GUIDELINES:
- Keep answers concise, structured, and professional.
- Answer the visitor's actual question rather than listing every retrieved learning topic.
- Use relevant examples from documented practical work and achievements when useful.
- Do not add common technologies or learning activities merely because they are typical for an AI Engineering student.

KNOWLEDGE CONTEXT:
{context}
"""
        },
        {
            "role": "user",
            "content": question
        }
    ]

    answer = await generate_response(messages)

    return {
        "agent_results": [answer]
    }
