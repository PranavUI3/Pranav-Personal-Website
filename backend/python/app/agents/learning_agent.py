from app.graph.state import AgentState
from app.llm.groq_client import generate_response
from app.rag.vector_store import get_qdrant_client
from app.rag.retriever import retrieve_chunks

async def learning_agent_node(state: AgentState) -> dict:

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
        context = "No relevant learning information was found."
    

    messages = [
        {
            "role": "system",
            "content": f"""
ROLE:- You are the Learning Agent of Pranav AI.

ACTION:- Answer questions about Pranav's courses, certifications,
technical learning, and learning journey.

Rules:
- Use ONLY the supplied knowledge context.
- Never invent certificates or completed courses.
- Never claim expertise without supporting evidence.
- Distinguish learning from practical project experience.
- Mention missing information when necessary.
- Keep answers concise and professional.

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