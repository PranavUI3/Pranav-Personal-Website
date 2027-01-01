
import json
import re

from app.graph.state import AgentState
from app.llm.groq_client import generate_response


ALLOWED_AGENTS = {
    "profile_agent",
    "projects_agent",
    "learning_agent",
    "career_agent",
}

CODE_FENCE_PATTERN = re.compile(
    r"^\s*```(?:json)?\s*\r?\n?(.*?)\r?\n?```\s*$",
    re.DOTALL | re.IGNORECASE,
)


def _strip_code_fences(text: str) -> str:
    """
    Strip optional Markdown code fences wrapping a JSON response.
    """
    stripped = text.strip()
    match = CODE_FENCE_PATTERN.match(stripped)
    if match:
        return match.group(1).strip()
    return stripped


async def supervisor_node(state: AgentState) -> dict:

    system_prompt = """
ROLE:
You are the Supervisor Agent of Pranav AI.

ACTION:
Classify the visitor's question and select the relevant agents.

AVAILABLE AGENTS:

1. profile_agent:
   - Personal background
   - Education and university
   - Academic status and performance
   - Technical skills and technologies

2. projects_agent:
   - Project descriptions
   - Project technologies and architecture
   - Personal contributions
   - Team contributions
   - Project implementation details

3. learning_agent:
   - AI Engineering learning journey
   - Studied concepts and practical learning
   - Courses and certifications
   - Learning progress and interests

4. career_agent:
   - Career direction and goals
   - Internship interests and experience
   - Professional development
   - Career preparation

ROUTING RULES:

- Select only agents relevant to the question.
- Select multiple agents when the question involves
  multiple areas.
- For questions about personal project contributions,
  select projects_agent.
- For questions connecting projects with career goals,
  select projects_agent and career_agent.
- For questions about education and career direction,
  select profile_agent and career_agent.
- For questions about learning a technology and using it
  in a project, select learning_agent and projects_agent.
- For broad questions about Pranav's overall profile,
  select all relevant agents.
- Do not answer the visitor's question yourself.
- Do not invent information or classify based on assumptions.

OUTPUT REQUIREMENTS:

Return valid JSON only.
Do not include Markdown, code fences, or explanations.

Output format:
{
    "intent": "short description",
    "selected_agents": ["profile_agent"]
}
"""

    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": state["question"]
        }
    ]

    response = await generate_response(
        messages,
        temperature=0.1
    )

    try:
        cleaned_response = _strip_code_fences(response)
        result = json.loads(cleaned_response)

        if not isinstance(result, dict):
            raise ValueError("Supervisor response must be a JSON object.")

        intent = result.get("intent", "general_question")
        selected_agents = result.get("selected_agents", [])

        if not isinstance(intent, str):
            intent = "general_question"

        if not isinstance(selected_agents, list):
            selected_agents = []

        # Keep only valid and unique agent names.
        selected_agents = list(dict.fromkeys(
            agent
            for agent in selected_agents
            if isinstance(agent, str) and agent in ALLOWED_AGENTS
        ))

        # Avoid sending an empty selection downstream.
        if not selected_agents:
            selected_agents = list(ALLOWED_AGENTS)
            intent = "fallback_all_agents"

        return {
            "intent": intent,
            "selected_agents": selected_agents,
        }

    except (json.JSONDecodeError, KeyError, TypeError, ValueError):
        return {
            "intent": "classification_failed",
            "selected_agents": list(ALLOWED_AGENTS),
        }
