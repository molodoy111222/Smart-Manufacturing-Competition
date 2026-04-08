from pathlib import Path
import pandas as pd

def read_basic_results_with_dpf(result_file: str) -> dict:
    from ansys.dpf import core as dpf

    result_path = Path(result_file)
    if not result_path.exists():
        raise FileNotFoundError(f"Result file not found: {result_file}")

    model = dpf.Model(str(result_path))

    disp_op = model.results.displacement()
    disp_fc = disp_op.outputs.fields_container()

    stress_op = model.results.stress_von_mises()
    stress_fc = stress_op.outputs.fields_container()

    disp_field = disp_fc[0]
    stress_field = stress_fc[0]

    node_ids = disp_field.scoping.ids
    disp_data = disp_field.data
    stress_ids = stress_field.scoping.ids
    stress_data = stress_field.data

    df_disp = pd.DataFrame({
        "node_id": list(node_ids),
        "ux": disp_data[:, 0],
        "uy": disp_data[:, 1],
        "uz": disp_data[:, 2],
    })
    df_disp["umag"] = (df_disp["ux"]**2 + df_disp["uy"]**2 + df_disp["uz"]**2) ** 0.5

    df_stress = pd.DataFrame({
        "node_id": list(stress_ids),
        "seqv": stress_data,
    })

    df = df_disp.merge(df_stress, on="node_id", how="left")

    return {
        "status": "success",
        "node_count": int(len(df)),
        "max_umag": float(df["umag"].max()),
        "max_seqv": float(df["seqv"].max()) if df["seqv"].notna().any() else None,
        "dataframe": df,
    }