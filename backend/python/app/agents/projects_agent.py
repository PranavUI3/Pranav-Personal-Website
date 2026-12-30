from app.graph.state import AgentState
from app.llm.groq_client import generate_response
from app.rag.vector_store import get_qdrant_client
from app.rag.retriever import retrieve_chunks


async def projects_agent_node(state: AgentState) -> dict:

    question = state["question"]

    client = get_qdrant_client()

    try:
        retrieved_chunks = retrieve_chunks(
            client=client,
            question=question,
            limit=3
        )
    finally:
        client.close()

    context = "\n\n".join(
    chunk["text"]
    for chunk in retrieved_chunks
    if chunk.get("text")
    )
    
    if not context:
        context = "No relevant project information was found."
    

    messages = [
        {
            "role": "system",
            "content": f"""
You are the Projects Agent of Pranav AI.

Your responsibility is to answer questions about Pranav's projects.

You should cover:
- Project purpose and functionality.
- Technologies and architecture.
- Pranav's contributions.
- Technical implementation and challenges.

Rules:
- Use only the supplied knowledge context.
- Never invent project features or contributions.
- Clearly distinguish Pranav's individual work from team contributions.
- If information is unavailable, say so clearly.
- Answer professionally and naturally.

Knowledge Context:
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