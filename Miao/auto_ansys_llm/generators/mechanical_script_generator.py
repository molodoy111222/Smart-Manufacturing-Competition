from pathlib import Path
from schemas.experiment_schema import ExperimentData


def _face_loc(face: str, exp: ExperimentData):
    if face == "x_min":
        return "X", 0.0
    if face == "x_max":
        return "X", exp.geometry.length
    if face == "y_min":
        return "Y", 0.0
    if face == "y_max":
        return "Y", exp.geometry.width
    if face == "z_min":
        return "Z", 0.0
    if face == "z_max":
        return "Z", exp.geometry.height
    raise ValueError(f"Unsupported face: {face}")


def generate_mapdl_macro(exp: ExperimentData, out_path: str) -> str:
    length = exp.geometry.length
    width = exp.geometry.width
    height = exp.geometry.height
    element_size = exp.geometry.element_size or min(length, width, height) / 5.0

    lines = []

    lines.append("/CLEAR")
    lines.append("/FILNAME,job1")
    lines.append("/PREP7")

    # 3D solid element
    lines.append("ET,1,SOLID185")

    # Material
    lines.append(f"MP,EX,1,{exp.material.elastic_modulus}")
    lines.append(f"MP,PRXY,1,{exp.material.poisson_ratio}")
    if exp.material.density is not None:
        lines.append(f"MP,DENS,1,{exp.material.density}")

    # Geometry: rectangular block
    lines.append(f"BLOCK,0,{length},0,{width},0,{height}")

    # Mesh
    lines.append(f"ESIZE,{element_size}")
    lines.append("VMESH,ALL")

    # Boundary conditions
    for bc in exp.boundary_conditions:
        axis, coord = _face_loc(bc.face, exp)
        lines.append("ALLSEL,ALL")
        lines.append(f"NSEL,S,LOC,{axis},{coord}")
        for dof in bc.dofs:
            lines.append(f"D,ALL,{dof},{bc.value}")

    # Solve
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

    # Post-processing text output
    lines.append("/POST1")
    lines.append("SET,LAST")
    lines.append("/OUTPUT,job1_post,txt")
    lines.append("PRNSOL,U,COMP")
    lines.append("PRNSOL,S,COMP")
    lines.append("/OUTPUT")
    lines.append("FINISH")

    text = "\n".join(lines)
    Path(out_path).write_text(text, encoding="utf-8")
    return out_path