from pydantic import BaseModel, Field
from typing import Optional, List


class Material(BaseModel):
    name: Optional[str] = None
    elastic_modulus: float = Field(..., description="Young's modulus in Pa")
    poisson_ratio: float = Field(..., description="Poisson ratio")
    density: Optional[float] = Field(None, description="Density in kg/m^3")


class Geometry(BaseModel):
    length: Optional[float] = Field(None, description="Length in meters")
    width: Optional[float] = Field(None, description="Width in meters")
    height: Optional[float] = Field(None, description="Height in meters")
    radius: Optional[float] = Field(None, description="Radius in meters")
    thickness: Optional[float] = Field(None, description="Thickness in meters")
    hole_radius: Optional[float] = Field(None, description="Hole radius in meters")
    element_size: Optional[float] = Field(None, description="Mesh element size in meters")


class BoundaryCondition(BaseModel):
    face: str = Field(..., description="x_min, x_max, y_min, y_max, z_min, z_max")
    dofs: List[str] = Field(..., description="List of constrained DOFs, e.g. ['UX','UY','UZ']")
    value: float = Field(..., description="Boundary value")


class Load(BaseModel):
    type: str = Field(..., description="force or displacement")
    face: str = Field(..., description="x_min, x_max, y_min, y_max, z_min, z_max")
    direction: str = Field(..., description="FX,FY,FZ or UX,UY,UZ")
    value: float = Field(..., description="Force in N or displacement in m")


class ExperimentData(BaseModel):
    title: str
    specimen_type: str
    problem_type: str
    geometry: Geometry
    material: Material
    boundary_conditions: List[BoundaryCondition]
    load: Load
    assumptions: List[str] = []
    missing_fields: List[str] = []