import json
from pathlib import Path

from config import RUNS_DIR
from parsers.text_loader import load_text
from llm.extractor import ExperimentExtractor
from validators.experiment_validator import validate_experiment
from templates.router import generate_macro_by_template
from solvers.ansys_mechanical_runner import run_ansys_mapdl
from postprocess.ansys_result_reader import (
    read_ansys_summary,
    build_3d_result_package,
)
from postprocess.visualizer import (
    plot_ansys_style_displacement,
    plot_ansys_style_stress,
    plot_ansys_style_ux,
    plot_ansys_style_xmax_surface,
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
        encoding="utf-8",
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

    print("4) Routing template and generating ANSYS MAPDL macro...")
    macro_path = run_dir / "job1.mac"
    generate_macro_by_template(exp, str(macro_path))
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

    print("8) Generating continuous ANSYS-style visualizations...")

    generated = []

    try:
        fig1 = plot_ansys_style_displacement(str(run_dir), scale=50.0)
        generated.append(fig1)
    except Exception as e:
        print(f"ansys_style_displacement failed: {e}")

    try:
        fig2 = plot_ansys_style_ux(str(run_dir), scale=50.0)
        generated.append(fig2)
    except Exception as e:
        print(f"ansys_style_ux failed: {e}")

    try:
        fig3 = plot_ansys_style_stress(str(run_dir), scale=50.0)
        generated.append(fig3)
    except Exception as e:
        print(f"ansys_style_stress failed: {e}")

    try:
        fig4 = plot_ansys_style_xmax_surface(str(run_dir), field="umag", scale=50.0)
        generated.append(fig4)
    except Exception as e:
        print(f"ansys_style_xmax_umag failed: {e}")

    try:
        fig5 = plot_ansys_style_xmax_surface(str(run_dir), field="seqv", scale=50.0)
        generated.append(fig5)
    except Exception as e:
        print(f"ansys_style_xmax_seqv failed: {e}")

    try:
        fig6 = plot_stress_distribution(str(run_dir))
        generated.append(fig6)
    except Exception as e:
        print(f"stress_distribution failed: {e}")

    try:
        fig7 = plot_strain_distribution(str(run_dir))
        generated.append(fig7)
    except Exception as e:
        print(f"strain_distribution failed: {e}")

    try:
        fig8 = plot_ux_profile(str(run_dir))
        generated.append(fig8)
    except Exception as e:
        print(f"ux_profile failed: {e}")

    print("Generated figures:")
    for fig in generated:
        print(fig)

    print("Done.")


if __name__ == "__main__":
    main()