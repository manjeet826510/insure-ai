
import fitz
import re
import unicodedata
from pathlib import Path


def clean_text(text: str) -> str:
    # Normalize Unicode characters
    text = unicodedata.normalize("NFKC", text)

    # Remove unwanted control characters
    text = "".join(
        char for char in text
        if char.isprintable() or char in "\n\t"
    )

    # Remove excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Remove excessive spaces
    text = re.sub(r"[ \t]{2,}", " ", text)

    return text.strip()


def extract_pdf_text(file_path: str):
    extracted_pages = []

    with fitz.open(file_path) as pdf:
        for page_number, page in enumerate(pdf, start=1):
            raw_text = page.get_text("text")
            cleaned_text = clean_text(raw_text)

            if cleaned_text:
                extracted_pages.append({
                    "document_name": Path(file_path).name,
                    "page_number": page_number,
                    "text": cleaned_text
                })

    return extracted_pages
