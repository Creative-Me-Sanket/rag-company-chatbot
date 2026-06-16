import chromadb
from datetime import datetime
from sentence_transformers import (SentenceTransformer)

# ----------------------------
# Load Embedding Model
# ----------------------------

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# ----------------------------
# Connecting Chroma Db
# ----------------------------

db_client = chromadb.PersistentClient(path="./chroma_db")
collection = db_client.get_collection(name="company_policy")

# ----------------------------
# Tool 1
# Search Policy
# ----------------------------

def search_policy(question):
    question_embedding = model.encode(
        question
    ).tolist()

    results = collection.query(
        query_embeddings=[
            question_embedding
        ],
        n_results=3
    )

    return "\n\n".join(
        results["documents"][0]
    )

# ----------------------------
# Tool 2
# Calculator
# ----------------------------

def calculator(expression):
    try:
        return str(
            eval(expression)
        )
    except Exception:
        return "Calculation Failed"

# ----------------------------
# Tool 3
# Current Time
# ----------------------------

def current_time():
    return str(
        datetime.now()
    )