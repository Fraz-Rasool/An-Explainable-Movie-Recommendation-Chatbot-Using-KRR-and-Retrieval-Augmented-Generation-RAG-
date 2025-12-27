import json
import pickle
from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"
OUTPUT_PATH = "F:/Studiees/5th Semester/KRR/Project/step_4_rag_chatbot/embeddings/vector_store.pkl"

def build_embeddings():
    with open("F:/Studiees/5th Semester/KRR/Project/structured_data/rag_documents.json", "r", encoding="utf-8") as f:
        docs = json.load(f)

    texts = [doc["content"] for doc in docs]

    model = SentenceTransformer(MODEL_NAME)
    embeddings = model.encode(texts, show_progress_bar=True)

    vector_store = {
        "embeddings": embeddings,
        "documents": docs
    }

    with open(OUTPUT_PATH, "wb") as f:
        pickle.dump(vector_store, f)

    print("✅ Embeddings built successfully")

if __name__ == "__main__":
    build_embeddings()
