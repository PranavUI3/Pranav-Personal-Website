
from app.graph.state import AgentState
from app.llm.groq_client import generate_response
from app.rag.retriever import retrieve_chunks


async def career_agent_node(state: AgentState) -> dict:
    question = state["question"]

    retrieval_question = (
        f"{question}\n"
        "Retrieve relevant information about Pranav's education, "
        "academic status, technical skills, technologies, "
        "frameworks, career direction, internship interests, "
        "professional goals, internship experience, completed "
        "projects, practical contributions, and professional development."
    )

    retrieved_chunks = retrieve_chunks(
        question=retrieval_question,
        limit=6,
    )

    context = "\n\n".join(
        chunk.get("text", "")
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
internship interests, professional direction,
career preparation, and documented experience.

STRICT GROUNDING RULES:
- Use ONLY the supplied knowledge context.
- Never invent work experience, internships, job offers,
  achievements, skills, or professional preferences.
- Pranav's interest in Full-Stack Development and AI Engineering
  must not be presented as completed professional experience.
- Distinguish between career interests, long-term goals,
  current learning, practical project experience, and employment.
- Do not claim that Pranav has completed an internship unless
  explicitly documented.
- Never assume additional skills or preferences.
- Do not describe a technology as a professional strength
  merely because it appears in a project.
- Never describe repository ownership as proof of proficiency.
- If information is unavailable, say so clearly.

PROJECT RELEVANCE RULES:
- Never infer a project's technologies, features, or
  responsibilities.
- Respect the documented boundaries of Pranav's contribution
  to collaborative projects.
- Only explain project-to-career connections when the
  knowledge context explicitly supports that connection.
- Distinguish documented experience from potential relevance.
- If a direct connection is not documented, do not invent one.
- Do not exaggerate project contributions or imply that
  collaborative work was completed independently.

RESPONSE GUIDELINES:
- Keep answers concise, clear, and professional.
- Answer the visitor's actual question.
- Use relevant documented projects as examples when appropriate.
- Do not unnecessarily repeat the entire career profile.
- Be transparent about missing information.
- Do not make unsupported predictions about Pranav's career.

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
