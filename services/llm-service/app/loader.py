from pypdf import PdfReader
from pathlib import Path


def load_pdf(pdf_path: str) -> str:
    """
    Loads a PDF and returns all text as a single string.
    """
    path = Path(pdf_path)
    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    reader = PdfReader(path)
    text_chunks = []

    for page_no, page in enumerate(reader.pages):
        text = page.extract_text()
        if text:
            text_chunks.append(text)
        else:
            print(f"⚠️ No text extracted from page {page_no}")

    return "\n".join(text_chunks)
