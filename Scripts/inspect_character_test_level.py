import json
import unreal


level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
level_subsystem.load_level("/Game/DW3/Maps/DW3_CharacterTest")

actors = []
for actor in unreal.EditorLevelLibrary.get_all_level_actors():
    entry = {
        "label": actor.get_actor_label(),
        "class": actor.get_class().get_name(),
        "location": {
            "x": float(actor.get_actor_location().x),
            "y": float(actor.get_actor_location().y),
            "z": float(actor.get_actor_location().z),
        },
    }
    if actor.get_class().get_name() == "SkeletalMeshActor":
        mesh = actor.skeletal_mesh_component.skeletal_mesh
        entry["skeletal_mesh"] = mesh.get_path_name() if mesh else None
    if actor.get_class().get_name() == "StaticMeshActor":
        mesh = actor.static_mesh_component.static_mesh
        entry["static_mesh"] = mesh.get_path_name() if mesh else None
        entry["scale"] = {
            "x": float(actor.get_actor_scale3d().x),
            "y": float(actor.get_actor_scale3d().y),
            "z": float(actor.get_actor_scale3d().z),
        }
    actors.append(entry)

with open(r"C:\Projects\DW3Remake\Scripts\character_test_level_actors.json", "w", encoding="utf-8") as handle:
    json.dump(actors, handle, indent=2)
