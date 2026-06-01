import json
import unreal

REPORT = r'C:\Projects\DW3Remake\Scripts\adjust_lighting_outline_report.json'
report = {'outline': {}, 'mameo_slots': [], 'lights': {}}
mel = unreal.MaterialEditingLibrary
outline = unreal.EditorAssetLibrary.load_asset('/Game/DW3/Materials/M_Outline')

# Rebuild/update M_Outline with thinner WPO: VertexNormalWS * 0.8
if outline:
    mel.delete_all_material_expressions(outline)
    try:
        outline.set_editor_property('shading_model', unreal.MaterialShadingModel.MSM_UNLIT)
        outline.set_editor_property('two_sided', True)
        outline.set_editor_property('blend_mode', unreal.BlendMode.BLEND_OPAQUE)
    except Exception as e:
        report['outline']['property_warning'] = str(e)

    black = mel.create_material_expression(outline, unreal.MaterialExpressionConstant3Vector, -260, -120)
    black.set_editor_property('constant', unreal.LinearColor(0.0, 0.0, 0.0, 1.0))
    normal = mel.create_material_expression(outline, unreal.MaterialExpressionVertexNormalWS, -480, 120)
    scale = mel.create_material_expression(outline, unreal.MaterialExpressionConstant, -480, 280)
    scale.set_editor_property('r', 0.8)
    mult = mel.create_material_expression(outline, unreal.MaterialExpressionMultiply, -240, 140)
    mel.connect_material_property(black, '', unreal.MaterialProperty.MP_BASE_COLOR)
    mel.connect_material_property(black, '', unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    mel.connect_material_expressions(normal, '', mult, 'A')
    mel.connect_material_expressions(scale, '', mult, 'B')
    mel.connect_material_property(mult, '', unreal.MaterialProperty.MP_WORLD_POSITION_OFFSET)
    mel.layout_material_expressions(outline)
    mel.recompile_material(outline)
    unreal.EditorAssetLibrary.save_loaded_asset(outline)
    report['outline'] = {'path': outline.get_path_name(), 'world_position_offset_scale': 0.8}

# Add M_Outline as an extra material slot on Mameo.
mameo = unreal.EditorAssetLibrary.load_asset('/Game/DW3/Characters/Mameo/z008_with_animations')
if mameo and outline:
    mats = list(mameo.get_editor_property('materials'))
    already = False
    for idx, slot in enumerate(mats):
        mat = slot.get_editor_property('material_interface')
        if mat and mat.get_path_name() == outline.get_path_name():
            already = True
    if not already:
        new_slot = unreal.SkeletalMaterial()
        new_slot.set_editor_property('material_interface', outline)
        new_slot.set_editor_property('material_slot_name', unreal.Name('Mameo_Outline'))
        try:
            new_slot.set_editor_property('imported_material_slot_name', unreal.Name('Mameo_Outline'))
        except Exception:
            pass
        mats.append(new_slot)
        mameo.set_editor_property('materials', mats)
        unreal.EditorAssetLibrary.save_loaded_asset(mameo)
    for idx, slot in enumerate(mameo.get_editor_property('materials')):
        mat = slot.get_editor_property('material_interface')
        report['mameo_slots'].append({
            'index': idx,
            'slot': str(slot.get_editor_property('material_slot_name')),
            'material': mat.get_path_name() if mat else None
        })

# Adjust level lighting.
level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
level_subsystem.load_level('/Game/DW3/Maps/DW3_CharacterTest')
actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for actor in actor_subsystem.get_all_level_actors():
    label = actor.get_actor_label()
    if label == 'DirectionalLight_Test' or actor.get_class().get_name() == 'DirectionalLight':
        actor.set_actor_label('DirectionalLight_Test')
        actor.set_actor_rotation(unreal.Rotator(pitch=-60.0, yaw=-45.0, roll=0.0), False)
        comp = actor.get_component_by_class(unreal.DirectionalLightComponent)
        if comp:
            comp.set_editor_property('intensity', 5.0)
            comp.set_editor_property('light_color', unreal.Color(255, 255, 255, 255))
            try:
                comp.set_editor_property('use_temperature', False)
            except Exception:
                pass
        report['lights']['DirectionalLight_Test'] = {
            'rotation': [actor.get_actor_rotation().pitch, actor.get_actor_rotation().yaw, actor.get_actor_rotation().roll],
            'intensity': comp.get_editor_property('intensity') if comp else None,
            'color': str(comp.get_editor_property('light_color')) if comp else None
        }
    elif label == 'SkyLight_Test' or actor.get_class().get_name() == 'SkyLight':
        actor.set_actor_label('SkyLight_Test')
        comp = actor.get_component_by_class(unreal.SkyLightComponent)
        if comp:
            comp.set_editor_property('intensity', 2.0)
            try:
                comp.set_editor_property('source_type', unreal.SkyLightSourceType.SLS_CAPTURED_SCENE)
                comp.recapture_sky()
            except Exception:
                pass
        report['lights']['SkyLight_Test'] = {
            'intensity': comp.get_editor_property('intensity') if comp else None,
            'source_type': str(comp.get_editor_property('source_type')) if comp else None
        }

unreal.EditorLoadingAndSavingUtils.save_current_level()
with open(REPORT, 'w') as f:
    json.dump(report, f, indent=2)
