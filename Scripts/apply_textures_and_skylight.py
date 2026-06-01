import json
import unreal

REPORT = r'C:\Projects\DW3Remake\Scripts\apply_textures_and_skylight_report.json'
mel = unreal.MaterialEditingLibrary
report = {'materials': [], 'skylight': None}

def set_diffuse(material_path, texture_path):
    mat = unreal.EditorAssetLibrary.load_asset(material_path)
    tex = unreal.EditorAssetLibrary.load_asset(texture_path)
    item = {'material': material_path, 'texture': texture_path, 'mat_exists': bool(mat), 'tex_exists': bool(tex)}
    if not mat or not tex:
        item['status'] = 'missing asset'
        report['materials'].append(item)
        return
    before = None
    try:
        before_obj = mel.get_material_instance_texture_parameter_value(mat, 'DiffuseColorMap')
        before = before_obj.get_path_name() if before_obj else None
    except Exception as e:
        item['before_error'] = str(e)
    try:
        ok = mel.set_material_instance_texture_parameter_value(mat, 'DiffuseColorMap', tex)
        mel.update_material_instance(mat)
        unreal.EditorAssetLibrary.save_loaded_asset(mat)
        after_obj = mel.get_material_instance_texture_parameter_value(mat, 'DiffuseColorMap')
        item.update({
            'parameter': 'DiffuseColorMap',
            'before': before,
            'after': after_obj.get_path_name() if after_obj else None,
            'set_return': bool(ok),
            'status': 'applied'
        })
    except Exception as e:
        item['status'] = 'error'
        item['error'] = str(e)
    report['materials'].append(item)

set_diffuse('/Game/DW3/Characters/Mameo/z008_body', '/Game/DW3/Characters/Mameo/z008_c00')
set_diffuse('/Game/DW3/Characters/Mameo/face_eyes', '/Game/DW3/Characters/Mameo/z008_f00')
set_diffuse('/Game/DW3/Characters/Mameo/face_mouth', '/Game/DW3/Characters/Mameo/z008_f00')
set_diffuse('/Game/DW3/Digimon/Rookies/Kotemon/body_0_b', '/Game/DW3/Digimon/Rookies/Kotemon/longshoushou_base')
set_diffuse('/Game/DW3/Digimon/Rookies/Kotemon/body_0_b_LOD2', '/Game/DW3/Digimon/Rookies/Kotemon/longshoushou_base')

level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
level_subsystem.load_level('/Game/DW3/Maps/DW3_CharacterTest')
actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
world = unreal.EditorLevelLibrary.get_editor_world()

skylight = None
for actor in actor_subsystem.get_all_level_actors():
    if actor.get_actor_label() == 'SkyLight_Test' or actor.get_class().get_name() == 'SkyLight':
        skylight = actor
        break
if skylight is None:
    skylight = unreal.EditorLevelLibrary.spawn_actor_from_class(unreal.SkyLight, unreal.Vector(0.0, 0.0, 300.0), unreal.Rotator(0.0, 0.0, 0.0))
    skylight.set_actor_label('SkyLight_Test')
else:
    skylight.set_actor_label('SkyLight_Test')

comp = skylight.get_component_by_class(unreal.SkyLightComponent)
if comp:
    comp.set_editor_property('intensity', 1.0)
    try:
        comp.set_editor_property('mobility', unreal.ComponentMobility.MOVABLE)
    except Exception:
        pass
    try:
        comp.recapture_sky()
    except Exception:
        pass
report['skylight'] = {
    'label': skylight.get_actor_label(),
    'location': [skylight.get_actor_location().x, skylight.get_actor_location().y, skylight.get_actor_location().z],
    'intensity': comp.get_editor_property('intensity') if comp else None,
}

unreal.EditorLoadingAndSavingUtils.save_current_level()
with open(REPORT, 'w') as f:
    json.dump(report, f, indent=2)
