from pathlib import Path


project_root = Path(__file__).resolve().parents[1]
template_path = project_root / "templates" / "report_template.tex"
body_path = project_root / "outputs" / "latex_sections" / "body.tex"
output_path = project_root / "outputs" / "latex" / "final_essay_full.tex"

template_text = template_path.read_text(encoding="utf-8")
body_text = body_path.read_text(encoding="utf-8")

if "$body$" not in template_text:
    raise ValueError("Template missing $body$ placeholder: templates/report_template.tex")

full_tex = template_text.replace("$body$", body_text)

output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(full_tex, encoding="utf-8")

print(f"Generated merged TeX file: {output_path}")
