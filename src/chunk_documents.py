from pathlib import Path

text = Path("data/company_policy.txt").read_text(encoding="utf-8")

#Remove excessive blank lines
cleaned_text = "\n".join(
    line.strip()
    for line in text.splitlines()
    if line.strip()
)

# Chunk by charater count
CHUNK_SIZE = 1000
chunks = []

for i in range(
    0,
    len(cleaned_text),
    CHUNK_SIZE
):
    chunk = cleaned_text[
        i : i + CHUNK_SIZE
    ]
    
    chunks.append(chunk)

print(f"Total Chunks: {len(chunks)}")

print("\n")

print(
    "First Chunk:\n"
)

print(chunks[0])