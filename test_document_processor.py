from src.document_processor import process_document

# Create a sample text file
with open("sample.txt", "w", encoding="utf-8") as file:
    file.write("This is a test document for the PDF AI Chatbot.")

# Process the document
result = process_document("sample.txt")

print("DOCUMENT PROCESSING SUCCESSFUL!")
print("Extracted content:")
print(result)