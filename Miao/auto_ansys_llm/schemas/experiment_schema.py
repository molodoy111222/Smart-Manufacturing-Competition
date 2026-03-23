from pydantic import BaseModel, Field
from typing import Optional, List


class Material(BaseModel):
    name: Optional[str] = None
    elastic_modulus: float = Field(..., description="Young's modulus in Pa")
    poisson_ratio: float = Field(..., description="Poisson ratio")
    density: Optional[float] = Field(None, description="Density in kg/m^3")


class Geometry(BaseModel):
    length: float = Field(..., description="Specimen length in meters")
    area: float = Field(..., description="Cross-sectional area in square meters")


class BoundaryCondition(BaseModel):
    type: str = Field(..., description="fixed or displacement")
    node: int
    value: float = Field(..., description="Boundary value in meters")


class Load(BaseModel):
    type: str = Field(..., description="force or displacement")
    value: float = Field(..., description="Force in N or displacement in m")


class ExperimentData(BaseModel):
    title: str
    problem_type: str
    geometry: Geometry
    material: Material
    boundary_conditions: List[BoundaryCondition]
    load: Load
    assumptions: List[str] = []
    missing_fields: List[str] = []