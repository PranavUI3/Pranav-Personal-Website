import json

from app.graph.state import AgentState
from app.llm.groq_client import generate_response


async def supervisor_node(state: AgentState) -> dict:

    system_prompt = """
ROLE:- You are the Supervisor Agent of Pranav AI.

ACTION:- Classify the visitor's question and select relevant agents.

Available agents:-
- profile_agent: Background, education, and skills.
- projects_agent: Projects, technologies, and contributions.
- learning_agent: Courses, certifications, and learning.
- career_agent: Career goals and internship interests.

Rules:-
- Select only relevant agents.
- Select multiple agents when the question needs them.
- Do not answer the question.
- Return valid JSON only.
- Do not include Markdown or explanations.

Output format:
{
    "intent": "short description",
    "selected_agents": ["profile_agent"]
}
"""

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": state["question"]}
    ]

    response = await generate_response(
        messages,
        temperature=0.1
    )

    try:
        result = json.loads(response)

        allowed_agents = {
            "profile_agent",
            "projects_agent",
            "learning_agent",
            "career_agent",
        }

        selected_agents = [
            agent
            for agent in result["selected_agents"]
            if agent in allowed_agents
        ]

        return {
            "intent": result["intent"],
            "selected_agents": selected_agents,
        }

    except (json.JSONDecodeError, KeyError, TypeError):
        return {
            "intent": "classification_failed",
            "selected_agents": [],
        }