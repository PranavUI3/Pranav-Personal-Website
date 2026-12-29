import json

from app.graph.state import AgentState
from app.llm.groq_client import generate_response


async def supervisor_node(state: AgentState) -> dict:

    system_prompt = """
    You are the Supervisor Agent of Pranav AI,
    a professional portfolio assistant.

    Your responsibility is to classify the visitor's question
    and select the appropriate specialized agents.

    Available agents:

    1. profile_agent:
       Personal background, education, and skills.

    2. projects_agent:
       Projects, architecture, technologies, and contributions.

    3. learning_agent:
       Courses, certifications, and learning journey.

    4. career_agent:
       Career goals, internship interests, and professional direction.

    Rules:
    - Select only relevant agents.
    - You may select multiple agents when necessary.
    - Do not answer the visitor's question.
    - Return valid JSON only.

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