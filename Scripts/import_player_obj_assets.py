import os
import sys

import unreal


SOURCE_DIR = r"C:\Projects\DW3Remake\Content\DW3\Characters\Player"
DEST_PATH = "/Game/DW3/Characters/Player"


def log(message):
    print(f"DW3_PLAYER_IMPORT::{message}")
    unreal.log(f"DW3_PLAYER_IMPORT::{message}")


def main():
    obj_files = sorted(
        os.path.join(SOURCE_DIR, name)
        for name in os.listdir(SOURCE_DIR)
        if name.lower().endswith(".obj")
    )
    log(f"SOURCE_OBJ_COUNT={len(obj_files)}")

    tasks = []
    for filename in obj_files:
        task = unreal.AssetImportTask()
        task.filename = filename
        task.destination_path = DEST_PATH
        task.automated = True
        task.save = True
        task.replace_existing = True
        tasks.append(task)

    if tasks:
        unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks(tasks)

    registry = unreal.AssetRegistryHelpers.get_asset_registry()
    registry.scan_paths_synchronous([DEST_PATH], True)
    unreal.EditorAssetLibrary.save_directory(DEST_PATH, recursive=True)
    assets = registry.get_assets_by_path(DEST_PATH, recursive=True)
    log(f"PLAYER_ASSET_COUNT={len(assets)}")
    for asset in assets:
        log(f"ASSET={asset.asset_name};CLASS={asset.asset_class_path.asset_name}")


try:
    main()
except Exception as exc:
    log(f"ERROR={exc}")
    sys.exit(1)
