import json
import os

import unreal


ITEMS = [
    ("Kotemon", r"C:\Projects\DW3Remake\Intermediate\ScaledFBX_Roundtrip1\Kotemon\g139_m.fbx"),
    ("Monmon", r"C:\Projects\DW3Remake\Intermediate\ScaledFBX_Roundtrip1\Monmon\1780006101_skin_prefab.fbx"),
    ("Patamon", r"C:\Projects\DW3Remake\Intermediate\ScaledFBX_Roundtrip1\Patamon\chr096_With_Animations.fbx"),
    ("Agumon", r"C:\Projects\DW3Remake\Intermediate\ScaledFBX_Roundtrip1\Agumon\chr050_With_Animations.fbx"),
    ("Guilmon", r"C:\Projects\DW3Remake\Intermediate\ScaledFBX_Roundtrip1\Guilmon\g140_b.fbx"),
    ("Renamon", r"C:\Projects\DW3Remake\Intermediate\ScaledFBX_Roundtrip1\Renamon\chr391_with_animations.fbx"),
    ("Mameo", r"C:\Projects\DW3Remake\Intermediate\ScaledFBX_Roundtrip1\Mameo\z008_with_animations.fbx"),
    ("Satoru", r"C:\Projects\DW3Remake\Intermediate\ScaledFBX_Roundtrip1\Satoru\a4001_m_more_anims.fbx"),
]

ROOT = "/Game/DW3/_ScaleTest/BatchRoundtrip1"
REPORT = r"C:\Projects\DW3Remake\Scripts\roundtrip1_measure_report.json"


def options():
    ui = unreal.FbxImportUI()
    ui.set_editor_property("import_mesh", True)
    ui.set_editor_property("import_materials", True)
    ui.set_editor_property("import_textures", True)
    ui.set_editor_property("import_as_skeletal", True)
    ui.set_editor_property("automated_import_should_detect_type", False)
    return ui


def measure(dest):
    registry = unreal.AssetRegistryHelpers.get_asset_registry()
    registry.scan_paths_synchronous([dest], True)
    rows = []
    for data in registry.get_assets_by_path(dest, recursive=True):
        cls = str(data.asset_class_path.asset_name)
        row = {"name": str(data.asset_name), "class": cls, "package": str(data.package_name)}
        if cls == "SkeletalMesh":
            bounds = data.get_asset().get_bounds()
            e = bounds.box_extent
            row["size_uu"] = {"x": float(e.x * 2), "y": float(e.y * 2), "z": float(e.z * 2)}
        rows.append(row)
    return rows


def write(results):
    with open(REPORT, "w", encoding="utf-8") as handle:
        json.dump(results, handle, indent=2)


def main():
    library = unreal.EditorAssetLibrary
    tools = unreal.AssetToolsHelpers.get_asset_tools()
    if library.does_directory_exist(ROOT):
        library.delete_directory(ROOT)
    library.make_directory(ROOT)

    results = []
    for label, source in ITEMS:
        dest = ROOT + "/" + label
        library.make_directory(dest)
        task = unreal.AssetImportTask()
        task.set_editor_property("filename", source)
        task.set_editor_property("destination_path", dest)
        task.set_editor_property("automated", True)
        task.set_editor_property("save", True)
        task.set_editor_property("replace_existing", True)
        task.set_editor_property("options", options())
        try:
            tools.import_asset_tasks([task])
            results.append({"label": label, "status": "imported", "dest": dest, "assets": measure(dest)})
        except Exception as exc:
            results.append({"label": label, "status": "error", "error": str(exc), "dest": dest, "assets": measure(dest)})
        write(results)

    try:
        unreal.SystemLibrary.quit_editor()
    except Exception:
        pass


main()
