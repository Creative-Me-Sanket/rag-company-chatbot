import chromadb
from sentence_transformers import SentenceTransformer

# -----------------------------
# Load Embedding Model
# -----------------------------

model = SentenceTransformer("all-MiniLM-L6-v2")

# -----------------------------
# Connect ChromaDB
# -----------------------------

db_client = chromadb.PersistentClient(path="./chroma_db")
collection = db_client.get_collection(name="company_policy")

# -----------------------------
# User Question
# -----------------------------

question = input(
    "Ask a question: "
)

# -----------------------------
# Embed Question
# -----------------------------

question_embedding = model.encode(
    question
).tolist()

# -----------------------------
# Similarity Search
# -----------------------------

results = collection.query(
    query_embeddings=[
        question_embedding
    ],
    n_results=3
)

# -----------------------------
# Show Results
# -----------------------------

print("\n")
print("=" * 60)
print("TOP MATCHES")
print("=" * 60)

for i, doc in enumerate(
    results["documents"][0]
):
    print(f"\nMATCH {i+1}\n")
    print(doc[:1000])