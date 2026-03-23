import json
from pathlib import Path

from config import RUNS_DIR
from parsers.text_loader import load_text
from llm.extractor import ExperimentExtractor
from validators.experiment_validator import validate_experiment
from generators.inp_generator import generate_inp
from solvers.calculix_runner import run_calculix
from postprocess.result_reader import summarize_result, parse_dat_results


def ensure_run_dir() -> Path:
    run_dir = Path(RUNS_DIR)
    run_dir.mkdir(parents=True, exist_ok=True)
    return run_dir


def save_json(data: dict, path: Path) -> None:
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )


def main():
    input_file = "examples/sample_experiment.txt"

    run_dir = ensure_run_dir()
    extractor = ExperimentExtractor()

    print("1) Loading experiment text...")
    text = load_text(input_file)

    print("2) Extracting structured parameters with DeepSeek...")
    exp = extractor.extract(text)

    json_path = run_dir / "experiment.json"
    save_json(exp.model_dump(), json_path)
    print(f"Saved extracted JSON to: {json_path}")

    print("3) Validating parameters...")
    validate_experiment(exp)

    print("4) Generating CalculiX input file...")
    inp_path = run_dir / "job1.inp"
    generate_inp(exp, str(inp_path))
    print(f"Generated input file: {inp_path}")

    print("5) Running CalculiX...")
    run_calculix(str(inp_path))

    print("6) Reading file existence summary...")
    summary = summarize_result(str(run_dir), "job1")
    print(json.dumps(summary, indent=2, ensure_ascii=False))

    print("7) Parsing DAT results...")
    parsed = parse_dat_results(str(run_dir), "job1")
    print(json.dumps(parsed, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()