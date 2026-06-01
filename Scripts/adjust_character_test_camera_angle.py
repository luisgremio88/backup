import json
import unreal

level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
level_subsystem.load_level('/Game/DW3/Maps/DW3_CharacterTest')
actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
report = {}
for actor in actor_subsystem.get_all_level_actors():
    if actor.get_actor_label() == 'Camera_CharacterTest':
        loc = unreal.Vector(-400.0, 0.0, 200.0)
        target = unreal.Vector(75.0, 180.0, 85.0)
        actor.set_actor_location(loc, False, False)
        actor.set_actor_rotation((target - loc).rotator(), False)
        report['camera'] = {
            'location': [actor.get_actor_location().x, actor.get_actor_location().y, actor.get_actor_location().z],
            'rotation': [actor.get_actor_rotation().roll, actor.get_actor_rotation().pitch, actor.get_actor_rotation().yaw]
        }
unreal.EditorLoadingAndSavingUtils.save_current_level()
with open(r'C:\Projects\DW3Remake\Scripts\character_test_camera_adjust_report.json','w') as f:
    json.dump(report, f, indent=2)
