from pathlib import Path
from schemas.experiment_schema import ExperimentData
from generators.mesh_generator import generate_bar_mesh


def generate_inp(exp: ExperimentData, out_path: str) -> str:
    mesh = generate_bar_mesh(exp)
    nodes = mesh["nodes"]
    elements = mesh["elements"]

    lines = []
    lines.append("*HEADING")
    lines.append(f"Auto-generated FEM input: {exp.title}")
    lines.append("")

    lines.append("*NODE")
    for node_id, x in nodes.items():
        lines.append(f"{node_id}, {x}, 0.0, 0.0")

    lines.append("")
    lines.append("*ELEMENT, TYPE=T3D2, ELSET=EALL")
    for elem_id, (n1, n2) in elements.items():
        lines.append(f"{elem_id}, {n1}, {n2}")

    lines.append("")
    lines.append("*MATERIAL, NAME=MAT1")
    lines.append("*ELASTIC")
    lines.append(f"{exp.material.elastic_modulus}, {exp.material.poisson_ratio}")

    if exp.material.density is not None:
        lines.append("*DENSITY")
        lines.append(f"{exp.material.density}")

    lines.append("")
    lines.append("*SOLID SECTION, ELSET=EALL, MATERIAL=MAT1")
    lines.append(f"{exp.geometry.area}")

    lines.append("")
    lines.append("*BOUNDARY")
    for bc in exp.boundary_conditions:
        if bc.type == "fixed":
            lines.append(f"{bc.node}, 1, 1, 0.0")
        elif bc.type == "displacement":
            lines.append(f"{bc.node}, 1, 1, {bc.value}")
        else:
            raise ValueError(f"Unsupported boundary condition type: {bc.type}")

    lines.append("")
    lines.append("*STEP")
    lines.append("*STATIC")

    if exp.load.type == "force":
        lines.append("*CLOAD")
        lines.append(f"2, 1, {exp.load.value}")
    elif exp.load.type == "displacement":
        lines.append("*BOUNDARY")
        lines.append(f"2, 1, 1, {exp.load.value}")
    else:
        raise ValueError(f"Unsupported load type: {exp.load.type}")

    lines.append("")
    lines.append("*NODE PRINT, NSET=NALL")
    lines.append("U")

    lines.append("")
    lines.append("*EL PRINT, ELSET=EALL")
    lines.append("S, E")

    lines.append("")
    lines.append("*NODE FILE")
    lines.append("U")

    lines.append("")
    lines.append("*EL FILE")
    lines.append("S, E")

    lines.append("*END STEP")

    text = "\n".join(lines)
    Path(out_path).write_text(text, encoding="utf-8")
    return out_path