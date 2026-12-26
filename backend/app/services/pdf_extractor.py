
import pymupdf


def extract_text_from_pdf(file_path: str) -> str:
    extracted_pages = []

    with pymupdf.open(file_path) as document:
        for page in document:
            page_text = page.get_text()
            extracted_pages.append(page_text)

    extracted_text = "\n".join(extracted_pages)

    return extracted_text.strip()