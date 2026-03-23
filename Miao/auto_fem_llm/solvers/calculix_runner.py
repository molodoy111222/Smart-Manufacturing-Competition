import subprocess
from pathlib import Path
from config import CALCULIX_PATH


def run_calculix(inp_path: str) -> None:
    inp = Path(inp_path)

    if not inp.exists():
        raise FileNotFoundError(f"Input file not found: {inp_path}")

    jobname = inp.stem
    workdir = str(inp.parent)

    cmd = [CALCULIX_PATH, jobname]

    result = subprocess.run(
        cmd,
        cwd=workdir,
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        raise RuntimeError(
            "CalculiX failed.\n"
            f"STDOUT:\n{result.stdout}\n\n"
            f"STDERR:\n{result.stderr}"
        )