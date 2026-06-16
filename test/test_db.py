import chromadb

db_client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = db_client.get_collection(
    "company_policy"
)

print(
    "Total Chunks:",
    collection.count()
)