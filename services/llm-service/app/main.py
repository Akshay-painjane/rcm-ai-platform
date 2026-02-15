from loader import load_pdf
from chunker import chunk_text
from embeddings import EmbeddingModel
from vector_store import FaissVectorStore
from retriever import Retriever
from llm import GroqLLM
if __name__ == "__main__":
    pdf_path = "C:\\Users\\painj\\Downloads\\3 Idiots Original Screenplay.pdf"  # change if needed
    text = load_pdf(pdf_path)
    chunks = chunk_text(text)
    text = load_pdf(pdf_path)
    chunks = chunk_text(text)
    embedder = EmbeddingModel()
    embeddings = embedder.embed(chunks)

    # Store
    vector_store = FaissVectorStore(embedding_dim=len(embeddings[0]))
    vector_store.add(embeddings, chunks)

    # Query
    retriever = Retriever(vector_store, embedder)
    query = "what happened to film lajjo"
    results = retriever.retrieve(query)

    print("\n--- RETRIEVED CHUNKS ---\n")
    for i, chunk in enumerate(results, 1):
        print(f"[{i}] {chunk}\n")
        context = "\n\n".join(results)

prompt = f"""
You are a domain expert assistant.

Answer the question using ONLY the information from the provided context.
You are allowed to summarize, rephrase, and combine information across multiple context chunks.
Do NOT use external knowledge.

If the context partially answers the question, provide the best possible answer based on the available information.
Only say "I don't know" if the context is completely irrelevant.

Context:
{context}

Question:
{query}
"""

llm = GroqLLM()
answer = llm.generate(prompt)

print("\n--- FINAL ANSWER ---\n")
print(answer)

    # print("Number of chunks embedded:", len(embeddings))
    # print("Embedding vector length:", len(embeddings[0]))
    # print("TOTAL CHUNKS:", len(chunks))
    # print("\n--- SAMPLE CHUNK ---\n")
    # print(chunks[0])
    # print(chunks[1])
    # print(chunks[2])
    # print("PDF LOADED SUCCESSFULLY")
    # print("Total characters:", len(text))
    # print("\n--- SAMPLE TEXT ---\n")
    # print(text[:1000])
