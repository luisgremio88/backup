import unreal, json
report = {
 'shading_models': [x for x in dir(unreal.MaterialShadingModel) if x.startswith('MSM_')],
 'blend_modes': [x for x in dir(unreal.BlendMode) if x.startswith('BLEND_')],
}
with open(r'C:\Projects\DW3Remake\Scripts\material_enum_probe.json','w') as f: json.dump(report,f,indent=2)
