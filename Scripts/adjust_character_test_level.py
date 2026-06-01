import json
import math
import unreal

REPORT = r'C:\Projects\DW3Remake\Scripts\character_test_adjust_report.json'
level_path = '/Game/DW3/Maps/DW3_CharacterTest'
level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
level_subsystem.load_level(level_path)
world = unreal.EditorLevelLibrary.get_editor_world()
actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

report = {
    'level': level_path,
    'lumen': {
        'r.DynamicGlobalIlluminationMethod': 'already 1 in DefaultEngine.ini',
        'r.ReflectionMethod': 'already 1 in DefaultEngine.ini'
    },
    'actors': {},
    'material': {}
}

# Keep/confirm Mameo material BaseColor texture parameter.
mat = unreal.EditorAssetLibrary.load_asset('/Game/DW3/Characters/Mameo/z008_body')
tex = unreal.EditorAssetLibrary.load_asset('/Game/DW3/Characters/Mameo/z008_c00')
if mat and tex:
    mel = unreal.MaterialEditingLibrary
    before = mel.get_material_instance_texture_parameter_value(mat, 'DiffuseColorMap')
    mel.set_material_instance_texture_parameter_value(mat, 'DiffuseColorMap', tex)
    mel.update_material_instance(mat)
    unreal.EditorAssetLibrary.save_loaded_asset(mat)
    after = mel.get_material_instance_texture_parameter_value(mat, 'DiffuseColorMap')
    report['material'] = {
        'material': mat.get_path_name(),
        'texture': tex.get_path_name(),
        'parameter': 'DiffuseColorMap',
        'before': before.get_path_name() if before else None,
        'after': after.get_path_name() if after else None,
        'status': 'BaseColor/Diffuse texture confirmed'
    }
else:
    report['material'] = {'status': 'missing material or texture', 'mat': bool(mat), 'tex': bool(tex)}

# Find actors by label and apply transforms.
for actor in actor_subsystem.get_all_level_actors():
    label = actor.get_actor_label()
    if label == 'SK_Kotemon_Test':
        actor.set_actor_location(unreal.Vector(150.0, 0.0, 0.0), False, False)
        actor.set_actor_scale3d(unreal.Vector(1.5, 1.5, 1.5))
        report['actors'][label] = {
            'location': [actor.get_actor_location().x, actor.get_actor_location().y, actor.get_actor_location().z],
            'scale': [actor.get_actor_scale3d().x, actor.get_actor_scale3d().y, actor.get_actor_scale3d().z]
        }
    elif label == 'Camera_CharacterTest':
        loc = unreal.Vector(-400.0, 0.0, 200.0)
        target = unreal.Vector(75.0, 0.0, 85.0)
        actor.set_actor_location(loc, False, False)
        actor.set_actor_rotation((target - loc).rotator(), False)
        report['actors'][label] = {
            'location': [actor.get_actor_location().x, actor.get_actor_location().y, actor.get_actor_location().z],
            'rotation': [actor.get_actor_rotation().roll, actor.get_actor_rotation().pitch, actor.get_actor_rotation().yaw]
        }
    elif label == 'DirectionalLight_Test':
        # Slight downward angle toward the characters.
        actor.set_actor_rotation(unreal.Rotator(-55.0, -25.0, 0.0), False)
        report['actors'][label] = {
            'location': [actor.get_actor_location().x, actor.get_actor_location().y, actor.get_actor_location().z],
            'rotation': [actor.get_actor_rotation().roll, actor.get_actor_rotation().pitch, actor.get_actor_rotation().yaw]
        }

unreal.EditorLoadingAndSavingUtils.save_current_level()
with open(REPORT, 'w') as f:
    json.dump(report, f, indent=2)
