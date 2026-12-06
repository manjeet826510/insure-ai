from app.services.grounding_service import validate_grounding
from app.services.retrieval_service import retrieve_relevant_chunks


question = "What is the building sum insured?"

chunks = retrieve_relevant_chunks(question, top_k=5)

correct_answer = """
The building sum insured is INR 50,00,000
according to the synthetic SBI sample policy schedule,
page 1.
"""

incorrect_answer = """
The building sum insured is INR 90,00,000
according to the SBI sample policy schedule,
page 1.
"""


print("\n--- Correct Answer Test ---")

print(
    validate_grounding(
        question,
        correct_answer,
        chunks
    )
)

print("\n--- Incorrect Answer Test ---")

print(
    validate_grounding(
        question,
        incorrect_answer,
        chunks
    )
)