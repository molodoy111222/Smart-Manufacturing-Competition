from pathlib import Path
from schemas.experiment_schema import ExperimentData


def _face_loc(face: str, exp: ExperimentData):
    if face == "x_min":
        return "X", -exp.geometry.length / 2.0
    if face == "x_max":
        return "X", exp.geometry.length / 2.0
    if face == "y_min":
        return "Y", -exp.geometry.width / 2.0
    if face == "y_max":
        return "Y", exp.geometry.width / 2.0
    if face == "z_min":
        return "Z", -exp.geometry.thickness / 2.0
    if face == "z_max":
        return "Z", exp.geometry.thickness / 2.0
    raise ValueError(f"Unsupported face: {face}")


def generate_plate_with_hole_macro(exp: ExperimentData, out_path: str) -> str:
    length = exp.geometry.length
    width = exp.geometry.width
    thickness = exp.geometry.thickness
    hole_radius = exp.geometry.hole_radius
    element_size = exp.geometry.element_size or min(length, width, thickness) / 10.0

    x1 = -length / 2.0
    x2 = length / 2.0
    y1 = -width / 2.0
    y2 = width / 2.0
    z1 = -thickness / 2.0
    z2 = thickness / 2.0

    lines = []
    lines.append("/CLEAR")
    lines.append("/FILNAME,job1")
    lines.append("/PREP7")
    lines.append("ET,1,SOLID185")
    lines.append(f"MP,EX,1,{exp.material.elastic_modulus}")
    lines.append(f"MP,PRXY,1,{exp.material.poisson_ratio}")

    if exp.material.density is not None:
        lines.append(f"MP,DENS,1,{exp.material.density}")

    # plate block
    lines.append(f"BLOCK,{x1},{x2},{y1},{y2},{z1},{z2}")
    # hole cylinder through thickness
    lines.append(f"CYL4,0,0,{hole_radius},,,{thickness}")
    lines.append("VSBV,1,2")
    lines.append(f"ESIZE,{element_size}")
    lines.append("VMESH,ALL")

    for bc in exp.boundary_conditions:
        axis, coord = _face_loc(bc.face, exp)
        lines.append("ALLSEL,ALL")
        lines.append(f"NSEL,S,LOC,{axis},{coord}")
        for dof in bc.dofs:
            lines.append(f"D,ALL,{dof},{bc.value}")

    lines.append("ALLSEL,ALL")
    lines.append("/SOLU")
    lines.append("ANTYPE,0")

    axis, coord = _face_loc(exp.load.face, exp)
    lines.append("ALLSEL,ALL")
    lines.append(f"NSEL,S,LOC,{axis},{coord}")

    if exp.load.type == "displacement":
        lines.append(f"D,ALL,{exp.load.direction},{exp.load.value}")
    elif exp.load.type == "force":
        lines.append("*GET,ncount,NODE,0,COUNT")
        lines.append(f"fper={exp.load.value}/ncount")
        lines.append(f"F,ALL,{exp.load.direction},fper")
    else:
        raise ValueError(f"Unsupported load type: {exp.load.type}")

    lines.append("ALLSEL,ALL")
    lines.append("SOLVE")
    lines.append("FINISH")
    lines.append("/POST1")
    lines.append("SET,LAST")
    lines.append("FINISH")

    text = "\n".join(lines)
    Path(out_path).write_text(text, encoding="utf-8")
    return out_path