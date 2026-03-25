import json
from pathlib import Path

from config import RUNS_DIR
from parsers.text_loader import load_text
from llm.extractor import ExperimentExtractor
from validators.experiment_validator import validate_experiment
from generators.mechanical_script_generator import generate_mapdl_macro
from solvers.ansys_mechanical_runner import run_ansys_mapdl
from postprocess.ansys_result_reader import (
    read_ansys_summary,
    build_3d_result_package,
)
from postprocess.visualizer import (
    plot_3d_deformed_cloud,
    plot_displacement_magnitude_cloud,
    plot_stress_distribution,
    plot_strain_distribution,
    plot_ux_profile,
)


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

    print("4) Generating ANSYS MAPDL macro...")
    macro_path = run_dir / "job1.mac"
    generate_mapdl_macro(exp, str(macro_path))
    print(f"Generated MAPDL macro: {macro_path}")

    print("5) Running ANSYS MAPDL...")
    summary = run_ansys_mapdl(str(macro_path), str(run_dir))
    print(json.dumps(summary, indent=2, ensure_ascii=False))

    print("6) Reading ANSYS summary...")
    ansys_summary = read_ansys_summary(str(run_dir))
    print(json.dumps(ansys_summary, indent=2, ensure_ascii=False))

    print("7) Building parsed 3D results...")
    parsed_results = build_3d_result_package(
        str(run_dir),
        elastic_modulus=exp.material.elastic_modulus,
    )
    print(json.dumps(parsed_results, indent=2, ensure_ascii=False))

    print("8) Generating 3D visualizations...")
    fig1 = plot_3d_deformed_cloud(str(run_dir), scale=50.0)
    fig2 = plot_displacement_magnitude_cloud(str(run_dir))
    fig3 = plot_ux_profile(str(run_dir))
    fig4 = plot_strain_distribution(str(run_dir))
    fig5 = plot_stress_distribution(str(run_dir))

    print("Generated figures:")
    print(fig1)
    print(fig2)
    print(fig3)
    print(fig4)
    print(fig5)

    print("Done.")


if __name__ == "__main__":
    main()