def face_name_from_axis(axis: str, side: str) -> str:
    return f"{axis.lower()}_{side.lower()}"

def supported_faces_for_shape(shape: str, axis: str):
    axis = axis.lower()
    if shape == "block":
        return ["x_min", "x_max", "y_min", "y_max", "z_min", "z_max"]
    if shape in {"cylinder", "cone", "tube"}:
        return [f"{axis}_min", f"{axis}_max"]
    return []