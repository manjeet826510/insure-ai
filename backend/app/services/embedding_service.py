
from google import genai
from google.genai import types

from app.core.config import GEMINI_API_KEY, EMBEDDING_MODEL


if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is missing in .env")


client = genai.Client(api_key=GEMINI_API_KEY)


def generate_embeddings(texts: list[str]) -> list[list[float]]:

    # Wrap every text as a separate Content object
    contents = [
        types.Content(
            parts=[types.Part(text=text)]
        )
        for text in texts
    ]

    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=contents,
        config={
            "output_dimensionality": 768
        }
    )

    embeddings = [
        embedding.values
        for embedding in response.embeddings
    ]

    # Prevent silent data loss
    if len(embeddings) != len(texts):
        raise ValueError(
            f"Embedding mismatch: sent {len(texts)} texts, "
            f"received {len(embeddings)} embeddings"
        )

    return embeddings
