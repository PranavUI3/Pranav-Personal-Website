from app.rag.embedding_service import generate_embeddings

texts = [
    "Pranav is a web developer and AI engineering enthusiast.",
    "TerraTrends analyzes climate and environmental data."
]

embeddings = generate_embeddings(texts)

print("Number of embeddings:", len(embeddings))
print("Embedding dimensions:", len(embeddings[0]))
print("First embedding sample:", embeddings[0][:5])