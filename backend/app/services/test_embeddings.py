
from app.services.embedding_service import generate_embeddings

sample_texts = [
    "What does home insurance cover?",
    "Fire damage coverage under property insurance."
]

embeddings = generate_embeddings(sample_texts)

print("Input texts:", len(sample_texts))
print("Number of embeddings:", len(embeddings))
print("Embedding dimensions:", len(embeddings[0]))
print("First 5 values:", embeddings[0][:5])
