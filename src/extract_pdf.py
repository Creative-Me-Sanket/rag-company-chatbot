from pathlib import Path
import fitz

pdf_path = Path("data/company_policy.pdf")

doc = fitz.open(pdf_path)

all_text = []

for page in doc:
    all_text.append(page.get_text())

document_text = "\n".join(all_text)

Path("data/company_policy.txt").write_text(
    document_text,
    encoding="utf-8"
)

print("Text extracted successfully")