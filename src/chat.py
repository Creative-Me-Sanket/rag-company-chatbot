import chromadb

from ollama import chat
from sentence_transformers import SentenceTransformer

print("=" * 60)
print("STEP 1: Loading Embedding Model")
print("=" * 60)

model = SentenceTransformer("all-MiniLM-L6-v2")

print("✅ Embedding model loaded")

print("\n" + "=" * 60)
print("STEP 2: Connecting to ChromaDB")
print("=" * 60)

db_client = chromadb.PersistentClient(path="./chroma_db")
collection = db_client.get_collection(name="company_policy")

print("✅ Connected to ChromaDB")
print(f"✅ Total Chunks in DB: {collection.count()}")

print("\n" + "=" * 60)
print("COMPANY POLICY CHATBOT")
print("=" * 60)
print("Type 'exit' to quit")

while True:

    print("\n" + "-" * 60)

    question = input("You: ")

    if question.lower() == "exit":
        print("👋 Goodbye")
        break

    # =====================================================
    # STEP 3
    # =====================================================

    print("\n[STEP 3] User Question Received")
    print(question)

    # =====================================================
    # STEP 4
    # =====================================================

    print("\n[STEP 4] Converting Question To Embedding")

    question_embedding = model.encode(
        question
    ).tolist()

    print("✅ Embedding Generated")
    print(f"Embedding Dimensions: {len(question_embedding)}")

    print("\nFirst 10 Numbers:")
    print(question_embedding[:10])

    # =====================================================
    # STEP 5
    # =====================================================

    print("\n[STEP 5] Searching ChromaDB")

    results = collection.query(
        query_embeddings=[
            question_embedding
        ],
        n_results=3
    )

    print("✅ Top 3 Chunks Retrieved")

    # =====================================================
    # STEP 6
    # =====================================================

    print("\n[STEP 6] Retrieved Chunks")

    for i, chunk in enumerate(
        results["documents"][0]
    ):
        print("\n" + "=" * 60)
        print(f"CHUNK {i + 1}")
        print("=" * 60)

        print(chunk[:500])

    context = "\n\n".join(
        results["documents"][0]
    )

    # =====================================================
    # STEP 7
    # =====================================================

    print("\n[STEP 7] Building Prompt")

    prompt = f"""
You are a company policy assistant.

Answer ONLY using the provided context.

If the answer is not in the context,
say:

'I could not find that information in the company policy.'

Context:
{context}

Question:
{question}
"""

    print("✅ Prompt Built")

    print("\nPrompt Preview:")
    print("-" * 60)
    print(prompt[:1000])
    print("-" * 60)

    # =====================================================
    # STEP 8
    # =====================================================

    print("\n[STEP 8] Sending Prompt To Llama 3.2")

    response = chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("✅ Llama Response Received")

    # =====================================================
    # STEP 9
    # =====================================================

    print("\n[STEP 9] Final Answer")

    print("\nBot:")
    print(response["message"]["content"])