import json
import unreal

REPORT = r'C:\Projects\DW3Remake\Scripts\adjust_cel_shading_report.json'
mel = unreal.MaterialEditingLibrary
mat = unreal.EditorAssetLibrary.load_asset('/Game/DW3/Materials/M_CelShading')
tex = unreal.EditorAssetLibrary.load_asset('/Game/DW3/Digimon/Rookies/Kotemon/longshoushou_base')
report = {'material': mat.get_path_name() if mat else None, 'texture': tex.get_path_name() if tex else None}

mel.delete_all_material_expressions(mat)
try:
    mat.set_editor_property('shading_model', unreal.MaterialShadingModel.MSM_DEFAULT_LIT)
    mat.set_editor_property('blend_mode', unreal.BlendMode.BLEND_OPAQUE)
    mat.set_editor_property('two_sided', False)
except Exception as e:
    report['property_warning'] = str(e)

sample = mel.create_material_expression(mat, unreal.MaterialExpressionTextureSampleParameter2D, -850, -120)
sample.set_editor_property('texture', tex)
try:
    sample.set_editor_property('parameter_name', 'BaseColorTexture')
except Exception:
    pass

half_const = mel.create_material_expression(mat, unreal.MaterialExpressionConstant, -850, 120)
half_const.set_editor_property('r', 0.5)
darken = mel.create_material_expression(mat, unreal.MaterialExpressionMultiply, -600, -40)

cam = mel.create_material_expression(mat, unreal.MaterialExpressionCameraVectorWS, -850, 300)
normal = mel.create_material_expression(mat, unreal.MaterialExpressionVertexNormalWS, -850, 450)
dot = mel.create_material_expression(mat, unreal.MaterialExpressionDotProduct, -590, 360)
sat = mel.create_material_expression(mat, unreal.MaterialExpressionSaturate, -390, 360)
lerp = mel.create_material_expression(mat, unreal.MaterialExpressionLinearInterpolate, -180, 0)
rough = mel.create_material_expression(mat, unreal.MaterialExpressionConstant, -180, 250)
rough.set_editor_property('r', 0.8)
metal = mel.create_material_expression(mat, unreal.MaterialExpressionConstant, -180, 340)
metal.set_editor_property('r', 0.0)

# A * 0.5
mel.connect_material_expressions(sample, 'RGB', darken, 'A')
mel.connect_material_expressions(half_const, '', darken, 'B')
# Dot(CameraVector, VertexNormalWS) -> Saturate
mel.connect_material_expressions(cam, '', dot, 'A')
mel.connect_material_expressions(normal, '', dot, 'B')
mel.connect_material_expressions(dot, '', sat, '')
# Lerp(A*0.5, A, B) -> BaseColor
mel.connect_material_expressions(darken, '', lerp, 'A')
mel.connect_material_expressions(sample, 'RGB', lerp, 'B')
mel.connect_material_expressions(sat, '', lerp, 'Alpha')
mel.connect_material_property(lerp, '', unreal.MaterialProperty.MP_BASE_COLOR)
mel.connect_material_property(rough, '', unreal.MaterialProperty.MP_ROUGHNESS)
mel.connect_material_property(metal, '', unreal.MaterialProperty.MP_METALLIC)

mel.layout_material_expressions(mat)
mel.recompile_material(mat)
unreal.EditorAssetLibrary.save_loaded_asset(mat)
report['logic'] = 'Lerp(TextureRGB * 0.5, TextureRGB, Saturate(Dot(CameraVectorWS, VertexNormalWS))) -> BaseColor; Roughness=0.8; Metallic=0'

level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
level_subsystem.load_level('/Game/DW3/Maps/DW3_CharacterTest')
unreal.EditorLoadingAndSavingUtils.save_current_level()
with open(REPORT, 'w') as f:
    json.dump(report, f, indent=2)
