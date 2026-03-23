from pathlib import Path
from schemas.experiment_schema import ExperimentData


def generate_mapdl_macro(exp: ExperimentData, out_path: str) -> str:
    """
    Generate a simple MAPDL macro for a 2-node axial bar analysis.
    """

    lines = []

    lines.append("/CLEAR")
    lines.append("/FILNAME,job1")
    lines.append("/PREP7")

    # Element and material
    lines.append("ET,1,LINK180")
    lines.append(f"R,1,{exp.geometry.area}")
    lines.append(f"MP,EX,1,{exp.material.elastic_modulus}")
    lines.append(f"MP,PRXY,1,{exp.material.poisson_ratio}")

    if exp.material.density is not None:
        lines.append(f"MP,DENS,1,{exp.material.density}")

    # Nodes
    lines.append("N,1,0,0,0")
    lines.append(f"N,2,{exp.geometry.length},0,0")

    # Element
    lines.append("TYPE,1")
    lines.append("REAL,1")
    lines.append("MAT,1")
    lines.append("E,1,2")

    # Boundary conditions
    for bc in exp.boundary_conditions:
        if bc.type == "fixed":
            lines.append(f"D,{bc.node},UX,0")
        elif bc.type == "displacement":
            lines.append(f"D,{bc.node},UX,{bc.value}")
        else:
            raise ValueError(f"Unsupported boundary condition type: {bc.type}")

    # Solution
    lines.append("/SOLU")
    lines.append("ANTYPE,0")

    if exp.load.type == "force":
        lines.append(f"F,2,FX,{exp.load.value}")
    elif exp.load.type == "displacement":
        lines.append(f"D,2,UX,{exp.load.value}")
    else:
        raise ValueError(f"Unsupported load type: {exp.load.type}")

    lines.append("SOLVE")
    lines.append("FINISH")

    # Post-processing commands for text output
    lines.append("/POST1")
    lines.append("SET,LAST")
    lines.append("/OUTPUT,job1_post,txt")
    lines.append("PRNSOL,U,COMP")
    lines.append("PRRSOL")
    lines.append("/OUTPUT")
    lines.append("FINISH")

    text = "\n".join(lines)
    Path(out_path).write_text(text, encoding="utf-8")
    return out_path