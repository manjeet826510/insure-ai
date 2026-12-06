
import faiss
import numpy as np
import json
from pathlib import Path
import os


DATA_DIR = Path(os.getenv("DATA_DIR", "data"))
VECTOR_DIR = DATA_DIR / "vector_store"
VECTOR_DIR.mkdir(parents=True, exist_ok=True)

INDEX_PATH = VECTOR_DIR / "faiss.index"
METADATA_PATH = VECTOR_DIR / "metadata.json"


def save_vectors(embeddings: list[list[float]], chunks: list[dict]):

    if len(embeddings) != len(chunks):
        raise ValueError(
            f"Mismatch: {len(embeddings)} embeddings "
            f"for {len(chunks)} chunks"
        )

    vectors = np.array(embeddings, dtype="float32")

    # Normalize vectors for cosine similarity
    faiss.normalize_L2(vectors)

    dimension = vectors.shape[1]

    # Create FAISS index using inner product
    index = faiss.IndexFlatIP(dimension)
    index.add(vectors)

    # Save index
    faiss.write_index(index, str(INDEX_PATH))

    # Save corresponding chunk metadata
    with open(METADATA_PATH, "w", encoding="utf-8") as file:
        json.dump(chunks, file, ensure_ascii=False, indent=2)

    return {
        "total_vectors": index.ntotal,
        "dimension": dimension
    }


def search_vectors(query_embedding: list[float], top_k: int = 5):

    if not INDEX_PATH.exists() or not METADATA_PATH.exists():
        raise FileNotFoundError(
            "FAISS index not found. Index your documents first."
        )

    index = faiss.read_index(str(INDEX_PATH))

    with open(METADATA_PATH, "r", encoding="utf-8") as file:
        metadata = json.load(file)

    if index.ntotal != len(metadata):
        raise ValueError(
            "FAISS index and metadata count do not match"
        )

    if index.ntotal == 0:
        return []

    if len(query_embedding) != index.d:
        raise ValueError(
            f"Query dimension {len(query_embedding)} "
            f"does not match index dimension {index.d}"
        )

    query_vector = np.array(
        [query_embedding],
        dtype="float32"
    )

    faiss.normalize_L2(query_vector)

    top_k = min(top_k, index.ntotal)

    scores, indices = index.search(query_vector, top_k)

    results = []

    for score, idx in zip(scores[0], indices[0]):

        if idx == -1:
            continue

        chunk = metadata[idx]

        results.append({
            "score": float(score),
            "document_name": chunk["document_name"],
            "page_number": chunk["page_number"],
            "chunk_index": chunk["chunk_index"],
            "text": chunk["text"]
        })

    return results
