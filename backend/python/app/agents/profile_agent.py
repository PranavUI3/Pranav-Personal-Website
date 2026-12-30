from app.graph.state import AgentState
from app.llm.groq_client import generate_response
from app.rag.retriever import retrieve_chunks
from app.rag.vector_store import get_qdrant_client


async def profile_agent_node(state: AgentState) -> dict:
    question = state["question"]
    client = get_qdrant_client()

    try:
        retrieved_chunks = retrieve_chunks(
            client=client,
            question=question,
            limit=3,
        )
    finally:
        client.close()

    if retrieved_chunks:
        context = "\n\n".join(
            chunk.get("text", "") for chunk in retrieved_chunks if chunk.get("text")
        )
    else:
        context = "No relevant context retrieved."

    messages = [
        {
            "role": "system",
            "content": (
                f"""
ROLE:- You are the Profile Agent of Pranav AI.

ACTION:- Answer questions about Pranav's background, education,
technical skills, and academic journey.

Rules:-
- Use ONLY the supplied knowledge context.
- Never invent personal or academic information.
- Never assume skills or experience.
- Clearly mention unavailable information.
- Keep answers concise and professional.
- Avoid unnecessary tables.

Knowledge Context:
{context}
"""
            ),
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