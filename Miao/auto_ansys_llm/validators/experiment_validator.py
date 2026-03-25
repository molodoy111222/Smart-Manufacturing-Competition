from schemas.experiment_schema import ExperimentData


class ValidationError(Exception):
    pass


def validate_experiment(exp: ExperimentData) -> None:
    errors = []

    if exp.geometry.length <= 0:
        errors.append("Geometry length must be greater than 0.")
    if exp.geometry.width <= 0:
        errors.append("Geometry width must be greater than 0.")
    if exp.geometry.height <= 0:
        errors.append("Geometry height must be greater than 0.")

    if exp.geometry.element_size is not None and exp.geometry.element_size <= 0:
        errors.append("Element size must be greater than 0.")

    if exp.material.elastic_modulus <= 0:
        errors.append("Elastic modulus must be greater than 0.")

    if not (0.0 <= exp.material.poisson_ratio < 0.5):
        errors.append("Poisson ratio must be in the range [0, 0.5).")

    valid_faces = {"x_min", "x_max", "y_min", "y_max", "z_min", "z_max"}
    valid_dofs = {"UX", "UY", "UZ"}
    valid_force_dirs = {"FX", "FY", "FZ"}
    valid_disp_dirs = {"UX", "UY", "UZ"}

    if len(exp.boundary_conditions) == 0:
        errors.append("At least one boundary condition is required.")

    for i, bc in enumerate(exp.boundary_conditions, start=1):
        if bc.face not in valid_faces:
            errors.append(f"Boundary condition #{i} has invalid face: {bc.face}")
        for dof in bc.dofs:
            if dof not in valid_dofs:
                errors.append(f"Boundary condition #{i} has invalid DOF: {dof}")

    if exp.load.face not in valid_faces:
        errors.append(f"Load face is invalid: {exp.load.face}")

    if exp.load.type == "force":
        if exp.load.direction not in valid_force_dirs:
            errors.append(f"Force direction must be one of {sorted(valid_force_dirs)}")
    elif exp.load.type == "displacement":
        if exp.load.direction not in valid_disp_dirs:
            errors.append(f"Displacement direction must be one of {sorted(valid_disp_dirs)}")
    else:
        errors.append("Load type must be 'force' or 'displacement'.")

    if exp.load.value == 0:
        errors.append("Load value cannot be zero.")

    if errors:
        raise ValidationError("\n".join(errors))