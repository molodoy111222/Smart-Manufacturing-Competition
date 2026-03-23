from pathlib import Path

project_name = "auto_ansys_llm"

dirs = [
    "prompts",
    "schemas",
    "llm",
    "parsers",
    "validators",
    "generators",
    "solvers",
    "postprocess",
    "examples",
    "runs",
]

files = [
    "README.md",
    "requirements.txt",
    ".env",
    "main.py",
    "config.py",
    "prompts/system_prompt.txt",
    "prompts/extraction_prompt.txt",
    "schemas/experiment_schema.py",
    "llm/client.py",
    "llm/extractor.py",
    "parsers/text_loader.py",
    "validators/experiment_validator.py",
    "generators/mechanical_script_generator.py",
    "solvers/ansys_mechanical_runner.py",
    "postprocess/ansys_result_reader.py",
    "postprocess/visualizer.py",
    "examples/sample_experiment.txt",
    "runs/.gitkeep",
    "schemas/__init__.py",
    "llm/__init__.py",
    "parsers/__init__.py",
    "validators/__init__.py",
    "generators/__init__.py",
    "solvers/__init__.py",
    "postprocess/__init__.py",
]

base = Path(project_name)
base.mkdir(parents=True, exist_ok=True)

for d in dirs:
    (base / d).mkdir(parents=True, exist_ok=True)

for f in files:
    file_path = base / f
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.touch(exist_ok=True)

print(f"Project structure created at: {base.resolve()}")