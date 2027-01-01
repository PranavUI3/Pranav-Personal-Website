from app.rag.retriever import retrieve_chunks
from app.rag.vector_store import close_connection_pool

questions = [
    "What is TerraTrends and what technologies does it use?",
    "What exactly did Pranav build in Inkloom AI?",
    "What is Pranav's personal contribution to Flyvora?"
]


def main():
    try:
        for question in questions:
            print(f"\nQuestion: {question}")

            chunks = retrieve_chunks(
                question=question,
                limit=3,
            )

            for index, chunk in enumerate(chunks, start=1):
                print(f"\nChunk {index}")
                print(f"Score: {chunk['score']:.4f}")
                print(f"Text: {chunk['text']}")
                print(f"Metadata: {chunk['metadata']}")

            if not chunks:
                print("No relevant chunks found.")

    finally:
        close_connection_pool()


if __name__ == "__main__":
    main()
