from pathlib import Path
from llm.extractor import save_experiment_json
from rag.retriever import retrieve_template
from orchestration.workbench_runner import (
    get_workbench_client,
    create_static_structural_system,
    start_mechanical_service,
)
from mechanical.mechanical_builder import MechanicalAutomation
from config import GEOMETRY_FILE


def run_pipeline(exp, runs_dir: str, ansys_version: int = 241):
    runs = Path(runs_dir)
    runs.mkdir(parents=True, exist_ok=True)

    exp_path = runs / "experiment.json"
    save_experiment_json(exp, str(exp_path))

    template = retrieve_template(
        shape=exp.geometry.shape,
        task="static_structural",
        index_path=str(Path(__file__).resolve().parents[1] / "rag" / "template_index.json")
    )

    wb = get_workbench_client()
    sys_name = create_static_structural_system(wb)
    mech_port = start_mechanical_service(wb, sys_name)

    mech = MechanicalAutomation()
    mech.connect(mech_port)

    mech_summary = mech.build_and_solve(
        exp=exp,
        project_dir=str(runs / "mechanical_project"),
        geometry_file=GEOMETRY_FILE,
    )

    result = {
        "template": template,
        "workbench_system": sys_name,
        "mechanical_port": mech_port,
        "geometry_file": GEOMETRY_FILE,
        "mechanical_summary": mech_summary,
    }
    return result