import json
import unreal

REPORT = r'C:\Projects\DW3Remake\Scripts\apply_cel_mameo_front_view_report.json'
MAT_DIR = '/Game/DW3/Materials'
level_path = '/Game/DW3/Maps/DW3_CharacterTest'
report = {'material_instances': [], 'mesh_slots': [], 'actors': {}}

asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
mel = unreal.MaterialEditingLibrary
parent_cel = unreal.EditorAssetLibrary.load_asset('/Game/DW3/Materials/M_CelShading')
outline = unreal.EditorAssetLibrary.load_asset('/Game/DW3/Materials/M_Outline')

def make_mi(name, texture_path):
    path = MAT_DIR + '/' + name
    mi = unreal.EditorAssetLibrary.load_asset(path)
    created = False
    if mi is None:
        factory = unreal.MaterialInstanceConstantFactoryNew()
        mi = asset_tools.create_asset(name, MAT_DIR, unreal.MaterialInstanceConstant, factory)
        created = True
    mi.set_editor_property('parent', parent_cel)
    tex = unreal.EditorAssetLibrary.load_asset(texture_path)
    mel.set_material_instance_texture_parameter_value(mi, 'BaseColorTexture', tex)
    mel.update_material_instance(mi)
    unreal.EditorAssetLibrary.save_loaded_asset(mi)
    report['material_instances'].append({'path': mi.get_path_name(), 'texture': tex.get_path_name() if tex else None, 'created': created})
    return mi

mi_egg = make_mi('MI_Mameo_Egg_CelShading', '/Game/DW3/Characters/Mameo/egg14')
mi_body = make_mi('MI_Mameo_Body_CelShading', '/Game/DW3/Characters/Mameo/z008_c00')
mi_face = make_mi('MI_Mameo_Face_CelShading', '/Game/DW3/Characters/Mameo/z008_f00')

mameo = unreal.EditorAssetLibrary.load_asset('/Game/DW3/Characters/Mameo/z008_with_animations')
slot_to_mat = {
    'egg14': mi_egg,
    'z008_body': mi_body,
    'face_eyes': mi_face,
    'face_mouth': mi_face,
}
mats = list(mameo.get_editor_property('materials'))
for idx, slot in enumerate(mats):
    slot_name = str(slot.get_editor_property('material_slot_name'))
    old = slot.get_editor_property('material_interface')
    if slot_name in slot_to_mat:
        slot.set_editor_property('material_interface', slot_to_mat[slot_name])
    new = slot.get_editor_property('material_interface')
    report['mesh_slots'].append({'mesh':'Mameo','index':idx,'slot':slot_name,'old': old.get_path_name() if old else None,'new': new.get_path_name() if new else None})
mameo.set_editor_property('materials', mats)
unreal.EditorAssetLibrary.save_loaded_asset(mameo)

# Keep Kotemon as requested from previous step: cel slot + outline slot.
kotemon = unreal.EditorAssetLibrary.load_asset('/Game/DW3/Digimon/Rookies/Kotemon/g139_m')
kmats = list(kotemon.get_editor_property('materials'))
for idx, slot in enumerate(kmats):
    old = slot.get_editor_property('material_interface')
    if idx == 0:
        slot.set_editor_property('material_interface', parent_cel)
    elif idx == 1:
        slot.set_editor_property('material_interface', outline)
    new = slot.get_editor_property('material_interface')
    report['mesh_slots'].append({'mesh':'Kotemon','index':idx,'slot':str(slot.get_editor_property('material_slot_name')),'old': old.get_path_name() if old else None,'new': new.get_path_name() if new else None})
kotemon.set_editor_property('materials', kmats)
unreal.EditorAssetLibrary.save_loaded_asset(kotemon)

level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
level_subsystem.load_level(level_path)
actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

for actor in actor_subsystem.get_all_level_actors():
    label = actor.get_actor_label()
    if label in ('SK_Mameo_Test', 'SK_Kotemon_Test'):
        actor.set_actor_rotation(unreal.Rotator(0.0, 180.0, 0.0), False)
        report['actors'][label] = {
            'location': [actor.get_actor_location().x, actor.get_actor_location().y, actor.get_actor_location().z],
            'rotation_pitch_yaw_roll': [actor.get_actor_rotation().pitch, actor.get_actor_rotation().yaw, actor.get_actor_rotation().roll]
        }
    elif label == 'Camera_CharacterTest':
        actor.set_actor_location(unreal.Vector(0.0, -400.0, 150.0), False, False)
        # Unreal cameras look down +X at zero rotation. Yaw 90 points it from Y=-400 toward the characters at Y=0.
        actor.set_actor_rotation(unreal.Rotator(0.0, 90.0, 0.0), False)
        report['actors'][label] = {
            'location': [actor.get_actor_location().x, actor.get_actor_location().y, actor.get_actor_location().z],
            'rotation_pitch_yaw_roll': [actor.get_actor_rotation().pitch, actor.get_actor_rotation().yaw, actor.get_actor_rotation().roll]
        }
    elif label == 'DirectionalLight_Test':
        actor.set_actor_rotation(unreal.Rotator(-45.0, 180.0, 0.0), False)
        comp = actor.get_component_by_class(unreal.DirectionalLightComponent)
        if comp:
            comp.set_editor_property('intensity', 10.0)
        report['actors'][label] = {
            'rotation_pitch_yaw_roll': [actor.get_actor_rotation().pitch, actor.get_actor_rotation().yaw, actor.get_actor_rotation().roll],
            'intensity': comp.get_editor_property('intensity') if comp else None
        }

unreal.EditorLoadingAndSavingUtils.save_current_level()
with open(REPORT, 'w') as f:
    json.dump(report, f, indent=2)
