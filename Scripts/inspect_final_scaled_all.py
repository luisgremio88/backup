import json
import unreal

PATHS = {
    "Kotemon": "/Game/DW3/Digimon/Rookies/Kotemon",
    "Monmon": "/Game/DW3/Digimon/Rookies/Monmon",
    "Patamon": "/Game/DW3/Digimon/Rookies/Patamon",
    "Agumon": "/Game/DW3/Digimon/Rookies/Agumon",
    "Guilmon": "/Game/DW3/Digimon/Rookies/Guilmon",
    "Renamon": "/Game/DW3/Digimon/Rookies/Renamon",
    "Mameo": "/Game/DW3/Characters/Mameo",
    "Satoru": "/Game/DW3/Characters/Satoru",
}

registry = unreal.AssetRegistryHelpers.get_asset_registry()
registry.scan_paths_synchronous(list(PATHS.values()), True)
report = []
for label, path in PATHS.items():
    meshes = []
    for data in registry.get_assets_by_path(path, recursive=True):
        cls = str(data.asset_class_path.asset_name)
        if cls == "SkeletalMesh":
            bounds = data.get_asset().get_bounds()
            e = bounds.box_extent
            meshes.append({
                "name": str(data.asset_name),
                "package": str(data.package_name),
                "size_uu": {"x": float(e.x * 2), "y": float(e.y * 2), "z": float(e.z * 2)},
            })
    report.append({"label": label, "path": path, "skeletal_meshes": meshes})

with open(r"C:\Projects\DW3Remake\Scripts\final_scaled_all_inspection.json", "w", encoding="utf-8") as handle:
    json.dump(report, handle, indent=2)
