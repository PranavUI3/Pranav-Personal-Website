from app.rag.retriever import retrieve_chunks
from app.rag.vector_store import close_connection_pool

questions = [
    "What is TerraTrends and what technologies does it use?",
    "What exactly did Pranav build in Inkloom AI?",
    "What is Pranav's personal contribution to Flyvora?",
    "What is the difference between the two Flyvora implementations?",
    "Which backend technologies are used in both Flyvora versions?",
    "Did Pranav independently build the Python backend of Flyvora?",
]


def main():
    try:
        for question in questions:
            print(f"\n{'=' * 72}")
            print(f"Question: {question}")

            chunks = retrieve_chunks(
                question=question,
                limit=3,
            )

            print(f"Retrieved count: {len(chunks)}")

            for index, chunk in enumerate(chunks, start=1):
                meta = chunk["metadata"]
                print(f"\nChunk {index}")
                print(f"Section: {meta.get('section', 'Unknown')}")
                print(f"Parent Section: {meta.get('parent_section', 'Unknown')}")
                print(f"Page(s): {meta.get('page_numbers', meta.get('page_number'))}")
                print(f"Score: {chunk['score']:.4f}")
                print(f"Preview: {chunk['text'][:240].replace(chr(10), ' | ')}")

            if not chunks:
                print("No relevant chunks found.")

    finally:
        close_connection_pool()


if __name__ == "__main__":
    main()
