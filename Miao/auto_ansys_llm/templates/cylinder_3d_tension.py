from pathlib import Path
from schemas.experiment_schema import ExperimentData


def _face_loc(face: str, exp: ExperimentData):
    if face == "x_min":
        return "X", 0.0
    if face == "x_max":
        return "X", exp.geometry.length
    raise ValueError(f"Unsupported cylinder face: {face}")


def generate_cylinder_macro(exp: ExperimentData, out_path: str) -> str:
    length = exp.geometry.length
    radius = exp.geometry.radius
    element_size = exp.geometry.element_size or min(length, radius) / 6.0

    lines = []
    lines.append("/CLEAR")
    lines.append("/FILNAME,job1")
    lines.append("/PREP7")

    # 改成更适合自由网格的 10 节点四面体单元
    lines.append("ET,1,SOLID187")

    # Material
    lines.append(f"MP,EX,1,{exp.material.elastic_modulus}")
    lines.append(f"MP,PRXY,1,{exp.material.poisson_ratio}")
    if exp.material.density is not None:
        lines.append(f"MP,DENS,1,{exp.material.density}")

    # Working plane = YZ plane, depth along +X
    lines.append("CSYS,0")
    lines.append("WPLANE,-1,0,0,0,0,1,0,0,0,1")

    # 直接创建圆柱体积
    lines.append(f"CYL4,0,0,{radius},0,0,360,{length}")

    # 自由体网格
    lines.append("ALLSEL,ALL")
    lines.append(f"ESIZE,{element_size}")
    lines.append("SMRTSIZE,2")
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
        lines.append("*IF,ncount,LE,0,THEN")
        lines.append("/COM,ERROR: No nodes selected on loading face.")
        lines.append("*ELSE")
        lines.append(f"fper={exp.load.value}/ncount")
        lines.append(f"F,ALL,{exp.load.direction},fper")
        lines.append("*ENDIF")
    else:
        raise ValueError(f"Unsupported load type: {exp.load.type}")

    lines.append("ALLSEL,ALL")
    lines.append("SOLVE")
    lines.append("FINISH")

    text = "\n".join(lines)
    Path(out_path).write_text(text, encoding="utf-8")
    return out_path