from pathlib import Path

PROJECT_ROOT = Path("auto_ansys_a")

dirs = [
    PROJECT_ROOT,
    PROJECT_ROOT / "schemas",
    PROJECT_ROOT / "llm",
    PROJECT_ROOT / "rag",
    PROJECT_ROOT / "orchestration",
    PROJECT_ROOT / "mechanical",
    PROJECT_ROOT / "post",
    PROJECT_ROOT / "runs",
]

files = [
    PROJECT_ROOT / "main.py",
    PROJECT_ROOT / "config.py",
    PROJECT_ROOT / "requirements.txt",
    PROJECT_ROOT / "README.md",

    PROJECT_ROOT / "schemas" / "__init__.py",
    PROJECT_ROOT / "schemas" / "experiment_schema.py",

    PROJECT_ROOT / "llm" / "__init__.py",
    PROJECT_ROOT / "llm" / "extractor.py",

    PROJECT_ROOT / "rag" / "__init__.py",
    PROJECT_ROOT / "rag" / "retriever.py",
    PROJECT_ROOT / "rag" / "template_index.json",

    PROJECT_ROOT / "orchestration" / "__init__.py",
    PROJECT_ROOT / "orchestration" / "workbench_runner.py",
    PROJECT_ROOT / "orchestration" / "pipeline.py",

    PROJECT_ROOT / "mechanical" / "__init__.py",
    PROJECT_ROOT / "mechanical" / "mechanical_builder.py",
    PROJECT_ROOT / "mechanical" / "templates.py",
    PROJECT_ROOT / "mechanical" / "named_selections.py",

    PROJECT_ROOT / "post" / "__init__.py",
    PROJECT_ROOT / "post" / "dpf_reader.py",
    PROJECT_ROOT / "post" / "visualization.py",
]

for d in dirs:
    d.mkdir(parents=True, exist_ok=True)

for f in files:
    if not f.exists():
        f.write_text("", encoding="utf-8")

print(f"Created project at: {PROJECT_ROOT.resolve()}")