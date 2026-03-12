import re


def basic_clean(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # remove excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    # common page number patterns
    text = re.sub(r"^\s*Page\s+\d+\s*(of\s+\d+)?\s*$", "", text, flags=re.IGNORECASE | re.MULTILINE)
    text = re.sub(r"^\s*\d+\s*/\s*\d+\s*$", "", text, flags=re.MULTILINE)

    # remove trailing spaces
    text = re.sub(r"[ \t]+\n", "\n", text)

    return text.strip()


def truncate_references(text: str) -> str:
    markers = ["REFERENCES", "References", "参考文献", "BIBLIOGRAPHY", "Bibliography"]
    idxs = [text.find(m) for m in markers if text.find(m) != -1]
    if not idxs:
        return text
    cut = min(idxs)
    return text[:cut].strip()