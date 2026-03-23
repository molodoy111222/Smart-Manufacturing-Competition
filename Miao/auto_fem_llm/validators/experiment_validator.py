from schemas.experiment_schema import ExperimentData


class ValidationError(Exception):
    pass


def validate_experiment(exp: ExperimentData) -> None:
    errors = []

    if exp.geometry.length <= 0:
        errors.append("Geometry length must be greater than 0.")

    if exp.geometry.area <= 0:
        errors.append("Geometry area must be greater than 0.")

    if exp.material.elastic_modulus <= 0:
        errors.append("Elastic modulus must be greater than 0.")

    if not (0.0 <= exp.material.poisson_ratio < 0.5):
        errors.append("Poisson ratio must be in the range [0, 0.5).")

    if len(exp.boundary_conditions) == 0:
        errors.append("At least one boundary condition is required.")

    has_fixed = any(bc.type == "fixed" for bc in exp.boundary_conditions)
    if not has_fixed:
        errors.append("At least one fixed boundary condition is required to prevent rigid body motion.")

    if exp.load.value == 0:
        errors.append("Load value cannot be zero.")

    supported_bc_types = {"fixed", "displacement"}
    for i, bc in enumerate(exp.boundary_conditions, start=1):
        if bc.type not in supported_bc_types:
            errors.append(
                f"Boundary condition #{i} has unsupported type '{bc.type}'. "
                f"Supported types: {sorted(supported_bc_types)}"
            )

    supported_load_types = {"force", "displacement"}
    if exp.load.type not in supported_load_types:
        errors.append(
            f"Load type '{exp.load.type}' is unsupported. "
            f"Supported types: {sorted(supported_load_types)}"
        )

    if errors:
        raise ValidationError("\n".join(errors))