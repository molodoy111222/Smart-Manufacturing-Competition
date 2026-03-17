from pathlib import Path


def check_run_result(project_dir: str, run_result: dict) -> dict:
    """
    检查生成项目是否成功运行，并检查是否产出常见结果文件。
    """
    project_path = Path(project_dir)

    expected_outputs = [
        "results.csv",
        "output.csv",
        "figure.png",
        "regret_curves.png",
        "plot.png",
    ]

    found_outputs = []
    for pattern in expected_outputs:
        found_outputs.extend(project_path.rglob(pattern))

    found_output_paths = [str(p) for p in found_outputs]

    return {
        "run_success": bool(run_result.get("success", False)),
        "returncode": run_result.get("returncode"),
        "has_outputs": len(found_output_paths) > 0,
        "output_files": found_output_paths,
        "stdout_preview": (run_result.get("stdout") or "")[:1000],
        "stderr_preview": (run_result.get("stderr") or "")[:1000],
        "command": run_result.get("command"),
    }
