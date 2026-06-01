import json
import unreal

dest = "/Game/DW3/_ScaleTest/KotemonScaledFile"
registry = unreal.AssetRegistryHelpers.get_asset_registry()
registry.scan_paths_synchronous([dest], True)
rows = []
for data in registry.get_assets_by_path(dest, recursive=True):
    cls = str(data.asset_class_path.asset_name)
    row = {"name": str(data.asset_name), "class": cls, "package": str(data.package_name)}
    if cls == "SkeletalMesh":
        mesh = data.get_asset()
        bounds = mesh.get_bounds()
        e = bounds.box_extent
        row["size_uu"] = {"x": float(e.x * 2), "y": float(e.y * 2), "z": float(e.z * 2)}
    rows.append(row)
with open(r"C:\Projects\DW3Remake\Scripts\kotemon_scaled_file_test.json", "w", encoding="utf-8") as handle:
    json.dump(rows, handle, indent=2)
