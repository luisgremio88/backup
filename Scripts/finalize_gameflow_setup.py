import os
import sys

import unreal


PROJECT_ROOT = r"C:\Projects\DW3Remake"
DEFAULT_ENGINE = os.path.join(PROJECT_ROOT, "Config", "DefaultEngine.ini")
ASSETS = (
    "/Game/DW3/UI/WBP_Intro",
    "/Game/DW3/BP_DW3GameMode",
    "/Game/DW3/BP_GameFlowController",
)
LEVEL_PATH = "/Game/DW3/Maps/DW3_GameFlow"
FLOW_CONTROLLER_PATH = "/Game/DW3/BP_GameFlowController"


def log(message):
    print(f"DW3_FINALIZE::{message}")
    unreal.log(f"DW3_FINALIZE::{message}")


def compile_blueprint(asset_path):
    bp = unreal.EditorAssetLibrary.load_asset(asset_path)
    if not bp:
        raise RuntimeError(f"Missing asset {asset_path}")
    unreal.BlueprintEditorLibrary.compile_blueprint(bp)
    unreal.EditorAssetLibrary.save_asset(asset_path, only_if_is_dirty=False)
    log(f"COMPILED={asset_path}")


def ensure_actor_in_level():
    level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    if not level_subsystem.load_level(LEVEL_PATH):
        raise RuntimeError(f"Could not load {LEVEL_PATH}")

    actor_class = unreal.load_class(None, "/Game/DW3/BP_GameFlowController.BP_GameFlowController_C")
    if not actor_class:
        raise RuntimeError("Could not load BP_GameFlowController_C")

    actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    for actor in actor_subsystem.get_all_level_actors():
        if actor.get_class().get_path_name() == actor_class.get_path_name():
            actor_subsystem.destroy_actor(actor)

    actor = actor_subsystem.spawn_actor_from_class(actor_class, unreal.Vector(0.0, 0.0, 100.0))
    if not actor:
        raise RuntimeError("Could not spawn BP_GameFlowController")
    actor.set_actor_label("BP_GameFlowController")
    unreal.EditorLevelLibrary.save_current_level()
    log("PLACED_BP_GameFlowController=True")


def update_maps_and_modes_ini():
    text = ""
    if os.path.exists(DEFAULT_ENGINE):
        with open(DEFAULT_ENGINE, "r", encoding="utf-8") as handle:
            text = handle.read()

    section = "[/Script/EngineSettings.GameMapsSettings]"
    replacements = {
        "GameDefaultMap": "/Game/DW3/Maps/DW3_GameFlow.DW3_GameFlow",
        "EditorStartupMap": "/Game/DW3/Maps/DW3_GameFlow.DW3_GameFlow",
        "GlobalDefaultGameMode": "/Game/DW3/BP_DW3GameMode.BP_DW3GameMode_C",
    }

    lines = text.splitlines()
    output = []
    in_section = False
    section_found = False
    inserted = False

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("[") and stripped.endswith("]"):
            if in_section and not inserted:
                output.extend(f"{key}={value}" for key, value in replacements.items())
                inserted = True
            in_section = stripped == section
            section_found = section_found or in_section

        if in_section and any(stripped.startswith(f"{key}=") for key in replacements):
            continue
        output.append(line)

    if section_found and in_section and not inserted:
        output.extend(f"{key}={value}" for key, value in replacements.items())
    elif not section_found:
        output.extend(["", section])
        output.extend(f"{key}={value}" for key, value in replacements.items())

    with open(DEFAULT_ENGINE, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(output) + "\n")

    log("MAPS_AND_MODES_UPDATED=True")


def main():
    for asset in ASSETS:
        compile_blueprint(asset)
    ensure_actor_in_level()
    update_maps_and_modes_ini()
    unreal.EditorAssetLibrary.save_directory("/Game/DW3", recursive=True)
    log("DONE=True")


try:
    main()
except Exception as exc:
    log(f"ERROR={exc}")
    sys.exit(1)
