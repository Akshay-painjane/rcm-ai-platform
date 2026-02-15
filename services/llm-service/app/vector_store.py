import faiss
import numpy as np
import pickle

class FaissVectorStore:
    def __init__(self, embedding_dim):
        self.index = faiss.IndexFlatL2(embedding_dim)
        self.texts = []

    def add(self, embeddings, texts):
        # 🔴 FIX IS HERE
        embeddings = np.array(embeddings).astype("float32")

        self.index.add(embeddings)
        self.texts.extend(texts)
    
    def search(self, query_embedding, top_k=5):
        query_embedding = np.array([query_embedding]).astype("float32")

        distances, indices = self.index.search(query_embedding, top_k)

        results = []
        for idx in indices[0]:
            if idx < len(self.texts):
                results.append(self.texts[idx])

        return results

    def save(self, path):
        faiss.write_index(self.index, f"{path}.index")
        with open(f"{path}.pkl", "wb") as f:
            pickle.dump(self.texts, f)

    @classmethod
    def load(cls, path):
        index = faiss.read_index(f"{path}.index")
        with open(f"{path}.pkl", "rb") as f:
            texts = pickle.load(f)

        store = cls(index.d)
        store.index = index
        store.texts = texts
        return store
