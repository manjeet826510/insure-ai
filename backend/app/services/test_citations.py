
from app.services.retrieval_service import retrieve_relevant_chunks
from app.services.grounding_service import validate_citations


question = "Does my policy cover fire damage?"

retrieved_chunks = retrieve_relevant_chunks(
    question=question,
    top_k=5
)

# Test 1: Correct citation
correct_answer = """
Fire damage is covered.
(Source: 7e9160c21e7b4202abcb668d2595baf1.pdf, Page 18)
"""

# Test 2: Incorrect page
incorrect_answer = """
Fire damage is covered.
(Source: 7e9160c21e7b4202abcb668d2595baf1.pdf, Page 99)
"""

# Test 3: Incorrect document
wrong_document_answer = """
Fire damage is covered.
(Source: fake_policy.pdf, Page 18)
"""


print("\n--- Correct Citation Test ---")
print(validate_citations(correct_answer, retrieved_chunks))

print("\n--- Incorrect Page Test ---")
print(validate_citations(incorrect_answer, retrieved_chunks))

print("\n--- Incorrect Document Test ---")
print(validate_citations(wrong_document_answer, retrieved_chunks))
