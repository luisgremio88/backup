import configparser
import os
import sys

import unreal


PROJECT_ROOT = r"C:\Projects\DW3Remake"
DEFAULT_ENGINE = os.path.join(PROJECT_ROOT, "Config", "DefaultEngine.ini")

WBP_PATH = "/Game/DW3/UI/WBP_Intro"
GAME_MODE_PATH = "/Game/DW3/BP_DW3GameMode"
FLOW_CONTROLLER_PATH = "/Game/DW3/BP_GameFlowController"
LEVEL_PATH = "/Game/DW3/Maps/DW3_GameFlow"


def log(message):
    print(f"DW3_GAMEFLOW::{message}")
    unreal.log(f"DW3_GAMEFLOW::{message}")


def delete_asset_if_exists(asset_path):
    if unreal.EditorAssetLibrary.does_asset_exist(asset_path):
        unreal.EditorAssetLibrary.delete_asset(asset_path)


def set_factory_parent(factory, parent_class):
    for prop_name in ("parent_class", "ParentClass"):
        try:
            factory.set_editor_property(prop_name, parent_class)
            return
        except Exception:
            pass
    raise RuntimeError(f"Could not set parent class on {factory}")


def create_blueprint(asset_name, package_path, parent_class, widget=False):
    asset_path = f"{package_path}/{asset_name}"
    delete_asset_if_exists(asset_path)

    factory = unreal.WidgetBlueprintFactory() if widget else unreal.BlueprintFactory()
    set_factory_parent(factory, parent_class)

    asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
    asset = asset_tools.create_asset(asset_name, package_path, None, factory)
    if not asset:
        raise RuntimeError(f"Failed to create asset {asset_path}")

    unreal.EditorAssetLibrary.save_asset(asset_path, only_if_is_dirty=False)
    log(f"CREATED={asset_path}")
    return asset


def compile_blueprint(asset_path):
    bp = unreal.EditorAssetLibrary.load_asset(asset_path)
    if not bp:
        raise RuntimeError(f"Could not load Blueprint {asset_path}")

    unreal.BlueprintEditorLibrary.compile_blueprint(bp)
    unreal.EditorAssetLibrary.save_asset(asset_path, only_if_is_dirty=False)

    status = "UNKNOWN"
    try:
        status = str(bp.get_editor_property("status"))
    except Exception:
        pass
    log(f"COMPILED={asset_path};STATUS={status}")


def ensure_actor_in_level():
    level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    if not level_subsystem.load_level(LEVEL_PATH):
        raise RuntimeError(f"Could not load level {LEVEL_PATH}")

    actor_class = unreal.load_class(None, f"{FLOW_CONTROLLER_PATH}.{FLOW_CONTROLLER_PATH.rsplit('/', 1)[-1]}_C")
    if not actor_class:
        raise RuntimeError("Could not load BP_GameFlowController generated class")

    actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

    for actor in actor_subsystem.get_all_level_actors():
        if actor.get_class().get_path_name() == actor_class.get_path_name():
            actor_subsystem.destroy_actor(actor)

    actor = actor_subsystem.spawn_actor_from_class(actor_class, unreal.Vector(0.0, 0.0, 100.0))
    actor.set_actor_label("BP_GameFlowController")
    unreal.EditorLevelLibrary.save_current_level()
    log("PLACED_BP_GameFlowController=True")


def update_maps_and_modes_ini():
    text = ""
    if os.path.exists(DEFAULT_ENGINE):
        with open(DEFAULT_ENGINE, "r", encoding="utf-8") as handle:
            text = handle.read()

    section = "[/Script/EngineSettings.GameMapsSettings]"
    lines = text.splitlines()
    output = []
    in_section = False
    keys_to_skip = {
        "GameDefaultMap",
        "EditorStartupMap",
        "GlobalDefaultGameMode",
    }

    inserted = False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("[") and stripped.endswith("]"):
            if in_section and not inserted:
                output.extend(
                    [
                        "GameDefaultMap=/Game/DW3/Maps/DW3_GameFlow.DW3_GameFlow",
                        "EditorStartupMap=/Game/DW3/Maps/DW3_GameFlow.DW3_GameFlow",
                        "GlobalDefaultGameMode=/Game/DW3/BP_DW3GameMode.BP_DW3GameMode_C",
                    ]
                )
                inserted = True
            in_section = stripped == section

        if in_section and any(stripped.startswith(f"{key}=") for key in keys_to_skip):
            continue
        output.append(line)

    if not any(line.strip() == section for line in output):
        output.extend(
            [
                "",
                section,
                "GameDefaultMap=/Game/DW3/Maps/DW3_GameFlow.DW3_GameFlow",
                "EditorStartupMap=/Game/DW3/Maps/DW3_GameFlow.DW3_GameFlow",
                "GlobalDefaultGameMode=/Game/DW3/BP_DW3GameMode.BP_DW3GameMode_C",
            ]
        )
    elif in_section and not inserted:
        output.extend(
            [
                "GameDefaultMap=/Game/DW3/Maps/DW3_GameFlow.DW3_GameFlow",
                "EditorStartupMap=/Game/DW3/Maps/DW3_GameFlow.DW3_GameFlow",
                "GlobalDefaultGameMode=/Game/DW3/BP_DW3GameMode.BP_DW3GameMode_C",
            ]
        )

    with open(DEFAULT_ENGINE, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(output) + "\n")

    log("MAPS_AND_MODES_UPDATED=True")


def main():
    intro_parent = unreal.DW3IntroWidget.static_class()
    flow_parent = unreal.DW3GameFlowController.static_class()
    game_mode_parent = unreal.GameModeBase.static_class()

    create_blueprint("WBP_Intro", "/Game/DW3/UI", intro_parent, widget=True)
    create_blueprint("BP_DW3GameMode", "/Game/DW3", game_mode_parent, widget=False)
    create_blueprint("BP_GameFlowController", "/Game/DW3", flow_parent, widget=False)

    for asset_path in (WBP_PATH, GAME_MODE_PATH, FLOW_CONTROLLER_PATH):
        compile_blueprint(asset_path)

    ensure_actor_in_level()
    update_maps_and_modes_ini()

    unreal.EditorAssetLibrary.save_directory("/Game/DW3", recursive=True)
    log("DONE=True")


try:
    main()
except Exception as exc:
    log(f"ERROR={exc}")
    sys.exit(1)
