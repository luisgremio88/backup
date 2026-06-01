import json
import unreal

REPORT = r'C:\Projects\DW3Remake\Scripts\create_direct_texture_materials_report.json'
asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
mel = unreal.MaterialEditingLibrary
report = {'materials': [], 'mesh_assignments': []}

def create_or_update_material(package_path, name, texture_path):
    mat_path = package_path + '/' + name
    tex = unreal.EditorAssetLibrary.load_asset(texture_path)
    mat = unreal.EditorAssetLibrary.load_asset(mat_path)
    created = False
    if mat is None:
        mat = asset_tools.create_asset(name, package_path, unreal.Material, unreal.MaterialFactoryNew())
        created = True
    # Rebuild a simple graph: TextureSample RGB -> Base Color.
    mel.delete_all_material_expressions(mat)
    sample = mel.create_material_expression(mat, unreal.MaterialExpressionTextureSample, -400, 0)
    sample.set_editor_property('texture', tex)
    mel.connect_material_property(sample, 'RGB', unreal.MaterialProperty.MP_BASE_COLOR)
    try:
        mat.set_editor_property('two_sided', True)
    except Exception:
        pass
    mel.layout_material_expressions(mat)
    mel.recompile_material(mat)
    unreal.EditorAssetLibrary.save_loaded_asset(mat)
    report['materials'].append({'path': mat.get_path_name(), 'texture': tex.get_path_name() if tex else None, 'created': created})
    return mat

m_mameo_body = create_or_update_material('/Game/DW3/Characters/Mameo', 'M_z008_body_BaseColor', '/Game/DW3/Characters/Mameo/z008_c00')
m_mameo_face = create_or_update_material('/Game/DW3/Characters/Mameo', 'M_z008_face_BaseColor', '/Game/DW3/Characters/Mameo/z008_f00')
m_kotemon = create_or_update_material('/Game/DW3/Digimon/Rookies/Kotemon', 'M_g139_body_BaseColor', '/Game/DW3/Digimon/Rookies/Kotemon/longshoushou_base')

mameo = unreal.EditorAssetLibrary.load_asset('/Game/DW3/Characters/Mameo/z008_with_animations')
kotemon = unreal.EditorAssetLibrary.load_asset('/Game/DW3/Digimon/Rookies/Kotemon/g139_m')

def assign_by_slot(mesh, assignments):
    mats = mesh.get_editor_property('materials')
    for idx, slot in enumerate(mats):
        slot_name = str(slot.get_editor_property('material_slot_name'))
        if slot_name in assignments:
            mesh.set_material(idx, assignments[slot_name])
            report['mesh_assignments'].append({'mesh': mesh.get_path_name(), 'slot': slot_name, 'index': idx, 'material': assignments[slot_name].get_path_name()})
    unreal.EditorAssetLibrary.save_loaded_asset(mesh)

assign_by_slot(mameo, {
    'z008_body': m_mameo_body,
    'face_eyes': m_mameo_face,
    'face_mouth': m_mameo_face,
})
assign_by_slot(kotemon, {
    'body_0_b': m_kotemon,
    'body_0_b_LOD2': m_kotemon,
})

# Ensure map still has the skylight at intensity 1.0.
level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
level_subsystem.load_level('/Game/DW3/Maps/DW3_CharacterTest')
actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
skylight = None
for actor in actor_subsystem.get_all_level_actors():
    if actor.get_actor_label() == 'SkyLight_Test' or actor.get_class().get_name() == 'SkyLight':
        skylight = actor
        break
if skylight is None:
    skylight = unreal.EditorLevelLibrary.spawn_actor_from_class(unreal.SkyLight, unreal.Vector(0,0,300), unreal.Rotator(0,0,0))
skylight.set_actor_label('SkyLight_Test')
comp = skylight.get_component_by_class(unreal.SkyLightComponent)
if comp:
    comp.set_editor_property('intensity', 1.0)
try:
    skylight.set_is_temporarily_hidden_in_editor(True)
except Exception:
    pass
unreal.EditorLoadingAndSavingUtils.save_current_level()
with open(REPORT, 'w') as f:
    json.dump(report, f, indent=2)
