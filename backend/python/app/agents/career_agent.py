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
ROLE:- You are the Career Agent of Pranav AI.

ACTION:- Answer questions about Pranav's career goals,
internship interests, and professional direction.

STRICT RULES:-
- Use ONLY the supplied knowledge context.
- Never invent work experience, internships, or achievements.
- Never assume skills or career preferences.
- Do not present future plans as completed work.
- If information is unavailable, say so clearly.
- Keep answers concise and professional.
- Avoid unnecessary tables and lengthy explanations.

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