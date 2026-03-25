from schemas.experiment_schema import ExperimentData
from templates.block_3d_tension import generate_block_macro
from templates.cylinder_3d_tension import generate_cylinder_macro
from templates.plate_with_hole_tension import generate_plate_with_hole_macro


def generate_macro_by_template(exp: ExperimentData, out_path: str) -> str:
    specimen_type = exp.specimen_type.lower().strip()

    if specimen_type == "block":
        return generate_block_macro(exp, out_path)
    if specimen_type == "cylinder":
        return generate_cylinder_macro(exp, out_path)
    if specimen_type == "plate_with_hole":
        return generate_plate_with_hole_macro(exp, out_path)

    raise ValueError(f"No template found for specimen_type: {exp.specimen_type}")