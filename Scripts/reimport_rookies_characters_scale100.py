import json
import os

import unreal


IMPORTS = [
    {
        "label": "Kotemon",
        "source": r"C:\Projects\DW3Remake\Content\DW3\Digimon\Rookies\Mobile - Digimon New Century - Rookie Digimon - Kotemon\Kotemon\g139_m.fbx",
        "dest": "/Game/DW3/Digimon/Rookies/Kotemon",
    },
    {
        "label": "Monmon",
        "source": r"C:\Projects\DW3Remake\Content\DW3\Digimon\Rookies\Mobile - Digital Beast (Bootleg) - Rookie Digimon - Monmon\Monmon\1780006101_skin.prefab.fbx",
        "dest": "/Game/DW3/Digimon/Rookies/Monmon",
    },
    {
        "label": "Patamon",
        "source": r"C:\Projects\DW3Remake\Content\DW3\Digimon\Rookies\Mobile - Digimon Links - Rookie Digimon - Patamon _ Tsukaimon\Patamon Tsukaimon\chr096 With Animations.fbx",
        "dest": "/Game/DW3/Digimon/Rookies/Patamon",
    },
    {
        "label": "Agumon",
        "source": r"C:\Projects\DW3Remake\Content\DW3\Digimon\Rookies\Mobile - Digimon Links - Rookie Digimon - Agumon _ BlackAgumon\Agumon BlackAgumon\chr050 With Animations.fbx",
        "dest": "/Game/DW3/Digimon/Rookies/Agumon",
    },
    {
        "label": "Guilmon",
        "source": r"C:\Projects\DW3Remake\Content\DW3\Digimon\Rookies\Mobile - Digimon New Century - Rookie Digimon - Guilmon\Guilmon\g140_b.fbx",
        "dest": "/Game/DW3/Digimon/Rookies/Guilmon",
    },
    {
        "label": "Renamon",
        "source": r"C:\Projects\DW3Remake\Content\DW3\Digimon\Rookies\Mobile - Digimon Links - Rookie Digimon - Renamon\Renamon\chr391 with animations.fbx",
        "dest": "/Game/DW3/Digimon/Rookies/Renamon",
    },
    {
        "label": "Mameo",
        "source": r"C:\Projects\DW3Remake\Content\DW3\Characters\PlayStation Vita - Digimon World_ Next Order - Characters - Mameo\Mameo\z008 with animations.fbx",
        "dest": "/Game/DW3/Characters/Mameo",
    },
    {
        "label": "Satoru",
        "source": r"C:\Projects\DW3Remake\Content\DW3\Characters\Mobile - Digimon New Century - Characters - Satoru Sakamoto\Satoru Sakamoto\a4001_m more anims.fbx",
        "dest": "/Game/DW3/Characters/Satoru",
    },
]


REPORT_PATH = r"C:\Projects\DW3Remake\Scripts\scale100_reimport_report.json"


def make_options():
    options = unreal.FbxImportUI()
    options.set_editor_property("import_mesh", True)
    options.set_editor_property("import_materials", True)
    options.set_editor_property("import_textures", True)
    options.set_editor_property("import_as_skeletal", True)
    options.set_editor_property("automated_import_should_detect_type", False)

    for prop_name in ("skeletal_mesh_import_data", "anim_sequence_import_data"):
        try:
            data = options.get_editor_property(prop_name)
        except Exception:
            data = None
        if not data:
            continue
        for scale_prop in ("import_uniform_scale", "import_uniform_scale"):
            try:
                data.set_editor_property(scale_prop, 100.0)
                break
            except Exception:
                pass
        for bool_prop in ("convert_scene", "convert_scene_unit"):
            try:
                data.set_editor_property(bool_prop, True)
            except Exception:
                pass
        try:
            data.set_editor_property("import_meshes_in_bone_hierarchy", True)
        except Exception:
            pass

    return options


def class_name(asset_data):
    return str(asset_data.asset_class_path.asset_name)


def bounds_size(mesh):
    bounds = None
    for method_name in ("get_bounds", "get_imported_bounds"):
        method = getattr(mesh, method_name, None)
        if callable(method):
            try:
                bounds = method()
                break
            except Exception:
                pass
    if not bounds:
        return None
    extent = getattr(bounds, "box_extent", None)
    if not extent:
        return None
    return {
        "x": float(extent.x * 2.0),
        "y": float(extent.y * 2.0),
        "z": float(extent.z * 2.0),
    }


def inspect_dest(registry, dest):
    registry.scan_paths_synchronous([dest], True)
    assets = registry.get_assets_by_path(dest, recursive=True)
    rows = []
    for asset_data in sorted(assets, key=lambda item: str(item.package_name)):
        cls = class_name(asset_data)
        row = {
            "name": str(asset_data.asset_name),
            "package": str(asset_data.package_name),
            "class": cls,
        }
        if cls == "SkeletalMesh":
            mesh = asset_data.get_asset()
            row["size_uu"] = bounds_size(mesh)
        rows.append(row)
    return rows


def write_report(results):
    with open(REPORT_PATH, "w", encoding="utf-8") as handle:
        json.dump(results, handle, indent=2)


def main():
    asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
    library = unreal.EditorAssetLibrary
    registry = unreal.AssetRegistryHelpers.get_asset_registry()
    results = []

    for item in IMPORTS:
        label = item["label"]
        source = item["source"]
        dest = item["dest"]

        if not os.path.exists(source):
            results.append({"label": label, "status": "source_missing", "source": source, "dest": dest, "assets": []})
            write_report(results)
            continue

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
            asset_tools.import_asset_tasks([task])
            registry.scan_paths_synchronous([dest], True)
            results.append({
                "label": label,
                "status": "imported",
                "source": source,
                "dest": dest,
                "assets": inspect_dest(registry, dest),
            })
        except Exception as exc:
            results.append({
                "label": label,
                "status": "error",
                "error": str(exc),
                "source": source,
                "dest": dest,
                "assets": inspect_dest(registry, dest),
            })
        write_report(results)

    unreal.log("DW3 scale 100 reimport report written to " + REPORT_PATH)
    try:
        unreal.SystemLibrary.quit_editor()
    except Exception:
        pass


main()
