from src.text_splitter import split_text

documents = [
    {
        "text": "Artificial Intelligence helps computers learn from data. " * 50,
        "source": "sample.pdf",
        "page": 1
    }
]

chunks = split_text(documents)

print("TEXT SPLITTING SUCCESSFUL!")
print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {i}:")
    print("Source:", chunk["source"])
    print("Page:", chunk["page"])
    print("Text:", chunk["text"][:100])