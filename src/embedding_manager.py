
from config import get_gemini_client, EMBEDDING_MODEL


def generate_embeddings(texts):
    """Generate embeddings for a list of text chunks."""
    if not texts:
        return []

    client = get_gemini_client()
    embeddings = []

    for text in texts:
        response = client.models.embed_content(
            model=EMBEDDING_MODEL,
            contents=text
        )

        embeddings.append(response.embeddings[0].values)

    return embeddings


def generate_query_embedding(query):
    """Generate an embedding for a user's question."""
    client = get_gemini_client()

    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=query
    )

    return response.embeddings[0].values
