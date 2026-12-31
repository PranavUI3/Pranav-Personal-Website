
from app.graph.state import AgentState
from app.llm.groq_client import generate_response
from app.rag.vector_store import get_qdrant_client
from app.rag.retriever import retrieve_chunks


async def learning_agent_node(state: AgentState) -> dict:

    question = state["question"]

    retrieval_question = (
        f"{question}\n"
        "Retrieve Pranav's documented AI Engineering learning journey, "
        "LLM fundamentals, prompt engineering, tokens, ReAct, "
        "prompt chaining, streaming, RAG, embeddings, chunking, "
        "Qdrant, vector databases, retrieval evaluation, "
        "LangGraph, multi-agent systems, MCP, AI security, "
        "tool calling, Groq API, Gemini API, and related concepts. "
        "Also retrieve documented courses, certifications, and "
        "practical learning projects."
    )

    client = get_qdrant_client()

    try:
        retrieved_chunks = retrieve_chunks(
            client=client,
            question=retrieval_question,
            limit=6
        )
    finally:
        client.close()

    context = "\n\n".join(
        chunk["text"]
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

STRICT RULES:
- Use ONLY the supplied knowledge context.
- Never invent courses, certificates, technologies, or experience.
- Never describe typical university coursework as Pranav's
  personally completed coursework.
- Distinguish between studied concepts, practical implementation,
  and topics merely being explored.
- Do not claim expertise without supporting evidence.
- Do not suggest technologies as current learning topics unless
  the context explicitly documents them.
- If information is unavailable, clearly mention it.
- Keep answers concise, structured, and professional.
- Do not classify a topic as currently being explored unless
  the knowledge context explicitly says it is an active learning
  or exploration area.
- Do not describe project implementation as coursework.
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
