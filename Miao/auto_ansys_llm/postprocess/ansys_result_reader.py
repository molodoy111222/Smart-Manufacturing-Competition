import json
from pathlib import Path
import pandas as pd


def read_ansys_summary(run_dir: str) -> dict:
    path = Path(run_dir) / "ansys_summary.json"
    if not path.exists():
        raise FileNotFoundError(f"Summary file not found: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def read_nodal_results(run_dir: str) -> pd.DataFrame:
    path = Path(run_dir) / "nodal_results.csv"
    if not path.exists():
        raise FileNotFoundError(f"Nodal CSV not found: {path}")
    return pd.read_csv(path)


def build_mvp_result_package(run_dir: str, elastic_modulus: float) -> dict:
    nodal_df = read_nodal_results(run_dir)

    if nodal_df.empty:
        raise ValueError("Nodal result table is empty.")

    x_min = float(nodal_df["x"].min())
    x_max = float(nodal_df["x"].max())
    length = x_max - x_min

    right_node = nodal_df.loc[nodal_df["x"].idxmax()]
    u_end = float(right_node["ux"])

    strain = u_end / length if length != 0 else 0.0
    stress = elastic_modulus * strain

    result = {
        "length": length,
        "end_displacement": u_end,
        "axial_strain_mvp": strain,
        "axial_stress_mvp": stress,
        "max_abs_displacement": float(nodal_df["ux"].abs().max()),
        "node_count": int(len(nodal_df)),
    }

    result_path = Path(run_dir) / "parsed_results.json"
    result_path.write_text(json.dumps(result, indent=2), encoding="utf-8")

    return result