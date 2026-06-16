from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

# ----------------------------------
# Load Embedding Model
# ----------------------------------

print('Loading embedding model')

model = SentenceTransformer("all-MiniLM-L6-v2")

# ----------------------------------
# Load Extracted Text
# ----------------------------------

text = Path(
    "data/company_policy.txt"
).read_text(encoding="utf-8")

# ----------------------------------
# Paragraph Chunking
# ----------------------------------

paragraphs = [
    p.strip()
    for p in text.split("\n\n")
    if p.strip()
]

print(f"found {len(paragraphs)} paragraphs")

# ----------------------------------
# ChromaDB
# ----------------------------------

db_client = chromadb.PersistentClient(path="./chroma_db")
collection = db_client.get_or_create_collection(name="company_policy")

# ----------------------------------
# Store Chunks
# ----------------------------------

for index, paragraph in enumerate(
    paragraphs
):
    embedding = model.encode(
        paragraph
    ).tolist()

    collection.add(
        ids=[f"chunks_{index}"],
        documents=[paragraph],
        embeddings=[embedding]
    )

print(
    f"Stored {len(paragraphs)} chunks"
)