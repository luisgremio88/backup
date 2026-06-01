import json
import unreal


def bounds_size(mesh):
    bounds = mesh.get_bounds()
    extent = bounds.box_extent
    return {"x": float(extent.x * 2), "y": float(extent.y * 2), "z": float(extent.z * 2)}


source_path = r"C:\Projects\DW3Remake\Content\DW3\Digimon\Rookies\Mobile - Digimon New Century - Rookie Digimon - Kotemon\Kotemon\g139_m.fbx"
dest = "/Game/DW3/_ScaleTest/Kotemon"

library = unreal.EditorAssetLibrary
if library.does_directory_exist(dest):
    library.delete_directory(dest)
library.make_directory(dest)

params = unreal.ImportAssetParameters()
params.set_editor_property("is_automated", True)
params.set_editor_property("replace_existing", True)
params.set_editor_property("override_pipelines", [unreal.SoftObjectPath("/Game/DW3/_ImportPipelines/DW3_Scale100AssetsPipeline.DW3_Scale100AssetsPipeline")])

manager = unreal.InterchangeManager.get_interchange_manager_scripted()
source = manager.create_source_data(source_path)
objects = manager.import_asset(dest, source, params)

registry = unreal.AssetRegistryHelpers.get_asset_registry()
registry.scan_paths_synchronous([dest], True)
rows = []
for data in registry.get_assets_by_path(dest, recursive=True):
    cls = str(data.asset_class_path.asset_name)
    row = {"name": str(data.asset_name), "class": cls, "package": str(data.package_name)}
    if cls == "SkeletalMesh":
        row["size_uu"] = bounds_size(data.get_asset())
    rows.append(row)

with open(r"C:\Projects\DW3Remake\Scripts\kotemon_interchange_scale_test.json", "w", encoding="utf-8") as handle:
    json.dump(rows, handle, indent=2)
