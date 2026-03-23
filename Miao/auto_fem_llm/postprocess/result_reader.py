import re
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


def parse_dat_results(run_dir: str, jobname: str) -> dict:
    dat_file = Path(run_dir) / f"{jobname}.dat"

    if not dat_file.exists():
        raise FileNotFoundError(f"DAT file not found: {dat_file}")

    text = dat_file.read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()

    node_displacements = _parse_node_displacements(lines)
    element_results = _parse_element_results(lines)

    return {
        "node_displacements": node_displacements,
        "element_results": element_results,
    }


def _parse_node_displacements(lines: list[str]) -> dict:
    results = {}
    capture = False

    for line in lines:
        upper = line.upper()

        if "DISPLACEMENTS" in upper:
            capture = True
            continue

        if capture:
            if not line.strip():
                continue

            if "STRESSES" in upper or "STRAINS" in upper:
                break

            nums = _extract_numbers(line)
            if len(nums) >= 2:
                node_id = int(float(nums[0]))
                u1 = float(nums[1])
                results[node_id] = {
                    "U1": u1
                }

    return results


def _parse_element_results(lines: list[str]) -> dict:
    results = {}
    capture_stress = False
    capture_strain = False

    for line in lines:
        upper = line.upper()

        if "STRESSES" in upper:
            capture_stress = True
            capture_strain = False
            continue

        if "STRAINS" in upper:
            capture_stress = False
            capture_strain = True
            continue

        if capture_stress:
            nums = _extract_numbers(line)
            if len(nums) >= 2:
                elem_id = int(float(nums[0]))
                value = float(nums[1])
                results.setdefault(elem_id, {})
                results[elem_id]["S"] = value

        if capture_strain:
            nums = _extract_numbers(line)
            if len(nums) >= 2:
                elem_id = int(float(nums[0]))
                value = float(nums[1])
                results.setdefault(elem_id, {})
                results[elem_id]["E"] = value

    return results


def _extract_numbers(line: str) -> list[str]:
    pattern = r"[-+]?\d*\.?\d+(?:[Ee][-+]?\d+)?"
    return re.findall(pattern, line)