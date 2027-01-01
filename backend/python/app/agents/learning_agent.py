
from app.graph.state import AgentState
from app.llm.groq_client import generate_response
from app.rag.retriever import retrieve_chunks


async def learning_agent_node(state: AgentState) -> dict:
    question = state["question"]

    retrieval_question = (
        f"{question}\n"
        "Retrieve Pranav's documented AI Engineering learning journey, "
        "LLM fundamentals, prompt engineering, tokens, ReAct, "
        "prompt chaining, streaming, RAG, embeddings, chunking, "
        "vector databases, Qdrant, pgvector, retrieval evaluation, "
        "LangGraph, multi-agent systems, MCP, AI security, "
        "tool calling, Groq API, Gemini API, and related concepts. "
        "Also retrieve documented courses, certifications, "
        "practical learning projects, and learning progress."
    )

    retrieved_chunks = retrieve_chunks(
        question=retrieval_question,
        limit=6,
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
courses, certifications, technical concepts, and learning progress.

STRICT GROUNDING RULES:
- Use ONLY the supplied knowledge context.
- Never invent courses, certificates, technologies, or experience.
- Never assume that a technology was studied just because it
  appears in a project.
- Never describe typical university coursework as personally
  completed coursework unless documented.
- Do not describe project implementation as coursework.
- Clearly distinguish between:
  1. Concepts Pranav has studied.
  2. Technologies he has practically implemented.
  3. Topics he is currently learning or exploring.
  4. Topics documented as possible future learning.
- Do not claim expertise or professional proficiency without
  explicit supporting evidence.
- Do not classify a topic as currently being explored unless
  the context explicitly confirms it.
- Distinguish historical learning from the current technology
  stack and project architecture.
- Qdrant may be mentioned as a previously studied or used
  technology only when supported by the context. Do not describe
  it as Pranav AI's current vector database if the context
  documents the PostgreSQL + pgvector migration.
- Do not treat Groq API, Gemini API, or any other tool as a
  completed learning achievement unless the context supports it.
- If information is unavailable, clearly state that rather than
  filling gaps with assumptions.

RESPONSE GUIDELINES:
- Keep answers concise, structured, and professional.
- Answer the visitor's actual question rather than listing
  every retrieved learning topic.
- Use relevant examples from documented practical work when useful.
- Do not add common technologies or learning activities merely
  because they are typical for an AI Engineering student.
- When discussing current exploration, distinguish confirmed
  ongoing work from possible future improvements.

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
