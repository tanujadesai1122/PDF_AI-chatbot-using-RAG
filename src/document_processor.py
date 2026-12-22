
import fitz
from docx import Document


def extract_pdf(file_path):
    """Extract text from a PDF with page numbers."""
    results = []

    pdf = fitz.open(file_path)

    for page_number, page in enumerate(pdf, start=1):
        text = page.get_text().strip()

        if text:
            results.append({
                "text": text,
                "source": file_path,
                "page": page_number
            })

    pdf.close()
    return results


def extract_docx(file_path):
    """Extract text from a Word document."""
    doc = Document(file_path)
    text = "\n".join(
        paragraph.text for paragraph in doc.paragraphs
        if paragraph.text.strip()
    )

    return [{
        "text": text,
        "source": file_path,
        "page": None
    }] if text else []


def extract_txt(file_path):
    """Extract text from a TXT file."""
    with open(file_path, "r", encoding="utf-8", errors="ignore") as file:
        text = file.read().strip()

    return [{
        "text": text,
        "source": file_path,
        "page": None
    }] if text else []


def process_document(file_path):
    """Identify the file type and extract its text."""
    extension = file_path.lower().split(".")[-1]

    if extension == "pdf":
        return extract_pdf(file_path)
    elif extension == "docx":
        return extract_docx(file_path)
    elif extension == "txt":
        return extract_txt(file_path)
    else:
        raise ValueError("Unsupported file format. Use PDF, DOCX or TXT.")
