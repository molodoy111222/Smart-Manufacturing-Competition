import json
from config import RUNS_DIR, ANSYS_VERSION, WB_PORT
from llm.extractor import load_demo_experiment
from orchestration.pipeline import run_pipeline


def main():
    print("1) Loading structured experiment data...")
    exp = load_demo_experiment()

    print(f"Detected ANSYS_VERSION = {ANSYS_VERSION}")
    if WB_PORT:
        print(f"Using existing Workbench server port = {WB_PORT}")
    else:
        print("Please open Workbench, run StartServer(), and set WB_PORT.")

    print("2) Running PyWorkbench + PyMechanical pipeline...")
    result = run_pipeline(
        exp=exp,
        runs_dir=str(RUNS_DIR),
        ansys_version=ANSYS_VERSION,
    )

    print(json.dumps(result, indent=2, ensure_ascii=False))
    print("Done.")


if __name__ == "__main__":
    main()