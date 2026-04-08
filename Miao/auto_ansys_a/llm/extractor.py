import json
from schemas.experiment_schema import ExperimentData

def load_demo_experiment() -> ExperimentData:
    demo = {
        "geometry": {
            "shape": "cylinder",
            "length": 0.1,
            "radius": 0.01,
            "axis": "z",
            "element_size": 0.003
        },
        "material": {
            "elastic_modulus": 210000000000.0,
            "poisson_ratio": 0.3,
            "density": 7850
        },
        "boundary_conditions": [
            {
                "face": "z_min",
                "dofs": ["UX", "UY", "UZ"],
                "value": 0.0
            }
        ],
        "load": {
            "face": "z_max",
            "type": "displacement",
            "direction": "UZ",
            "value": 1.5e-6
        }
    }
    return ExperimentData.model_validate(demo)

def save_experiment_json(exp: ExperimentData, path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(exp.model_dump(), f, indent=2, ensure_ascii=False)