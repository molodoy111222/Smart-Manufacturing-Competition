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


def build_3d_result_package(run_dir: str, elastic_modulus: float) -> dict:
    df = read_nodal_results(run_dir)

    if df.empty:
        raise ValueError("Nodal result table is empty.")

    df = df.sort_values(["x", "y", "z"]).reset_index(drop=True)

    x_min = float(df["x"].min())
    x_max = float(df["x"].max())
    length = x_max - x_min

    if length <= 0:
        raise ValueError("Computed model length is invalid.")

    left_face = df[np_isclose(df["x"], x_min)]
    right_face = df[np_isclose(df["x"], x_max)]

    left_mean_ux = float(left_face["ux"].mean())
    right_mean_ux = float(right_face["ux"].mean())

    axial_strain = (right_mean_ux - left_mean_ux) / length
    axial_stress = elastic_modulus * axial_strain

    result = {
        "length": length,
        "left_face_mean_ux": left_mean_ux,
        "right_face_mean_ux": right_mean_ux,
        "axial_strain_mvp": axial_strain,
        "axial_stress_mvp": axial_stress,
        "max_displacement_magnitude": float(df["umag"].max()),
        "node_count": int(len(df)),
    }

    result_path = Path(run_dir) / "parsed_results.json"
    result_path.write_text(json.dumps(result, indent=2), encoding="utf-8")

    profile = (
        df.groupby(df["x"].round(6), as_index=False)
        .agg({
            "ux": "mean",
            "uy": "mean",
            "uz": "mean",
            "umag": "mean",
            "seqv": "mean",
            "x": "mean",
        })
        .sort_values("x")
        .reset_index(drop=True)
    )
    profile["strain_mvp"] = axial_strain
    profile["stress_mvp"] = axial_stress

    profile_path = Path(run_dir) / "x_profile_results.csv"
    profile.to_csv(profile_path, index=False)

    return result


def np_isclose(series, value, atol=1e-8):
    return (series - value).abs() <= atol