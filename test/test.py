import fitz

doc = fitz.open("data/company_policy.pdf")

print("Pages:", len(doc))

for i, page in enumerate(doc):
    text = page.get_text()

    print(f"\n--- PAGE {i+1} ---")
    print(text[:500])