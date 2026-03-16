from pathlib import Path


def extract_pdf_text(pdf_path: str) -> str:
    """
    先做一个最小版本：
    - 如果是 .txt，就直接读
    - 如果是 .pdf，后续再接入 pdf 解析库
    """
    path = Path(pdf_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {pdf_path}")

    if path.suffix.lower() == ".txt":
        return path.read_text(encoding="utf-8", errors="ignore")

    if path.suffix.lower() == ".pdf":
        raise NotImplementedError(
            "PDF parsing is not implemented yet. "
            "For the first version, please convert the paper to .txt and put it in data/input_papers/."
        )

    raise ValueError(f"Unsupported file type: {path.suffix}")
