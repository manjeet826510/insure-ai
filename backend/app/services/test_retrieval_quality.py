from app.services.retrieval_service import retrieve_relevant_chunks


test_questions = [
    "Does the insurance policy cover fire damage?",
    "What are the exclusions for water damage?",
    "What is the maximum sum insured?",
    "Does the policy cover earthquake damage?",
    "What is the building sum insured?",
    "What is the contents sum insured?"
]


for question in test_questions:

    print("\n" + "=" * 80)
    print(f"QUESTION: {question}")
    print("=" * 80)

    results = retrieve_relevant_chunks(
        question=question,
        top_k=5
    )

    for rank, result in enumerate(results, start=1):

        print(f"\nResult #{rank}")
        print(f"Similarity Score : {result['score']:.4f}")
        print(f"Document         : {result['document_name']}")
        print(f"Page             : {result['page_number']}")
        print(f"Chunk            : {result['chunk_index']}")
        print(f"Text             : {result['text'][:500]}")