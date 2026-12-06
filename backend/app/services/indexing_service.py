
import time
from pathlib import Path
import os


from app.services.pdf_service import extract_pdf_text
from app.services.chunking_service import create_chunks
from app.services.embedding_service import generate_embeddings
from app.services.vector_store import save_vectors
from google.genai import errors


DATA_DIR = Path(os.getenv("DATA_DIR", "data"))
UPLOAD_DIR = DATA_DIR / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

BATCH_SIZE = 10
DELAY_BETWEEN_BATCHES = 15


def index_documents():
    all_chunks = []

    # 1. Extract text from every uploaded PDF
    for pdf_file in UPLOAD_DIR.glob("*.pdf"):
        print(f"Extracting: {pdf_file.name}")

        pages = extract_pdf_text(str(pdf_file))
        chunks = create_chunks(pages)

        all_chunks.extend(chunks)

    if not all_chunks:
        return {"message": "No document content found"}

    print(f"Total chunks to embed: {len(all_chunks)}")

    # 2. Generate embeddings in controlled batches
    all_embeddings = []

    total_batches = (
        len(all_chunks) + BATCH_SIZE - 1
    ) // BATCH_SIZE

    for start in range(0, len(all_chunks), BATCH_SIZE):
        batch = all_chunks[start:start + BATCH_SIZE]

        batch_number = (start // BATCH_SIZE) + 1

        print(
            f"Processing batch {batch_number}/{total_batches} "
            f"({len(batch)} chunks)"
        )

        texts = [chunk["text"] for chunk in batch]

        max_retries = 3

        for attempt in range(max_retries + 1):
            try:
                embeddings = generate_embeddings(texts)
                break

            except errors.APIError as e:
                if e.code != 429 or attempt == max_retries:
                    raise

                wait_time = 45
                print(
                    f"Gemini rate limit reached. "
                    f"Retrying in {wait_time} seconds..."
                )
                time.sleep(wait_time)

        all_embeddings.extend(embeddings)

        print(
            f"Completed batch {batch_number}/{total_batches}"
        )

        # Pause between batches to control token throughput
        if batch_number < total_batches:
            time.sleep(DELAY_BETWEEN_BATCHES)

    # 3. Store vectors and metadata in FAISS
    result = save_vectors(all_embeddings, all_chunks)

    return {
        "message": "Documents indexed successfully",
        "total_chunks": len(all_chunks),
        "total_embeddings": len(all_embeddings),
        "vector_dimension": result["dimension"],
        "faiss_vectors": result["total_vectors"]
    }



if __name__ == "__main__":
    result = index_documents()
    print(result)