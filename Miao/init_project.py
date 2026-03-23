from pathlib import Path

project_name = "auto_fem_llm"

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
    "templates",
]

files = [
    "README.md",
    "requirements.txt",
    ".env",
    "main.py",
    "config.py",
    "prompts/extraction_prompt.txt",
    "prompts/system_prompt.txt",
    "schemas/experiment_schema.py",
    "llm/client.py",
    "llm/extractor.py",
    "parsers/text_loader.py",
    "validators/experiment_validator.py",
    "generators/inp_generator.py",
    "generators/mesh_generator.py",
    "solvers/calculix_runner.py",
    "postprocess/result_reader.py",
    "examples/sample_experiment.txt",
    "examples/sample_output.json",
    "runs/.gitkeep",
    "templates/calculix_static_template.inp",
]

base = Path(project_name)
base.mkdir(exist_ok=True)

for d in dirs:
    (base / d).mkdir(parents=True, exist_ok=True)

for f in files:
    file_path = base / f
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.touch(exist_ok=True)

print(f"Project structure created at: {base.resolve()}")