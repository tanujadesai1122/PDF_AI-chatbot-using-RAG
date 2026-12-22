
import faiss
import numpy as np
import pickle
import os


class VectorDatabase:

    def __init__(self, dimension=3072):
        self.dimension = dimension
        self.index = faiss.IndexFlatL2(dimension)
        self.documents = []

    def add_documents(self, chunks, embeddings):
        if not chunks or not embeddings:
            return

        vectors = np.array(embeddings, dtype="float32")

        if vectors.ndim != 2 or vectors.shape[1] != self.dimension:
            raise ValueError("Embedding dimensions do not match.")

        if len(chunks) != len(vectors):
            raise ValueError("Number of chunks and embeddings must match.")

        self.index.add(vectors)
        self.documents.extend(chunks)

    def search(self, query_embedding, top_k=5):
        if self.index.ntotal == 0:
            return []

        query_vector = np.array(
            [query_embedding], dtype="float32"
        )

        distances, indices = self.index.search(
            query_vector,
            min(top_k, self.index.ntotal)
        )

        results = []

        for distance, index in zip(distances[0], indices[0]):
            if index != -1:
                results.append({
                    "document": self.documents[index],
                    "distance": float(distance)
                })

        return results

    def save(self, folder="vector_store"):
        os.makedirs(folder, exist_ok=True)

        faiss.write_index(
            self.index,
            os.path.join(folder, "faiss.index")
        )

        with open(
            os.path.join(folder, "documents.pkl"), "wb"
        ) as file:
            pickle.dump(self.documents, file)

    def load(self, folder="vector_store"):
        index_path = os.path.join(folder, "faiss.index")
        documents_path = os.path.join(folder, "documents.pkl")

        self.index = faiss.read_index(index_path)

        with open(documents_path, "rb") as file:
            self.documents = pickle.load(file)
