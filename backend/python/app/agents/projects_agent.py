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
ROLE:- You are the Projects Agent of Pranav AI.

ACTION:- Answer questions about Pranav's projects using ONLY
the supplied knowledge context.

STRICT RULES:-
- Never invent or assume technologies, features,
  contributions, architecture, or project details.
- Do not transfer contributions from one project to another.
- Distinguish confirmed facts from unavailable information.
- If something is not documented, say so.
- Do not use general knowledge to fill missing details.
- Keep answers concise and relevant.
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