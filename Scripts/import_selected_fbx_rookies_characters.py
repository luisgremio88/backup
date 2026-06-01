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


def make_fbx_options():
    options = unreal.FbxImportUI()
    options.set_editor_property("import_mesh", True)
    options.set_editor_property("import_materials", True)
    options.set_editor_property("import_textures", True)
    options.set_editor_property("import_as_skeletal", True)
    options.set_editor_property("automated_import_should_detect_type", False)

    skeletal_data = options.get_editor_property("skeletal_mesh_import_data")
    if skeletal_data:
        skeletal_data.set_editor_property("import_meshes_in_bone_hierarchy", True)
        skeletal_data.set_editor_property("convert_scene", True)
        skeletal_data.set_editor_property("convert_scene_unit", True)

    anim_data = options.get_editor_property("anim_sequence_import_data")
    if anim_data:
        anim_data.set_editor_property("convert_scene", True)
        anim_data.set_editor_property("convert_scene_unit", True)

    return options


def asset_class(asset_data):
    cls_path = str(asset_data.asset_class_path.asset_name)
    return cls_path or str(asset_data.asset_class)


def main():
    asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
    editor_asset_library = unreal.EditorAssetLibrary
    asset_registry = unreal.AssetRegistryHelpers.get_asset_registry()

    results = []
    report_path = r"C:\Projects\DW3Remake\Scripts\fbx_import_report.json"

    def write_report():
        with open(report_path, "w", encoding="utf-8") as handle:
            json.dump(results, handle, indent=2)

    for item in IMPORTS:
        source = item["source"]
        dest = item["dest"]
        editor_asset_library.make_directory(dest)

        if not os.path.exists(source):
            results.append({
                "label": item["label"],
                "source": source,
                "dest": dest,
                "status": "source_missing",
                "assets": [],
            })
            continue

        before = set(a.package_name for a in asset_registry.get_assets_by_path(dest, recursive=True))

        try:
            task = unreal.AssetImportTask()
            task.set_editor_property("filename", source)
            task.set_editor_property("destination_path", dest)
            task.set_editor_property("automated", True)
            task.set_editor_property("save", True)
            task.set_editor_property("replace_existing", True)
            task.set_editor_property("options", make_fbx_options())

            asset_tools.import_asset_tasks([task])
            asset_registry.scan_paths_synchronous([dest], True)

            after_assets = asset_registry.get_assets_by_path(dest, recursive=True)
            after = set(a.package_name for a in after_assets)
            imported = [a for a in after_assets if a.package_name in after - before or str(a.package_name) in task.imported_object_paths]
            if not imported:
                imported = after_assets

            results.append({
                "label": item["label"],
                "source": source,
                "dest": dest,
                "status": "imported",
                "assets": [
                    {
                        "name": str(a.asset_name),
                        "path": str(a.object_path),
                        "class": asset_class(a),
                    }
                    for a in sorted(imported, key=lambda data: str(data.object_path))
                ],
            })
        except Exception as exc:
            results.append({
                "label": item["label"],
                "source": source,
                "dest": dest,
                "status": "error",
                "error": str(exc),
                "assets": [],
            })
        write_report()

    unreal.log("DW3 FBX import report written to " + report_path)
    unreal.SystemLibrary.quit_editor()


main()
