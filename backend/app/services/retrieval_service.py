from app.services.embedding_service import generate_embeddings
from app.services.vector_store import search_vectors


MIN_SIMILARITY_SCORE = 0.70


def retrieve_relevant_chunks(question: str, top_k: int = 5):

    if not question or not question.strip():
        raise ValueError("Question cannot be empty")

    query_embeddings = generate_embeddings([question])
    query_embedding = query_embeddings[0]

    results = search_vectors(
        query_embedding=query_embedding,
        top_k=top_k
    )

    relevant_results = [
        result
        for result in results
        if result["score"] >= MIN_SIMILARITY_SCORE
    ]

    return relevant_results