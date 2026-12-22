
from src.embedding_manager import generate_embeddings
from src.vector_database import VectorDatabase
from src.rag_engine import RAGEngine

try:
    # Sample document
    documents = [
        {
            "text": "Machine Learning is a branch of Artificial Intelligence. "
                    "It allows computers to learn from data and improve "
                    "their performance without being explicitly programmed.",
            "source": "ML_notes.pdf",
            "page": 1
        },
        {
            "text": "Deep Learning uses artificial neural networks with "
                    "multiple layers to learn complex patterns.",
            "source": "DL_notes.pdf",
            "page": 2
        }
    ]

    # Generate embeddings
    texts = [doc["text"] for doc in documents]
    embeddings = generate_embeddings(texts)

    # Create vector database
    database = VectorDatabase(dimension=3072)
    database.add_documents(documents, embeddings)

    # Create RAG engine
    rag = RAGEngine(database)

    # Ask a question
    question = "What is Machine Learning?"
    result = rag.ask_question(question)

    print("\nRAG ENGINE SUCCESSFUL!")
    print("\nQUESTION:", question)
    print("\nAI ANSWER:")
    print(result["answer"])

    print("\nSOURCES:")
    for source in result["sources"]:
        print(source)

except Exception as e:
    print("RAG ENGINE TEST FAILED!")
    print(e)
