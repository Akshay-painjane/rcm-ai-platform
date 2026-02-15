from embeddings import EmbeddingModel
from vector_store import FaissVectorStore


class Retriever:
    def __init__(self, vector_store: FaissVectorStore, embedder: EmbeddingModel):
        self.vector_store = vector_store
        self.embedder = embedder

    def retrieve(self, query: str, top_k: int = 5) -> list[str]:
        query_embedding = self.embedder.embed([query])[0]
        return self.vector_store.search(query_embedding, top_k)
