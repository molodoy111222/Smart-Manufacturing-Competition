from pathlib import Path


def summarize_result(run_dir: str, jobname: str) -> dict:
    dat_file = Path(run_dir) / f"{jobname}.dat"
    frd_file = Path(run_dir) / f"{jobname}.frd"
    sta_file = Path(run_dir) / f"{jobname}.sta"
    cvg_file = Path(run_dir) / f"{jobname}.cvg"

    return {
        "dat_exists": dat_file.exists(),
        "frd_exists": frd_file.exists(),
        "sta_exists": sta_file.exists(),
        "cvg_exists": cvg_file.exists(),
        "dat_file": str(dat_file),
        "frd_file": str(frd_file),
        "sta_file": str(sta_file),
        "cvg_file": str(cvg_file),
    }