
from config import CHUNK_SIZE, CHUNK_OVERLAP


def split_text(documents):
    """
    Split extracted document text into smaller chunks.
    Preserve source filename and page number.
    """
    chunks = []

    for document in documents:
        text = document["text"]
        start = 0

        while start < len(text):
            end = start + CHUNK_SIZE
            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "text": chunk_text,
                    "source": document["source"],
                    "page": document["page"]
                })

            start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks
