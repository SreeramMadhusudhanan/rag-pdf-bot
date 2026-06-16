import faiss
import os
from sentence_transformers import SentenceTransformer

# Load embedding model once
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# Globals (beginner friendly)
faiss_index = None
documents = []


def split_text(text, chunk_size=500, overlap=50):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap

    return chunks


def create_vector_store(text):
    global faiss_index, documents

    documents = split_text(text)

    embeddings = embedding_model.encode(documents)

    dimension = embeddings.shape[1]
    faiss_index = faiss.IndexFlatL2(dimension)
    faiss_index.add(embeddings)


def retrieve_chunks(question, top_k=3):
    if faiss_index is None:
        return []

    question_embedding = embedding_model.encode([question])
    distances, indices = faiss_index.search(question_embedding, top_k)

    results = []
    for idx in indices[0]:
        if idx < len(documents):
            results.append(documents[idx])

    return results
