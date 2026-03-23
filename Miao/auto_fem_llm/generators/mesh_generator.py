from schemas.experiment_schema import ExperimentData


def generate_bar_mesh(exp: ExperimentData) -> dict:
    """
    Generate the simplest 1D bar mesh:
    2 nodes, 1 element.
    """

    length = exp.geometry.length

    nodes = {
        1: 0.0,
        2: length,
    }

    elements = {
        1: (1, 2),
    }

    return {
        "nodes": nodes,
        "elements": elements,
    }