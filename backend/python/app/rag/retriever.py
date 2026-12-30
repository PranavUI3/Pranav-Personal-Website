
from qdrant_client import QdrantClient, models

from app.rag.embedding_service import generate_embeddings
from app.rag.collection_manager import COLLECTION_NAME


def detect_section(question: str) -> str | None:
    question_lower = question.lower()

    section_keywords = {
        "TerraTrends": ["terratrends", "terra trends"],
        "Inkloom AI": ["inkloom", "inkloom ai"],
        "Flyvora / Airfare Price Index": [
            "flyvora",
            "airfare price index"
        ],
        "Pranav AI — Personal Portfolio Intelligence Assistant": [
            "pranav ai",
            "portfolio chatbot",
            "portfolio assistant"
        ]
    }

    for section, keywords in section_keywords.items():
        if any(keyword in question_lower for keyword in keywords):
            return section

    return None


def retrieve_chunks(
    client: QdrantClient,
    question: str,
    limit: int = 3,
    min_score: float = 0.45
) -> list[dict]:

    if not question.strip():
        return []

    query_embedding = generate_embeddings([question])[0]

    # Detect whether the question targets a specific project
    target_section = detect_section(question)
    if target_section == "Flyvora / Airfare Price Index":
        min_score = 0.30

    query_filter = None

    if target_section:
        query_filter = models.Filter(
            must=[
                models.FieldCondition(
                    key="section",
                    match=models.MatchValue(value=target_section)
                )
            ]
        )

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_embedding,
        query_filter=query_filter,
        limit=limit,
        with_payload=True
    )

    retrieved_chunks = []

    for point in results.points:
        if point.score < min_score:
            continue

        retrieved_chunks.append({
            "text": point.payload.get("text", ""),
            "metadata": {
                key: value
                for key, value in point.payload.items()
                if key != "text"
            },
            "score": point.score
        })

    return retrieved_chunks
