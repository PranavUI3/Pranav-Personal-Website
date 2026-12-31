from app.graph.state import AgentState
from app.llm.groq_client import generate_response
from app.rag.retriever import retrieve_chunks
from app.rag.vector_store import get_qdrant_client


async def profile_agent_node(state: AgentState) -> dict:
    question = state["question"]

    retrieval_question = (
        f"{question}\n"
        "Retrieve relevant details about Pranav's professional profile, "
        "B.Tech degree, university, academic status, semester information, "
        "technical skills, programming languages, frameworks, databases, "
        "AI engineering tools, and learning interests."
    )

    client = get_qdrant_client()

    try:
        retrieved_chunks = retrieve_chunks(
            client=client,
            question=retrieval_question,
            limit=6,
        )
    finally:
        client.close()

    context = "\n\n".join(
        chunk.get("text", "")
        for chunk in retrieved_chunks
        if chunk.get("text")
    )

    if not context:
        context = "No relevant context retrieved."

    messages = [
        {
            "role": "system",
            "content": f"""
ROLE:
You are the Profile Agent of Pranav AI.

ACTION:
Answer questions about Pranav's background, education,
academic journey, and technical skills.

STRICT RULES:
- Use ONLY the supplied knowledge context.
- Use all relevant retrieved information.
- Do not claim information is unavailable if it is present
  anywhere in the supplied context.
- Never invent personal, academic, or technical information.
- Distinguish documented skills from proficiency levels.
- Do not assume expertise just because a technology appears
  in a project.
- Clearly mention genuinely unavailable information.
- Keep answers concise and professional.
- Avoid unnecessary tables.

KNOWLEDGE CONTEXT:
{context}
""",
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