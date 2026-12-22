
from src.embedding_manager import generate_query_embedding
from config import get_gemini_client, GEMINI_MODEL, TOP_K


class RAGEngine:

    def __init__(self, vector_database):
        self.vector_database = vector_database
        self.client = get_gemini_client()

    def ask_question(self, question):

        if self.vector_database.index.ntotal == 0:
            return {
                "answer": "Please upload and process a document first.",
                "sources": []
            }

        # Generate question embedding
        query_embedding = generate_query_embedding(question)

        # Retrieve relevant document chunks
        results = self.vector_database.search(
            query_embedding,
            top_k=TOP_K
        )

        if not results:
            return {
                "answer": "No relevant information found in the documents.",
                "sources": []
            }

        # Prepare context and source references
        context_parts = []
        sources = []

        for result in results:
            document = result["document"]

            context_parts.append(
                f"Source: {document['source']}\n"
                f"Page: {document['page']}\n"
                f"Content: {document['text']}"
            )

            sources.append({
                "source": document["source"],
                "page": document["page"]
            })

        context = "\n\n".join(context_parts)

        prompt = f"""
You are a helpful PDF AI assistant.

Answer the user's question using the provided document context.

Rules:
1. Give accurate and clear answers.
2. Do not invent information not present in the context.
3. If the answer is not available in the documents, say so.
4. Include source filename and page number when relevant.
5. Use headings and bullet points when useful.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

        # Generate answer using Gemini
        response = self.client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )

        return {
            "answer": response.text,
            "sources": sources
        }
