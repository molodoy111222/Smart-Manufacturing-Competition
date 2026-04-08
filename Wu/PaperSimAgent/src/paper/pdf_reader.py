from pathlib import Path

from PyPDF2 import PdfReader


def _read_txt(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def _read_pdf(path: Path) -> str:
    reader = PdfReader(str(path))
    pages = []

    for page in reader.pages:
        text = page.extract_text() or ""
        if text.strip():
            pages.append(text.strip())

    if not pages:
        raise ValueError(
            f"No readable text was extracted from PDF: {path}. "
            "The PDF may be image-based or encrypted."
        )

    return "\n\n".join(pages)


def extract_pdf_text(pdf_path: str) -> str:
    """
    Read paper content from either:
    - .txt: plain text input
    - .pdf: extract text with PyPDF2
    """
    path = Path(pdf_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {pdf_path}")

    suffix = path.suffix.lower()
    if suffix == ".txt":
        return _read_txt(path)

    if suffix == ".pdf":
        return _read_pdf(path)

    raise ValueError(f"Unsupported file type: {path.suffix}")
