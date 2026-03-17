import subprocess
import sys
from pathlib import Path


def _run_command(cmd, cwd, timeout=300):
    completed = subprocess.run(
        cmd,
        cwd=str(cwd),
        capture_output=True,
        text=True,
        timeout=timeout,
        encoding="utf-8",
        errors="ignore",
    )
    return {
        "success": completed.returncode == 0,
        "returncode": completed.returncode,
        "stdout": completed.stdout,
        "stderr": completed.stderr,
        "command": " ".join(cmd),
    }


def run_generated_project(project_dir: str, timeout: int = 900) -> dict:
    project_path = Path(project_dir)

    if not project_path.exists():
        return {
            "success": False,
            "returncode": -1,
            "stdout": "",
            "stderr": f"Project directory not found: {project_dir}",
            "command": None,
        }

    # 1. 如果有 requirements.txt，先安装依赖
    req_file = project_path / "requirements.txt"
    if req_file.exists():
        install_result = _run_command(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
            cwd=project_path,
            timeout=timeout,
        )
        if not install_result["success"]:
            return install_result

    # 2. 再运行项目
    candidate_commands = []
    if (project_path / "main.py").exists():
        candidate_commands.append([sys.executable, "main.py"])
    if (project_path / "src" / "main.py").exists():
        candidate_commands.append([sys.executable, "src/main.py"])

    if not candidate_commands:
        return {
            "success": False,
            "returncode": -1,
            "stdout": "",
            "stderr": "No runnable entry file found. Expected main.py or src/main.py",
            "command": None,
        }

    last_result = None
    for cmd in candidate_commands:
        try:
            result = _run_command(cmd, cwd=project_path, timeout=timeout)
            if result["success"]:
                return result
            last_result = result
        except subprocess.TimeoutExpired as e:
            return {
                "success": False,
                "returncode": -1,
                "stdout": e.stdout or "",
                "stderr": f"Execution timed out after {timeout} seconds.",
                "command": " ".join(cmd),
            }
        except Exception as e:
            last_result = {
                "success": False,
                "returncode": -1,
                "stdout": "",
                "stderr": f"{type(e).__name__}: {e}",
                "command": " ".join(cmd),
            }

    return last_result