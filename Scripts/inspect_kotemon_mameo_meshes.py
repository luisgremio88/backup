import json

import unreal


ASSETS = {
    "Kotemon": "/Game/DW3/Digimon/Rookies/Kotemon/g139_m.g139_m",
    "Mameo": "/Game/DW3/Characters/Mameo/z008_with_animations.z008_with_animations",
}


def try_call(obj, names):
    for name in names:
        fn = getattr(obj, name, None)
        if callable(fn):
            try:
                return fn()
            except Exception:
                pass
    return None


def vector_dict(vec):
    if vec is None:
        return None
    return {
        "x": float(vec.x),
        "y": float(vec.y),
        "z": float(vec.z),
    }


def material_report(mesh):
    rows = []
    materials = []
    try:
        for skeletal_material in mesh.get_editor_property("materials"):
            materials.append(skeletal_material.get_editor_property("material_interface"))
    except Exception:
        try:
            materials = list(mesh.get_materials())
        except Exception:
            materials = []

    for index, material in enumerate(materials):
        row = {
            "slot": index,
            "material": material.get_path_name() if material else None,
            "class": material.get_class().get_name() if material else None,
            "texture_parameters": [],
        }
        if material:
            try:
                texture_values = unreal.MaterialEditingLibrary.get_texture_parameter_names(material)
                for param in texture_values:
                    tex = unreal.MaterialEditingLibrary.get_material_instance_texture_parameter_value(material, param)
                    row["texture_parameters"].append({
                        "parameter": str(param),
                        "texture": tex.get_path_name() if tex else None,
                    })
            except Exception:
                pass
        rows.append(row)
    return rows


def inspect(label, path):
    mesh = unreal.load_asset(path)
    if not mesh:
        return {"label": label, "path": path, "status": "missing"}

    bounds = try_call(mesh, ["get_bounds", "get_imported_bounds"])
    origin = None
    extent = None
    sphere_radius = None
    if bounds:
        origin = getattr(bounds, "origin", None)
        extent = getattr(bounds, "box_extent", None)
        sphere_radius = getattr(bounds, "sphere_radius", None)

    lod_info = None
    try:
        lod_info = len(mesh.get_editor_property("lod_info"))
    except Exception:
        lod_info = None

    result = {
        "label": label,
        "path": path,
        "status": "loaded",
        "class": mesh.get_class().get_name(),
        "lod_count": lod_info,
        "materials": material_report(mesh),
        "bounds": {
            "origin": vector_dict(origin),
            "box_extent": vector_dict(extent),
            "approx_size_uu": vector_dict(extent * 2.0 if extent else None),
            "sphere_radius": float(sphere_radius) if sphere_radius is not None else None,
        },
    }
    return result


def main():
    report = [inspect(label, path) for label, path in ASSETS.items()]
    out = r"C:\Projects\DW3Remake\Scripts\kotemon_mameo_mesh_report.json"
    with open(out, "w", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2)
    unreal.log("DW3 mesh report written to " + out)


main()
