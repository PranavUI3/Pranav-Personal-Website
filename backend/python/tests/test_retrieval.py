from app.rag.vector_store import get_qdrant_client
from app.rag.retriever import retrieve_chunks


questions = [
    "What is TerraTrends?",
    "What technologies has Pranav used?",
    "What are Pranav's internship goals?"
]

client = get_qdrant_client()

try:
    for question in questions:
        print("\n" + "=" * 60)
        print("QUESTION:", question)

        results = retrieve_chunks(
            client=client,
            question=question,
            limit=3
        )

        for index, result in enumerate(results, start=1):
            print(f"\nResult {index}")
            print("Similarity score:", round(result["score"], 4))
            print("Page:", result["metadata"].get("page_number"))
            print("Text:", result["text"])

finally:
    client.close()