
from app.services.retrieval_service import retrieve_relevant_chunks

question = "Does the insurance policy cover fire damage?"

results = retrieve_relevant_chunks(question, top_k=5)

print("\nQuestion:", question)
print("\nRetrieved Results:")

for i, result in enumerate(results, start=1):
    print(f"\n--- Result {i} ---")
    print("Score:", result["score"])
    print("Document:", result["document_name"])
    print("Page:", result["page_number"])
    print("Text:", result["text"][:500])
