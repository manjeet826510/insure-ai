
from app.services.retrieval_service import retrieve_relevant_chunks
from app.services.llm_service import generate_answer



question = "Does the insurance policy cover fire damage?"

# Retrieve relevant document passages
retrieved_chunks = retrieve_relevant_chunks(
    question,
    top_k=5
)

# Generate an answer using retrieved passages
answer = generate_answer(
    question,
    retrieved_chunks
)

print("\nUser Question:")
print(question)

print("\nInSure AI Answer:")
print(answer)
