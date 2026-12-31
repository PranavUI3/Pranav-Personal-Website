from qdrant_client import QdrantClient, models

from app.rag.embedding_service import generate_embeddings
from app.rag.collection_manager import COLLECTION_NAME


def detect_sections(question: str) -> list[str]:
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

    matched_sections = []

    for section, keywords in section_keywords.items():
        if any(keyword in question_lower for keyword in keywords):
            matched_sections.append(section)

    return matched_sections


def retrieve_chunks(
    client: QdrantClient,
    question: str,
    limit: int = 3,
    min_score: float = 0.45
) -> list[dict]:

    if not question.strip():
        return []

    query_embedding = generate_embeddings([question])[0]

    target_sections = detect_sections(question)

    retrieved_chunks = []
    seen_ids = set()

    # Retrieve separately from every matching section
    if target_sections:

        for section in target_sections:

            section_min_score = min_score

            if section == "Flyvora / Airfare Price Index":
                section_min_score = 0.30

            results = client.query_points(
                collection_name=COLLECTION_NAME,
                query=query_embedding,
                query_filter=models.Filter(
                    must=[
                        models.FieldCondition(
                            key="section",
                            match=models.MatchValue(value=section)
                        )
                    ]
                ),
                limit=limit,
                with_payload=True
            )

            for point in results.points:

                if point.score < section_min_score:
                    continue

                if point.id in seen_ids:
                    continue

                seen_ids.add(point.id)

                retrieved_chunks.append({
                    "text": point.payload.get("text", ""),
                    "metadata": {
                        key: value
                        for key, value in point.payload.items()
                        if key != "text"
                    },
                    "score": point.score
                })

    # General questions: retrieve without section filtering
    else:

        results = client.query_points(
            collection_name=COLLECTION_NAME,
            query=query_embedding,
            limit=limit,
            with_payload=True
        )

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