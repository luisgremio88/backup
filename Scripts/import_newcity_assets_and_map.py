import os
import sys

import unreal


PROJECT_ROOT = r"C:\Projects\DW3Remake"
MESH_SOURCE_DIR = os.path.join(
    PROJECT_ROOT, "Content", "DW3", "NewCentury", "Newcity", "Meshes"
)
TEXTURE_SOURCE_DIR = os.path.join(
    PROJECT_ROOT, "Content", "DW3", "NewCentury", "Newcity", "Textures"
)
MESH_DEST = "/Game/DW3/NewCentury/Newcity/Meshes"
TEXTURE_DEST = "/Game/DW3/NewCentury/Newcity/Textures"
LEVEL_PATH = "/Game/DW3/Maps/DW3_GameFlow"


def log(message):
    print(f"DW3_IMPORT::{message}")
    unreal.log(f"DW3_IMPORT::{message}")


def files_with_ext(path, ext):
    if not os.path.isdir(path):
        return []
    return sorted(
        os.path.join(path, name)
        for name in os.listdir(path)
        if name.lower().endswith(ext.lower())
    )


def import_files(files, destination_path):
    if not files:
        return

    tasks = []
    for filename in files:
        task = unreal.AssetImportTask()
        task.filename = filename
        task.destination_path = destination_path
        task.automated = True
        task.save = True
        task.replace_existing = True
        tasks.append(task)

    unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks(tasks)


def ensure_level():
    level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    if unreal.EditorAssetLibrary.does_asset_exist(LEVEL_PATH):
        level_subsystem.load_level(LEVEL_PATH)
        unreal.EditorLevelLibrary.save_current_level()
        log(f"LEVEL_EXISTS={LEVEL_PATH}")
        return

    if not level_subsystem.new_level(LEVEL_PATH):
        raise RuntimeError(f"Failed to create level: {LEVEL_PATH}")

    unreal.EditorLevelLibrary.save_current_level()
    log(f"LEVEL_CREATED={LEVEL_PATH}")


def count_assets(path):
    registry = unreal.AssetRegistryHelpers.get_asset_registry()
    assets = registry.get_assets_by_path(path, recursive=True)
    return len(assets)


def main():
    mesh_files = files_with_ext(MESH_SOURCE_DIR, ".obj")
    texture_files = files_with_ext(TEXTURE_SOURCE_DIR, ".png")

    log(f"SOURCE_OBJ_COUNT={len(mesh_files)}")
    log(f"SOURCE_PNG_COUNT={len(texture_files)}")

    import_files(mesh_files, MESH_DEST)
    import_files(texture_files, TEXTURE_DEST)
    ensure_level()

    unreal.AssetRegistryHelpers.get_asset_registry().scan_paths_synchronous(
        ["/Game/DW3/NewCentury/Newcity", "/Game/DW3/Maps"], True
    )
    unreal.EditorAssetLibrary.save_directory("/Game/DW3", recursive=True)

    log(f"NEWCITY_ASSET_COUNT={count_assets('/Game/DW3/NewCentury/Newcity')}")
    log(f"NEWCITY_MESH_ASSET_COUNT={count_assets(MESH_DEST)}")
    log(f"NEWCITY_TEXTURE_ASSET_COUNT={count_assets(TEXTURE_DEST)}")
    log(f"MAP_EXISTS={unreal.EditorAssetLibrary.does_asset_exist(LEVEL_PATH)}")


try:
    main()
except Exception as exc:
    log(f"ERROR={exc}")
    sys.exit(1)
