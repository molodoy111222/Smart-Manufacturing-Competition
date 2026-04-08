from pathlib import Path

# ===== 路径设置 =====
project_root = Path(r"D:\Smart Manufacturing Competition\Tang\LLM_RAG_ESSAY")
template_path = project_root / "templates" / "report_template.tex"
body_path = project_root / "outputs" / "latex_sections" / "body.tex"
output_path = project_root / "outputs" / "latex" / "final_essay_full.tex"

# ===== 读取文件 =====
template_text = template_path.read_text(encoding="utf-8")
body_text = body_path.read_text(encoding="utf-8")

# ===== 检查模板占位符 =====
if "$body$" not in template_text:
    raise ValueError("模板中未找到 $body$ 占位符，请检查 report_template.tex")

# ===== 生成新 tex 文件 =====
full_tex = template_text.replace("$body$", body_text)

# ===== 保存 =====
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(full_tex, encoding="utf-8")

print(f"✅ 已生成新文件：{output_path}")