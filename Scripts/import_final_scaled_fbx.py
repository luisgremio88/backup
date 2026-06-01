import json
import unreal


ITEMS = [
    ("Kotemon", r"C:\Projects\DW3Remake\Intermediate\ScaledFBX_Final\Kotemon\g139_m.fbx", "/Game/DW3/Digimon/Rookies/Kotemon"),
    ("Monmon", r"C:\Projects\DW3Remake\Intermediate\ScaledFBX_Final\Monmon\1780006101_skin_prefab.fbx", "/Game/DW3/Digimon/Rookies/Monmon"),
    ("Patamon", r"C:\Projects\DW3Remake\Intermediate\ScaledFBX_Final\Patamon\chr096_With_Animations.fbx", "/Game/DW3/Digimon/Rookies/Patamon"),
    ("Agumon", r"C:\Projects\DW3Remake\Intermediate\ScaledFBX_Final\Agumon\chr050_With_Animations.fbx", "/Game/DW3/Digimon/Rookies/Agumon"),
    ("Guilmon", r"C:\Projects\DW3Remake\Intermediate\ScaledFBX_Final\Guilmon\g140_b.fbx", "/Game/DW3/Digimon/Rookies/Guilmon"),
    ("Renamon", r"C:\Projects\DW3Remake\Intermediate\ScaledFBX_Final\Renamon\chr391_with_animations.fbx", "/Game/DW3/Digimon/Rookies/Renamon"),
    ("Mameo", r"C:\Projects\DW3Remake\Intermediate\ScaledFBX_Final\Mameo\z008_with_animations.fbx", "/Game/DW3/Characters/Mameo"),
    ("Satoru", r"C:\Projects\DW3Remake\Intermediate\ScaledFBX_Final\Satoru\a4001_m_more_anims.fbx", "/Game/DW3/Characters/Satoru"),
]

REPORT = r"C:\Projects\DW3Remake\Scripts\final_scaled_import_report.json"


def make_options():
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
    results = []

    for label, source, dest in ITEMS:
        if library.does_directory_exist(dest):
            library.delete_directory(dest)
        library.make_directory(dest)
        task = unreal.AssetImportTask()
        task.set_editor_property("filename", source)
        task.set_editor_property("destination_path", dest)
        task.set_editor_property("automated", True)
        task.set_editor_property("save", True)
        task.set_editor_property("replace_existing", True)
        task.set_editor_property("options", make_options())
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
