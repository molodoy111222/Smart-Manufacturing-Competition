import json
from pathlib import Path
import pandas as pd

from config import ANSYS_MAPDL_EXEC


def run_ansys_mapdl(script_path: str, run_dir: str) -> dict:
    """
    Launch MAPDL, execute the generated macro, and export result files.
    """
    try:
        from ansys.mapdl.core import launch_mapdl
    except ImportError as e:
        raise ImportError(
            "ansys-mapdl-core is not installed. Please run: pip install ansys-mapdl-core"
        ) from e

    script_file = Path(script_path)
    if not script_file.exists():
        raise FileNotFoundError(f"MAPDL macro not found: {script_path}")

    run_path = Path(run_dir)
    run_path.mkdir(parents=True, exist_ok=True)

    launch_kwargs = {
        "run_location": str(run_path.resolve()),
        "override": True,
        "cleanup_on_exit": False,
        "loglevel": "ERROR",
    }

    if ANSYS_MAPDL_EXEC:
        launch_kwargs["exec_file"] = ANSYS_MAPDL_EXEC

    print("Launching ANSYS MAPDL...")
    mapdl = launch_mapdl(**launch_kwargs)

    try:
        print(f"Running macro: {script_file}")
        mapdl.input(str(script_file.resolve()))

        print("Entering POST1...")
        mapdl.post1()
        mapdl.set("LAST")

        node_numbers = list(mapdl.mesh.nnum)
        node_coords = mapdl.mesh.nodes

        ux = mapdl.post_processing.nodal_displacement("X")
        uy = mapdl.post_processing.nodal_displacement("Y")
        uz = mapdl.post_processing.nodal_displacement("Z")

        nodal_df = pd.DataFrame({
            "node_id": node_numbers,
            "x": node_coords[:, 0],
            "y": node_coords[:, 1],
            "z": node_coords[:, 2],
            "ux": ux,
            "uy": uy,
            "uz": uz,
        })

        nodal_csv = run_path / "nodal_results.csv"
        nodal_df.to_csv(nodal_csv, index=False)

        # For this MVP single-bar model, derive element strain/stress from end displacement.
        length = float(nodal_df["x"].max() - nodal_df["x"].min())
        u_end = float(nodal_df.loc[nodal_df["x"].idxmax(), "ux"])

        # We cannot read EX directly from here unless stored, so use a simple derived output for MVP.
        # Actual modulus is embedded in macro; save what we can now, and let main also save from experiment.json if needed.
        derived = {
            "length": length,
            "u_end": u_end,
        }

        derived_json = run_path / "derived_mvp_results.json"
        derived_json.write_text(json.dumps(derived, indent=2), encoding="utf-8")

        summary = {
            "status": "success",
            "macro_file": str(script_file),
            "nodal_results_csv": str(nodal_csv),
            "derived_results_json": str(derived_json),
        }

        summary_path = run_path / "ansys_summary.json"
        summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

        return summary

    finally:
        try:
            mapdl.exit()
        except Exception:
            pass