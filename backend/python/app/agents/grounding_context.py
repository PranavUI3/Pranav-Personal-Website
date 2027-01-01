"""
Authoritative runtime facts and grounding guardrails shared across Pranav AI agents
and the aggregator. These rules override stale architecture or status wording that
may still appear in older PDF knowledge-base revisions (e.g. v1.4).
"""

from app.rag.collection_manager import FULL_TABLE_NAME, VECTOR_SIZE
from app.rag.embedding_service import MODEL_NAME

EMBEDDING_MODEL_NAME = MODEL_NAME
EMBEDDING_DIMENSION = VECTOR_SIZE

PRANAV_AI_INTEGRATION_STATUS = (
    "The Next.js → Express → FastAPI integration, including LangGraph-based "
    "streaming, is implemented in the codebase. Local API tests have passed. "
    "Full browser-level end-to-end verification and final polish are still pending."
)

AUTHORITATIVE_ARCHITECTURE_NOTES = f"""
CURRENT PRANAV AI ARCHITECTURE (overrides older PDF mentions):
- Frontend: Next.js, React, TypeScript, and Tailwind CSS.
- Backend API: Node.js, Express, and TypeScript.
- AI service: Python and FastAPI.
- Relational database & ORM: PostgreSQL 18 with Prisma (public schema for Conversation and Message).
- Vector database: PostgreSQL 18 with pgvector extension ({FULL_TABLE_NAME} in the rag schema).
- LLM provider & model: Groq API using openai/gpt-oss-120b.
- Embedding model: FastEmbed ({EMBEDDING_MODEL_NAME}, {EMBEDDING_DIMENSION}-dimensional, L2-normalized).
- Agent orchestration: LangGraph with supervisor routing, parallel specialist dispatch, and aggregation.
- Historical technologies (do NOT describe as current): MySQL and Qdrant were used ONLY in an earlier implementation. Neither is in use today — relational data (conversations and messages) is stored in PostgreSQL 18 via Prisma (NOT MySQL), and vector data is stored in PostgreSQL 18 via pgvector (NOT Qdrant).
- Do not call this setup "production-grade" or claim full production verification.
- Integration status: {PRANAV_AI_INTEGRATION_STATUS}
""".strip()

EXPERIENCE_AND_SKILL_BOUNDARIES = """
EXPERIENCE AND SKILL BOUNDARIES:
- Pranav has NOT completed or held any formal internship or employment position.
- Distinguish clearly between career goals, internship interests, current learning, personal projects, collaborative team projects, and formal employment.
- Distinguish clearly between technologies that Pranav has studied, practised, implemented in projects, or is currently learning.
- Never present listed, studied, or practised technologies as professional or production hands-on expertise unless explicitly documented.
- If the knowledge base does not specify a technology's exact proficiency tier or learning status, state that transparently instead of guessing.
""".strip()

FLYVORA_GUARDRAILS = """
FLYVORA GUARDRAILS:
- Always keep the two separate implementations distinct and never mix their backend stacks:
  1. Personal Node.js implementation (https://github.com/PranavUI3/Flyvora): HTML/CSS/JavaScript frontend, Node.js/Express REST API backend, uses static/demo data.
  2. Collaborative Python implementation (https://github.com/vanshmodanwal01/Flyvora): Python/Django backend with team-developed Data Science-related functionality; Pranav designed and coded the frontend with help from friends and contributed to the team project.
- Include both repository links when explaining or comparing Flyvora.
- Do not attribute the entire Python/Django backend or Data Science modules to Pranav.
- Never claim live airfare ingestion, a live airfare API, or real-time flight prices for either implementation.
""".strip()
