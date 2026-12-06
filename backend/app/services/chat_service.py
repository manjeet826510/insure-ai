
from app.services.guardrails import validate_input
from app.services.retrieval_service import retrieve_relevant_chunks
from app.services.llm_service import generate_answer
from app.services.grounding_service import (
    validate_grounding,
    validate_citations
)



def ask_question(question: str) -> dict:

    # 1. Validate user input
    validation = validate_input(question)

    if not validation["valid"]:
        return {
            "success": False,
            "message": validation["reason"],
            "answer": None,
            "sources": []
        }

    # 2. Retrieve relevant document chunks
    retrieved_chunks = retrieve_relevant_chunks(
        question=question,
        top_k=5
    )

    # 3. Generate answer
    answer = generate_answer(
        question=question,
        retrieved_chunks=retrieved_chunks
    )

    # 4. LLM-as-a-Judge grounding validation
    try:
        grounding_result = validate_grounding(
            question=question,
            answer=answer,
            retrieved_chunks=retrieved_chunks
        )

    except Exception as e:
        print(f"Grounding validation failed: {e}")

        return {
            "success": False,
            "message": "Answer verification is temporarily unavailable.",
            "answer": None,
            "sources": []
        }

    # 5. Reject unsupported answers
    if not grounding_result["grounded"]:
        return {
            "success": False,
            "message": "The generated answer could not be verified against the uploaded documents.",
            "answer": None,
            "grounding": grounding_result,
            "sources": []
        }

    # 6. Deterministic citation validation
    print("\nGenerated Answer Before Citation Validation:")
    print(answer)

    citation_result = validate_citations(
        answer=answer,
        retrieved_chunks=retrieved_chunks
    )


    # 7. Reject invalid citations
    if not citation_result["valid"]:
        print("\nCitation Validation Failed:")
        print(citation_result)

        print("\nAvailable Retrieved Sources:")
        for chunk in retrieved_chunks:
            print(
                chunk["document_name"],
                "Page:",
                chunk["page_number"]
            )

        return {
            "success": False,
            "message": "The generated answer contains invalid document citations.",
            "answer": None,
            "grounding": grounding_result,
            "citation_validation": citation_result,
            "sources": []
        }

    # 8. Return verified answer
    return {
        "success": True,
        "message": "Answer generated and all validations passed.",
        "answer": answer,
        "grounding": grounding_result,
        "citation_validation": citation_result,
        "sources": [
            {
                "document_name": chunk["document_name"],
                "page_number": chunk["page_number"],
                "score": chunk["score"]
            }
            for chunk in retrieved_chunks
        ]
    }
