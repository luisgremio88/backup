import json
import unreal

REPORT = r'C:\Projects\DW3Remake\Scripts\create_cel_outline_report.json'
MAT_DIR = '/Game/DW3/Materials'
report = {'materials': [], 'kotemon_slots': []}

asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
mel = unreal.MaterialEditingLibrary
unreal.EditorAssetLibrary.make_directory(MAT_DIR)

# Helpers

def create_or_load_material(name):
    path = MAT_DIR + '/' + name
    mat = unreal.EditorAssetLibrary.load_asset(path)
    created = False
    if mat is None:
        mat = asset_tools.create_asset(name, MAT_DIR, unreal.Material, unreal.MaterialFactoryNew())
        created = True
    return mat, created

# M_CelShading: TextureSample * 3 -> Floor -> / 3 -> BaseColor. Roughness/Metallic = 0.
cel, cel_created = create_or_load_material('M_CelShading')
tex = unreal.EditorAssetLibrary.load_asset('/Game/DW3/Digimon/Rookies/Kotemon/longshoushou_base')
mel.delete_all_material_expressions(cel)
try:
    cel.set_editor_property('shading_model', unreal.MaterialShadingModel.MSM_DEFAULT_LIT)
except Exception:
    pass
try:
    cel.set_editor_property('blend_mode', unreal.BlendMode.BLEND_OPAQUE)
except Exception:
    pass

sample = mel.create_material_expression(cel, unreal.MaterialExpressionTextureSampleParameter2D, -700, 0)
sample.set_editor_property('texture', tex)
try:
    sample.set_editor_property('parameter_name', 'BaseColorTexture')
except Exception:
    pass
steps_mul = mel.create_material_expression(cel, unreal.MaterialExpressionMultiply, -450, 0)
steps_const = mel.create_material_expression(cel, unreal.MaterialExpressionConstant, -650, 190)
steps_const.set_editor_property('r', 3.0)
floor = mel.create_material_expression(cel, unreal.MaterialExpressionFloor, -250, 0)
divide = mel.create_material_expression(cel, unreal.MaterialExpressionDivide, -50, 0)
div_const = mel.create_material_expression(cel, unreal.MaterialExpressionConstant, -250, 190)
div_const.set_editor_property('r', 3.0)
rough = mel.create_material_expression(cel, unreal.MaterialExpressionConstant, -50, 220)
rough.set_editor_property('r', 0.0)
metal = mel.create_material_expression(cel, unreal.MaterialExpressionConstant, -50, 320)
metal.set_editor_property('r', 0.0)

mel.connect_material_expressions(sample, 'RGB', steps_mul, 'A')
mel.connect_material_expressions(steps_const, '', steps_mul, 'B')
mel.connect_material_expressions(steps_mul, '', floor, '')
mel.connect_material_expressions(floor, '', divide, 'A')
mel.connect_material_expressions(div_const, '', divide, 'B')
mel.connect_material_property(divide, '', unreal.MaterialProperty.MP_BASE_COLOR)
mel.connect_material_property(rough, '', unreal.MaterialProperty.MP_ROUGHNESS)
mel.connect_material_property(metal, '', unreal.MaterialProperty.MP_METALLIC)
mel.layout_material_expressions(cel)
mel.recompile_material(cel)
unreal.EditorAssetLibrary.save_loaded_asset(cel)
report['materials'].append({'path': cel.get_path_name(), 'created': cel_created, 'logic': 'Floor(TextureRGB * 3) / 3 -> BaseColor; Roughness=0; Metallic=0'})

# M_Outline: Unlit, TwoSided, VertexNormalWS * 2 -> World Position Offset; black emissive/base.
outline, outline_created = create_or_load_material('M_Outline')
mel.delete_all_material_expressions(outline)
try:
    outline.set_editor_property('shading_model', unreal.MaterialShadingModel.MSM_UNLIT)
except Exception:
    pass
try:
    outline.set_editor_property('two_sided', True)
except Exception:
    pass
try:
    outline.set_editor_property('blend_mode', unreal.BlendMode.BLEND_OPAQUE)
except Exception:
    pass

black = mel.create_material_expression(outline, unreal.MaterialExpressionConstant3Vector, -260, -120)
black.set_editor_property('constant', unreal.LinearColor(0.0, 0.0, 0.0, 1.0))
normal = mel.create_material_expression(outline, unreal.MaterialExpressionVertexNormalWS, -480, 120)
scale = mel.create_material_expression(outline, unreal.MaterialExpressionConstant, -480, 280)
scale.set_editor_property('r', 2.0)
mult = mel.create_material_expression(outline, unreal.MaterialExpressionMultiply, -240, 140)
mel.connect_material_property(black, '', unreal.MaterialProperty.MP_BASE_COLOR)
mel.connect_material_property(black, '', unreal.MaterialProperty.MP_EMISSIVE_COLOR)
mel.connect_material_expressions(normal, '', mult, 'A')
mel.connect_material_expressions(scale, '', mult, 'B')
mel.connect_material_property(mult, '', unreal.MaterialProperty.MP_WORLD_POSITION_OFFSET)
mel.layout_material_expressions(outline)
mel.recompile_material(outline)
unreal.EditorAssetLibrary.save_loaded_asset(outline)
report['materials'].append({'path': outline.get_path_name(), 'created': outline_created, 'logic': 'Unlit black; TwoSided; VertexNormalWS * 2 -> WPO'})

# Apply only to Kotemon.
kotemon = unreal.EditorAssetLibrary.load_asset('/Game/DW3/Digimon/Rookies/Kotemon/g139_m')
mats = list(kotemon.get_editor_property('materials'))
# Slot 0 is primary mesh body, slot 1 already exists; use as outline material element.
for idx, slot in enumerate(mats):
    old = slot.get_editor_property('material_interface')
    if idx == 0:
        slot.set_editor_property('material_interface', cel)
        new = cel
    elif idx == 1:
        slot.set_editor_property('material_interface', outline)
        new = outline
    else:
        new = old
    report['kotemon_slots'].append({
        'index': idx,
        'slot': str(slot.get_editor_property('material_slot_name')),
        'old': old.get_path_name() if old else None,
        'new': new.get_path_name() if new else None,
    })
kotemon.set_editor_property('materials', mats)
unreal.EditorAssetLibrary.save_loaded_asset(kotemon)

level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
level_subsystem.load_level('/Game/DW3/Maps/DW3_CharacterTest')
unreal.EditorLoadingAndSavingUtils.save_current_level()
with open(REPORT, 'w') as f:
    json.dump(report, f, indent=2)
