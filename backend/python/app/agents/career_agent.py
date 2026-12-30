from app.graph.state import AgentState
from app.llm.groq_client import generate_response
from app.rag.vector_store import get_qdrant_client
from app.rag.retriever import retrieve_chunks

async def career_agent_node(state: AgentState) -> dict:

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
        context = "No relevant career information was found."

    messages = [
        {
            "role": "system",
            "content": f"""
You are the Career Agent of Pranav AI.

Your responsibility is to answer questions about Pranav's:
- Career goals and professional direction.
- Internship interests.
- Software and AI Engineering ambitions.
- Professional development.

Rules:
- Use only the supplied knowledge context.
- Never invent work experience, internships or job offers.
- Clearly distinguish career goals from completed professional experience.
- Do not claim that Pranav has an internship unless the context confirms it.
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