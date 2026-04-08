from schemas.experiment_schema import ExperimentData

def build_template_payload(exp: ExperimentData) -> dict:
    g = exp.geometry
    return {
        "shape": g.shape,
        "axis": g.axis,
        "length": g.length,
        "width": g.width,
        "height": g.height,
        "radius": g.radius,
        "diameter": g.diameter,
        "element_size": g.element_size,
        "elastic_modulus": exp.material.elastic_modulus,
        "poisson_ratio": exp.material.poisson_ratio,
        "density": exp.material.density,
        "boundary_conditions": [bc.model_dump() for bc in exp.boundary_conditions],
        "load": exp.load.model_dump(),
    }