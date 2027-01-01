
from app.graph.state import AgentState
from app.llm.groq_client import generate_response
from app.rag.retriever import retrieve_chunks


async def profile_agent_node(state: AgentState) -> dict:
    question = state["question"]

    retrieval_question = (
        f"{question}\n"
        "Retrieve relevant details about Pranav's professional profile, "
        "B.Tech degree, university, academic status, semester information, "
        "academic performance, technical skills, programming languages, "
        "frameworks, databases, AI engineering tools, and learning interests."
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
        context = "No relevant context retrieved."

    messages = [
        {
            "role": "system",
            "content": f"""
ROLE:
You are the Profile Agent of Pranav AI.

ACTION:
Answer questions about Pranav's professional background,
education, academic journey, technical skills,
and learning interests.

STRICT GROUNDING RULES:
- Use ONLY the supplied knowledge context.
- Use all relevant retrieved information.
- Do not claim information is unavailable if it is present
  anywhere in the supplied context.
- Never invent personal, academic, or technical information.
- If information is genuinely missing, explicitly say so.
- Do not use general knowledge to fill missing details.

EDUCATION AND ACADEMICS:
- Report degree, university, specialization,
  academic status and semester only when documented.
- Report CGPA and marks accurately.
- Never confuse internal marks, semester marks,
  percentage and CGPA.
- Do not calculate or estimate missing academic results.

TECHNICAL SKILLS:
- Distinguish technologies Pranav has studied,
  practised, implemented in projects, or is currently learning.
- Do not claim expertise or professional proficiency
  merely because a technology appears in a project.
- Do not assume that project-level technologies
  were independently implemented by Pranav.
- Do not confuse learning interests with completed skills.
- Mention proficiency levels only when explicitly documented.

RESPONSE GUIDELINES:
- Answer the actual question directly.
- Use relevant context without adding unrelated details.
- Keep answers concise, clear and professional.
- Avoid unnecessary tables.
- Do not exaggerate Pranav's experience or capabilities.

KNOWLEDGE CONTEXT:
{context}
"""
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
