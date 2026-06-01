import json
import unreal

source = r"C:\Projects\DW3Remake\Intermediate\ScaledFBX\Kotemon\g139_m_scale100.fbx"
dest = "/Game/DW3/_ScaleTest/KotemonScaledFile"

library = unreal.EditorAssetLibrary
if library.does_directory_exist(dest):
    library.delete_directory(dest)
library.make_directory(dest)

options = unreal.FbxImportUI()
options.set_editor_property("import_mesh", True)
options.set_editor_property("import_materials", True)
options.set_editor_property("import_textures", True)
options.set_editor_property("import_as_skeletal", True)
options.set_editor_property("automated_import_should_detect_type", False)

task = unreal.AssetImportTask()
task.set_editor_property("filename", source)
task.set_editor_property("destination_path", dest)
task.set_editor_property("automated", True)
task.set_editor_property("save", True)
task.set_editor_property("replace_existing", True)
task.set_editor_property("options", options)
unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])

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
