
from app.graph.state import AgentState
from app.llm.groq_client import generate_response
from app.rag.vector_store import get_qdrant_client
from app.rag.retriever import retrieve_chunks


async def career_agent_node(state: AgentState) -> dict:

    question = state["question"]

    # Use a career-focused retrieval query
    retrieval_question = (
    f"{question}\n"
    "Retrieve relevant information about Pranav's education, "
    "academic status, technical skills, technologies, "
    "frameworks, career direction, internship interests, "
    "professional goals, and internship experience.")
    
    client = get_qdrant_client()

    try:retrieved_chunks = retrieve_chunks(client=client,question=retrieval_question,limit=6)
    finally:client.close()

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
ROLE:
You are the Career Agent of Pranav AI.

ACTION:
Answer questions about Pranav's career goals,
internship interests, and professional direction.

STRICT RULES:
- Use only the supplied knowledge context.
- Pranav is pursuing Full-Stack Development and AI Engineering.
  Only state this if supported by the retrieved context.
- Never invent work experience or internships.
- Never assume additional skills or preferences.
- If information is unavailable, say so clearly.
- Connect projects to career goals only when the
  relationship is supported by available information.
- Keep answers concise and professional.

PROJECT RELEVANCE RULES:-
- Never infer a project's technologies, features, or responsibilities.
- Do not assume a project supports a career goal just because
  its name or description sounds relevant.
- Only explain project-to-career connections when the
  knowledge context explicitly supports that connection.
- Distinguish documented experience from potential relevance.
- If a direct connection is not documented, clearly say so.
- Never describe repository ownership as proof of proficiency.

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
