import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"
VECTOR_PATH = "F:/Studiees/5th Semester/KRR/Project/step_4_rag_chatbot/embeddings/vector_store.pkl"

model = SentenceTransformer(MODEL_NAME)

def retrieve_documents(query, top_k=5):
    with open(VECTOR_PATH, "rb") as f:
        store = pickle.load(f)

    query_embedding = model.encode([query])[0]

    embeddings = store["embeddings"]
    docs = store["documents"]

    scores = np.dot(embeddings, query_embedding)
    top_indices = np.argsort(scores)[-top_k:][::-1]

    return [docs[i] for i in top_indices]
