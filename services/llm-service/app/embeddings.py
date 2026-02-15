from sentence_transformers import SentenceTransformer
from typing import List


class EmbeddingModel:
    def __init__(self, model_name: str = "all-mpnet-base-v2"):
        self.model = SentenceTransformer(model_name)

    def embed(self, texts: List[str]) -> list[list[float]]:
        """
        Converts list of text chunks into embeddings.
        """
        return self.model.encode(texts, show_progress_bar=True).tolist()
