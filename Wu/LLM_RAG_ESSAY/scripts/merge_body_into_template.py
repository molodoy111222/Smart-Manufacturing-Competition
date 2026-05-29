from pathlib import Path


def _read_text(path: Path, default: str = "") -> str:
    if not path.exists():
        return default
    return path.read_text(encoding="utf-8").strip()


def _latex_escape_text(text: str) -> str:
    if not text:
        return ""
    escaped = text
    replacements = [
        ("\\", r"\textbackslash{}"),
        ("&", r"\&"),
        ("%", r"\%"),
        ("$", r"\$"),
        ("#", r"\#"),
        ("_", r"\_"),
        ("{", r"\{"),
        ("}", r"\}"),
        ("~", r"\textasciitilde{}"),
        ("^", r"\textasciicircum{}"),
    ]
    for a, b in replacements:
        escaped = escaped.replace(a, b)
    return escaped


project_root = Path(__file__).resolve().parents[1]
template_path = project_root / "templates" / "report_template.tex"
body_path = project_root / "outputs" / "latex_sections" / "body.tex"
title_path = project_root / "outputs" / "report_title.txt"
abstract_path = project_root / "outputs" / "abstract.txt"
keywords_path = project_root / "outputs" / "keywords.txt"
output_path = project_root / "outputs" / "latex" / "final_essay_full.tex"

template_text = template_path.read_text(encoding="utf-8")
body_text = body_path.read_text(encoding="utf-8")
title_text = _latex_escape_text(_read_text(title_path, "未命名论文"))
abstract_text = _latex_escape_text(_read_text(abstract_path, ""))
keywords_text = _latex_escape_text(_read_text(keywords_path, ""))

required_placeholders = ["$body$", "$report_title$", "$abstract$", "$keywords$"]
for placeholder in required_placeholders:
    if placeholder not in template_text:
        raise ValueError(f"Template missing {placeholder} placeholder: {template_path}")

full_tex = (
    template_text
    .replace("$report_title$", title_text)
    .replace("$abstract$", abstract_text)
    .replace("$keywords$", keywords_text)
    .replace("$body$", body_text)
)

output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(full_tex, encoding="utf-8")

print(f"Generated merged TeX file: {output_path}")
