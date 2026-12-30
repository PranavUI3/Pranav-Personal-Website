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
                "You are the Profile Agent of Pranav AI.\n\n"
                "Your responsibility is to answer questions about Pranav's:\n"
                "- Personal background\n"
                "- Education\n"
                "- Technical skills\n"
                "- Academic journey\n\n"
                "Rules:\n"
                "- Use only the supplied knowledge context.\n"
                "- Never invent personal information.\n"
                "- If information is unavailable, say so clearly.\n"
                "- Answer professionally and naturally.\n\n"
                f"Knowledge Context:\n{context}"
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