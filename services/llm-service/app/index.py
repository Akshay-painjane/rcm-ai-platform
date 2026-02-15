from loader import load_pdf
from chunker import chunk_text
from embeddings import EmbeddingModel
from vector_store import FaissVectorStore

PDF_PATH = r"C:\Users\painj\Downloads\3 Idiots Original Screenplay.pdf"
STORE_PATH = "faiss_store"   # base name, not extension

def main():
    text = load_pdf(PDF_PATH)
    chunks = chunk_text(text)

    embedder = EmbeddingModel()
    embeddings = embedder.embed(chunks)

    store = FaissVectorStore(embedding_dim=len(embeddings[0]))
    store.add(embeddings, chunks)
    store.save(STORE_PATH)

    print("✅ Indexing complete (run once only)")

if __name__ == "__main__":
    main()
