from src.embedding_manager import (
    generate_embeddings,
    generate_query_embedding
)

# Test document embedding
texts = [
    "Artificial Intelligence helps computers learn from data.",
    "Machine Learning is a branch of Artificial Intelligence."
]

try:
    embeddings = generate_embeddings(texts)

    print("DOCUMENT EMBEDDING SUCCESSFUL!")
    print("Number of embeddings:", len(embeddings))
    print("Vector dimensions:", len(embeddings[0]))

    # Test question embedding
    query_vector = generate_query_embedding(
        "What is Artificial Intelligence?"
    )

    print("\nQUERY EMBEDDING SUCCESSFUL!")
    print("Query vector dimensions:", len(query_vector))

except Exception as e:
    print("EMBEDDING TEST FAILED!")
    print(e)