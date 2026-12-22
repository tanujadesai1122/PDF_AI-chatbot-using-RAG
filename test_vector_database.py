
from src.embedding_manager import generate_embeddings, generate_query_embedding
from src.vector_database import VectorDatabase

try:
    documents = [
        {
            "text": "Artificial Intelligence enables machines to perform intelligent tasks.",
            "source": "AI_notes.pdf",
            "page": 1
        },
        {
            "text": "Machine Learning allows computers to learn from data.",
            "source": "ML_notes.pdf",
            "page": 2
        },
        {
            "text": "Deep Learning uses neural networks with multiple layers.",
            "source": "DL_notes.pdf",
            "page": 3
        }
    ]

    texts = [doc["text"] for doc in documents]

    embeddings = generate_embeddings(texts)

    database = VectorDatabase(dimension=3072)
    database.add_documents(documents, embeddings)

    print("DOCUMENTS ADDED:", database.index.ntotal)

    query = "What is Machine Learning?"
    query_embedding = generate_query_embedding(query)

    results = database.search(query_embedding, top_k=2)

    print("\nVECTOR SEARCH SUCCESSFUL!")

    for result in results:
        print("\nSource:", result["document"]["source"])
        print("Page:", result["document"]["page"])
        print("Text:", result["document"]["text"])
        print("Distance:", result["distance"])

    database.save()

    print("\nVECTOR DATABASE SAVED SUCCESSFULLY!")

except Exception as e:
    print("VECTOR DATABASE TEST FAILED!")
    print(e)
