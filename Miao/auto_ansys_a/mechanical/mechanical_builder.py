import json
from pathlib import Path
from schemas.experiment_schema import ExperimentData


class MechanicalAutomation:
    def __init__(self):
        self.client = None

    def connect(self, port: int):
        from ansys.mechanical.core import connect_to_mechanical
        print(f"Connecting to Mechanical server on localhost:{port}")
        self.client = connect_to_mechanical(ip="localhost", port=port)
        return self.client

    def close(self):
        try:
            if self.client is not None:
                self.client.exit()
        except Exception:
            pass

    def _build_mechanical_script(self, exp: ExperimentData, geometry_file: str, project_dir: str) -> str:
        payload = {
            "geometry_file": str(Path(geometry_file).resolve()),
            "project_dir": str(Path(project_dir).resolve()),
            "shape": exp.geometry.shape,
            "axis": exp.geometry.axis,
            "length": exp.geometry.length,
            "radius": exp.geometry.radius,
            "diameter": exp.geometry.diameter,
            "element_size": exp.geometry.element_size,
            "elastic_modulus": exp.material.elastic_modulus,
            "poisson_ratio": exp.material.poisson_ratio,
            "density": exp.material.density,
            "boundary_conditions": [bc.model_dump() for bc in exp.boundary_conditions],
            "load": exp.load.model_dump(),
        }

        payload_json = json.dumps(payload, ensure_ascii=False)

        script = f"""
import json
import os

payload = json.loads({payload_json!r})
geometry_file = payload["geometry_file"]
project_dir = payload["project_dir"]
axis = payload["axis"].lower()
load_info = payload["load"]

result = {{
    "script_version": "solve_stage_v6_material_fix",
    "status": "started",
    "geometry_file": geometry_file,
    "project_dir": project_dir,
    "messages": [],
    "faces": []
}}

model = None
analysis = None
mesh = None
fixed_support = None
displacement = None
total_def = None
eqv_stress = None
reaction_force = None
ns_fixed = None
ns_disp = None

def axis_value(face_rec, axis_name):
    if axis_name == "x":
        return face_rec["center_x"]
    elif axis_name == "y":
        return face_rec["center_y"]
    else:
        return face_rec["center_z"]

def make_geo_selection(ids_list):
    sel = ExtAPI.SelectionManager.CreateSelectionInfo(SelectionTypeEnum.GeometryEntities)
    sel.Ids = ids_list
    return sel

def create_named_selection_from_face(face_id, name):
    sel = make_geo_selection([face_id])
    ns = model.AddNamedSelection()
    ns.Name = name
    ns.Location = sel
    return ns

# 1) 文件检查
if not os.path.exists(geometry_file):
    result["status"] = "error"
    result["messages"].append("Geometry file not found: " + geometry_file)
else:
    result["messages"].append("Geometry file exists.")

# 2) 模型对象
if result["status"] != "error":
    try:
        model = ExtAPI.DataModel.Project.Model
        result["messages"].append("Got Mechanical model object.")
    except Exception as e:
        result["status"] = "error"
        result["messages"].append("Failed to get model: " + str(e))

# 3) 导入几何
if result["status"] != "error":
    try:
        geometry_import_group = model.GeometryImportGroup
        geometry_import = geometry_import_group.AddGeometryImport()
        fmt = Ansys.Mechanical.DataModel.Enums.GeometryImportPreference.Format.Automatic
        geometry_import.Import(geometry_file, fmt, None)
        result["messages"].append("Geometry import command executed.")
    except Exception as e:
        result["status"] = "error"
        result["messages"].append("Geometry import failed: " + str(e))

# 4) 刷新树
if result["status"] != "error":
    try:
        ExtAPI.DataModel.Tree.Refresh()
        result["messages"].append("Tree refreshed.")
    except Exception as e:
        result["messages"].append("Tree refresh warning: " + str(e))

# 5) 分析对象
if result["status"] != "error":
    try:
        analyses = model.Analyses
        result["analysis_count"] = analyses.Count
        result["messages"].append("Analysis count = " + str(analyses.Count))
    except Exception as e:
        result["messages"].append("Analysis access warning: " + str(e))

# 6) 获取或创建静力分析
if result["status"] != "error":
    try:
        if model.Analyses.Count == 0:
            analysis = model.AddStaticStructuralAnalysis()
            result["messages"].append("Static Structural analysis added.")
        else:
            analysis = model.Analyses[0]
            result["messages"].append("Using existing analysis.")
    except Exception as e:
        result["status"] = "error"
        result["messages"].append("Failed to create/get analysis: " + str(e))

# 7) 网格对象
if result["status"] != "error":
    try:
        mesh = model.Mesh
        result["messages"].append("Mesh object acquired.")
    except Exception as e:
        result["messages"].append("Mesh access warning: " + str(e))

# 8) 设置网格尺寸
if result["status"] != "error" and mesh is not None:
    try:
        elem_size = payload.get("element_size", None)
        if elem_size is not None:
            mesh.ElementSize = Quantity(str(elem_size) + " [m]")
            result["messages"].append("Element size set to " + str(elem_size) + " m")
    except Exception as e:
        result["messages"].append("Element size set warning: " + str(e))

# 9) 生成网格
if result["status"] != "error" and mesh is not None:
    result["messages"].append("About to call mesh.GenerateMesh()")
    try:
        mesh.GenerateMesh()
        result["messages"].append("Mesh generated successfully.")
    except Exception as e:
        result["status"] = "error"
        result["messages"].append("Mesh generation failed: " + str(e))

# 10) 面探测 + body 收集
face_records = []
body_ids = []
if result["status"] != "error":
    try:
        geo = ExtAPI.DataModel.GeoData
        result["messages"].append("GeoData acquired.")

        for assembly in geo.Assemblies:
            for part in assembly.Parts:
                for body in part.Bodies:
                    body_ids.append(body.Id)
                    for face in body.Faces:
                        try:
                            center = face.Centroid
                            area = face.Area
                            rec = {{
                                "body_id": body.Id,
                                "face_id": face.Id,
                                "center_x": float(center[0]),
                                "center_y": float(center[1]),
                                "center_z": float(center[2]),
                                "area": float(area)
                            }}
                            face_records.append(rec)
                        except Exception as e:
                            result["messages"].append("Face probe warning: " + str(e))

        result["body_ids"] = body_ids
        result["faces"] = face_records
        result["face_count"] = len(face_records)
        result["messages"].append("Detected face count = " + str(len(face_records)))
        result["messages"].append("Detected body count = " + str(len(body_ids)))

        if len(face_records) > 0:
            sorted_faces = sorted(face_records, key=lambda f: axis_value(f, axis))
            min_face = sorted_faces[0]
            max_face = sorted_faces[-1]
            result["min_face"] = min_face
            result["max_face"] = max_face
            result["messages"].append("Min/Max end faces detected along axis = " + axis)
        else:
            result["status"] = "error"
            result["messages"].append("No faces detected from GeoData.")
    except Exception as e:
        result["status"] = "error"
        result["messages"].append("Face probe failed: " + str(e))

# 11) 材料赋值（多路径尝试）
if result["status"] != "error":
    try:
        material_ok = False

        # 路径 A：MaterialAssignment -> Structural Steel
        try:
            if len(body_ids) > 0:
                body_sel = make_geo_selection(body_ids)
                mat_assign = model.Materials.AddMaterialAssignment()
                mat_assign.Location = body_sel
                mat_assign.Material = "Structural Steel"
                material_ok = True
                result["messages"].append("Material assignment applied with Structural Steel.")
        except Exception as e:
            result["messages"].append("Material assignment path A warning: " + str(e))

        # 路径 B：如果 A 失败，再尝试 Engineering Data 名称
        if not material_ok:
            try:
                if len(body_ids) > 0:
                    body_sel = make_geo_selection(body_ids)
                    mat_assign = model.Materials.AddMaterialAssignment()
                    mat_assign.Location = body_sel
                    mat_assign.Material = "Structural Steel NL"
                    material_ok = True
                    result["messages"].append("Material assignment applied with Structural Steel NL.")
            except Exception as e:
                result["messages"].append("Material assignment path B warning: " + str(e))

        result["material_assignment_ok"] = material_ok

    except Exception as e:
        result["messages"].append("Material assignment warning: " + str(e))

# 12) 创建 Named Selection
if result["status"] != "error":
    try:
        fixed_face_id = result["min_face"]["face_id"]
        disp_face_id = result["max_face"]["face_id"]

        result["fixed_face_id"] = fixed_face_id
        result["disp_face_id"] = disp_face_id

        ns_fixed = create_named_selection_from_face(fixed_face_id, "NS_FIXED_END")
        ns_disp = create_named_selection_from_face(disp_face_id, "NS_DISP_END")

        try:
            result["ns_fixed_ids"] = list(ns_fixed.Location.Ids)
        except Exception:
            result["ns_fixed_ids"] = []

        try:
            result["ns_disp_ids"] = list(ns_disp.Location.Ids)
        except Exception:
            result["ns_disp_ids"] = []

        result["messages"].append("Named selections created.")
    except Exception as e:
        result["status"] = "error"
        result["messages"].append("Named selection creation failed: " + str(e))

# 13) 施加边界条件和位移
if result["status"] != "error":
    try:
        analysis.Activate()

        fixed_support = analysis.AddFixedSupport()
        fixed_support.Location = ns_fixed
        result["messages"].append("Fixed Support scoped to NS_FIXED_END.")

        displacement = analysis.AddDisplacement()
        displacement.Location = ns_disp
        displacement.DefineBy = LoadDefineBy.Components
        result["messages"].append("Displacement object created and scoped to NS_DISP_END.")

        disp_mm = 0.0015
        result["requested_displacement_mm"] = disp_mm

        t0 = Quantity("0 [sec]")
        t1 = Quantity("1 [sec]")
        q0 = Quantity("0 [mm]")
        qd = Quantity(str(disp_mm) + " [mm]")

        if axis == "x":
            displacement.XComponent.Inputs[0].DiscreteValues = [t0, t1]
            displacement.XComponent.Output.DiscreteValues = [q0, qd]
            displacement.YComponent.Inputs[0].DiscreteValues = [t0, t1]
            displacement.YComponent.Output.DiscreteValues = [q0, q0]
            displacement.ZComponent.Inputs[0].DiscreteValues = [t0, t1]
            displacement.ZComponent.Output.DiscreteValues = [q0, q0]
            result["messages"].append("Displacement applied on X component with time points.")
        elif axis == "y":
            displacement.XComponent.Inputs[0].DiscreteValues = [t0, t1]
            displacement.XComponent.Output.DiscreteValues = [q0, q0]
            displacement.YComponent.Inputs[0].DiscreteValues = [t0, t1]
            displacement.YComponent.Output.DiscreteValues = [q0, qd]
            displacement.ZComponent.Inputs[0].DiscreteValues = [t0, t1]
            displacement.ZComponent.Output.DiscreteValues = [q0, q0]
            result["messages"].append("Displacement applied on Y component with time points.")
        else:
            displacement.XComponent.Inputs[0].DiscreteValues = [t0, t1]
            displacement.XComponent.Output.DiscreteValues = [q0, q0]
            displacement.YComponent.Inputs[0].DiscreteValues = [t0, t1]
            displacement.YComponent.Output.DiscreteValues = [q0, q0]
            displacement.ZComponent.Inputs[0].DiscreteValues = [t0, t1]
            displacement.ZComponent.Output.DiscreteValues = [q0, qd]
            result["messages"].append("Displacement applied on Z component with time points.")

    except Exception as e:
        result["status"] = "error"
        result["messages"].append("Boundary/load application failed: " + str(e))

# 14) 插入结果对象
if result["status"] != "error":
    try:
        solution = analysis.Solution
        solution.Activate()
        total_def = solution.AddTotalDeformation()
        eqv_stress = solution.AddEquivalentStress()
        reaction_force = solution.AddForceReaction()
        reaction_force.BoundaryConditionSelection = fixed_support
        result["messages"].append("Result objects inserted.")
    except Exception as e:
        result["status"] = "error"
        result["messages"].append("Result object insertion failed: " + str(e))

# 15) 求解
if result["status"] != "error":
    try:
        analysis.Solve(True)
        result["messages"].append("Analysis solved successfully.")
        result["status"] = "solve_stage_success"
    except Exception as e:
        result["status"] = "error"
        result["messages"].append("Solve failed: " + str(e))

# 16) 显式评估结果
if result["status"] == "solve_stage_success":
    try:
        total_def.EvaluateAllResults()
        eqv_stress.EvaluateAllResults()
        reaction_force.EvaluateAllResults()
        result["messages"].append("Result objects evaluated explicitly.")
    except Exception as e:
        result["messages"].append("Result evaluation warning: " + str(e))

# 17) 读取结果极值/反力
if result["status"] == "solve_stage_success":
    try:
        result["total_deformation_max"] = str(total_def.Maximum)
        result["equivalent_stress_max"] = str(eqv_stress.Maximum)

        try:
            result["reaction_force_x"] = str(reaction_force.XAxis)
        except Exception as e:
            result["messages"].append("Reaction force X extraction warning: " + str(e))

        try:
            result["reaction_force_y"] = str(reaction_force.YAxis)
        except Exception as e:
            result["messages"].append("Reaction force Y extraction warning: " + str(e))

        try:
            result["reaction_force_z"] = str(reaction_force.ZAxis)
        except Exception as e:
            result["messages"].append("Reaction force Z extraction warning: " + str(e))

        result["messages"].append("Result maxima extracted.")
    except Exception as e:
        result["messages"].append("Result extraction warning: " + str(e))

json.dumps(result)
"""
        return script

    def build_and_solve(self, exp: ExperimentData, project_dir: str, geometry_file: str) -> dict:
        project_dir = Path(project_dir)
        project_dir.mkdir(parents=True, exist_ok=True)

        geometry_path = Path(geometry_file)
        if not geometry_path.exists():
            raise FileNotFoundError(f"Geometry file not found: {geometry_file}")

        script = self._build_mechanical_script(exp, geometry_file, str(project_dir))

        debug_script_path = project_dir / "mechanical_debug_script.py"
        debug_script_path.write_text(script, encoding="utf-8")
        print(f"Saved Mechanical debug script to: {debug_script_path}")

        output = self.client.run_python_script(script)

        try:
            summary = json.loads(output)
        except Exception:
            summary = {
                "status": "unknown",
                "raw_output": output,
                "note": "Mechanical script returned non-JSON output.",
            }

        summary["project_dir"] = str(project_dir)
        summary["shape"] = exp.geometry.shape
        summary["debug_script"] = str(debug_script_path)
        return summary