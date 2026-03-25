import json
from pathlib import Path
import pandas as pd

from config import ANSYS_MAPDL_EXEC


def run_ansys_mapdl(script_path: str, run_dir: str) -> dict:
    try:
        from ansys.mapdl.core import launch_mapdl, LOG
    except ImportError as e:
        raise ImportError(
            "ansys-mapdl-core is not installed. Please run: pip install ansys-mapdl-core"
        ) from e

    script_file = Path(script_path).resolve()
    if not script_file.exists():
        raise FileNotFoundError(f"MAPDL macro not found: {script_path}")

    run_path = Path(run_dir).resolve()
    run_path.mkdir(parents=True, exist_ok=True)

    debug_log = (run_path / "pymapdl_debug.log").resolve()
    mapdl_output = (run_path / "mapdl_console.txt").resolve()
    macro_run_log = (run_path / "job1_input_output.txt").resolve()

    LOG.setLevel("DEBUG")
    LOG.log_to_file(str(debug_log))

    launch_kwargs = {
        "run_location": str(run_path),
        "override": True,
        "cleanup_on_exit": False,
        "start_timeout": 120,
        "loglevel": "DEBUG",
        "mapdl_output": str(mapdl_output),
        "nproc": 1,
    }

    if ANSYS_MAPDL_EXEC:
        launch_kwargs["exec_file"] = ANSYS_MAPDL_EXEC

    print("Launching ANSYS MAPDL...")
    print(f"Run directory: {run_path}")
    print(f"Debug log: {debug_log}")
    print(f"MAPDL console output: {mapdl_output}")
    if ANSYS_MAPDL_EXEC:
        print(f"Using MAPDL executable: {ANSYS_MAPDL_EXEC}")

    try:
        mapdl = launch_mapdl(**launch_kwargs)
    except Exception as e:
        raise RuntimeError(
            "Failed to launch ANSYS MAPDL.\n"
            f"Check:\n"
            f"1) ANSYS_MAPDL_EXEC path\n"
            f"2) license availability\n"
            f"3) firewall/VPN/proxy\n"
            f"4) debug log: {debug_log}\n"
            f"5) MAPDL console output: {mapdl_output}"
        ) from e

    try:
        print(f"Running macro: {script_file}")

        # 关键：把 job1.mac 的实际执行输出保存下来
        macro_text = mapdl.input(str(script_file))
        macro_run_log.write_text(str(macro_text), encoding="utf-8")
        print(f"Saved MAPDL macro execution log to: {macro_run_log}")

        rst_path = run_path / "job1.rst"
        if not rst_path.exists():
            raise RuntimeError(
                "ANSYS solve did not produce job1.rst.\n"
                f"Please inspect:\n"
                f"- {macro_run_log}\n"
                f"- {mapdl_output}\n"
                f"- {debug_log}\n"
                f"- generated macro: {script_file}"
            )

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
        nodal_df["umag"] = (nodal_df["ux"] ** 2 + nodal_df["uy"] ** 2 + nodal_df["uz"] ** 2) ** 0.5

        try:
            seqv = mapdl.post_processing.nodal_eqv_stress()
            nodal_df["seqv"] = seqv
        except Exception:
            nodal_df["seqv"] = None

        nodal_csv = run_path / "nodal_results.csv"
        nodal_df.to_csv(nodal_csv, index=False)

        summary = {
            "status": "success",
            "macro_file": str(script_file),
            "macro_run_log": str(macro_run_log),
            "nodal_results_csv": str(nodal_csv),
            "node_count": int(len(nodal_df)),
        }

        summary_path = run_path / "ansys_summary.json"
        summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

        return summary

    finally:
        try:
            mapdl.exit()
        except Exception:
            pass