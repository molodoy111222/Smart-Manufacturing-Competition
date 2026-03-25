from pathlib import Path


def check_run_result(project_dir: str, run_result: dict) -> dict:
    """
    检查生成项目是否成功运行，并检查是否产出常见结果文件。
    """
    project_path = Path(project_dir)

    output_suffixes = {".csv", ".png", ".jpg", ".jpeg", ".pdf", ".html"}
    output_dirs = {"outputs", "results"}

    found_outputs = []
    for path in project_path.rglob("*"):
        if not path.is_file():
            continue

        if path.suffix.lower() in output_suffixes:
            found_outputs.append(path)
            continue

        if any(part.lower() in output_dirs for part in path.parts):
            found_outputs.append(path)

    # 去重并保持可读顺序
    found_output_paths = sorted({str(p) for p in found_outputs})

    return {
        "run_success": bool(run_result.get("success", False)),
        "returncode": run_result.get("returncode"),
        "has_outputs": len(found_output_paths) > 0,
        "output_files": found_output_paths,
        "stdout_preview": (run_result.get("stdout") or "")[:1000],
        "stderr_preview": (run_result.get("stderr") or "")[:1000],
        "command": run_result.get("command"),
    }
