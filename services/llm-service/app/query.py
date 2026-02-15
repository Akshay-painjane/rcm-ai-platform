from embeddings import EmbeddingModel
from vector_store import FaissVectorStore
from retriever import Retriever
from llm import GroqLLM

STORE_PATH = "faiss_store"

def main():
    embedder = EmbeddingModel()
    store = FaissVectorStore.load(STORE_PATH)

    retriever = Retriever(store, embedder)
    llm = GroqLLM()

    while True:
        query = input("\nAsk a question (or 'exit'): ")
        if query.lower() == "exit":
            break

        docs = retriever.retrieve(query)
        print(docs)
        answer = llm.generate(query, docs)
        print("\nANSWER:\n", answer)

if __name__ == "__main__":
    main()
