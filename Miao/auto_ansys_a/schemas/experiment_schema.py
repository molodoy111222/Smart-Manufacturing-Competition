from typing import List, Literal, Optional
from pydantic import BaseModel, Field

ShapeType = Literal["block", "cylinder", "sphere", "cone", "tube", "generic_3d"]
AxisType = Literal["x", "y", "z"]

class GeometryData(BaseModel):
    shape: ShapeType
    axis: AxisType = "z"
    length: Optional[float] = None
    width: Optional[float] = None
    height: Optional[float] = None
    radius: Optional[float] = None
    inner_radius: Optional[float] = None
    diameter: Optional[float] = None
    element_size: Optional[float] = None

class MaterialData(BaseModel):
    elastic_modulus: float
    poisson_ratio: float
    density: Optional[float] = None

class BoundaryConditionData(BaseModel):
    face: str
    dofs: List[str]
    value: float = 0.0

class LoadData(BaseModel):
    face: str
    type: Literal["displacement", "force", "pressure"]
    direction: Literal["UX", "UY", "UZ", "FX", "FY", "FZ", "PRES"]
    value: float

class ExperimentData(BaseModel):
    geometry: GeometryData
    material: MaterialData
    boundary_conditions: List[BoundaryConditionData] = Field(default_factory=list)
    load: LoadData