import json
import unreal

REPORT = r'C:\Projects\DW3Remake\Scripts\fix_front_view_named_rotations_report.json'
level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
level_subsystem.load_level('/Game/DW3/Maps/DW3_CharacterTest')
actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
report = {}

for actor in actor_subsystem.get_all_level_actors():
    label = actor.get_actor_label()
    if label == 'SK_Mameo_Test':
        actor.set_actor_rotation(unreal.Rotator(pitch=0.0, yaw=180.0, roll=0.0), False)
        report[label] = {'loc':[actor.get_actor_location().x, actor.get_actor_location().y, actor.get_actor_location().z], 'rot':[actor.get_actor_rotation().pitch, actor.get_actor_rotation().yaw, actor.get_actor_rotation().roll]}
    elif label == 'SK_Kotemon_Test':
        actor.set_actor_location(unreal.Vector(150.0, 0.0, 0.0), False, False)
        actor.set_actor_rotation(unreal.Rotator(pitch=0.0, yaw=180.0, roll=0.0), False)
        report[label] = {'loc':[actor.get_actor_location().x, actor.get_actor_location().y, actor.get_actor_location().z], 'rot':[actor.get_actor_rotation().pitch, actor.get_actor_rotation().yaw, actor.get_actor_rotation().roll]}
    elif label == 'Camera_CharacterTest':
        actor.set_actor_location(unreal.Vector(0.0, -400.0, 150.0), False, False)
        # From Y=-400 toward Y=0 is yaw +90 in Unreal's X-forward coordinate system.
        actor.set_actor_rotation(unreal.Rotator(pitch=0.0, yaw=90.0, roll=0.0), False)
        report[label] = {'loc':[actor.get_actor_location().x, actor.get_actor_location().y, actor.get_actor_location().z], 'rot':[actor.get_actor_rotation().pitch, actor.get_actor_rotation().yaw, actor.get_actor_rotation().roll]}
    elif label == 'DirectionalLight_Test':
        actor.set_actor_rotation(unreal.Rotator(pitch=-45.0, yaw=180.0, roll=0.0), False)
        comp = actor.get_component_by_class(unreal.DirectionalLightComponent)
        if comp:
            comp.set_editor_property('intensity', 10.0)
        report[label] = {'rot':[actor.get_actor_rotation().pitch, actor.get_actor_rotation().yaw, actor.get_actor_rotation().roll], 'intensity': comp.get_editor_property('intensity') if comp else None}

unreal.EditorLoadingAndSavingUtils.save_current_level()
with open(REPORT, 'w') as f:
    json.dump(report, f, indent=2)
