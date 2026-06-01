import unreal, json
mat = unreal.EditorAssetLibrary.load_asset('/Game/DW3/Characters/Mameo/z008_body')
tex = unreal.EditorAssetLibrary.load_asset('/Game/DW3/Characters/Mameo/z008_c00')
mel = unreal.MaterialEditingLibrary
report = {}
for objpath,obj in [('mat',mat),('tex',tex)]:
    report[objpath]={'class':obj.get_class().get_name() if obj else None, 'path':obj.get_path_name() if obj else None}
try:
    parent = mat.get_editor_property('parent')
    report['parent'] = parent.get_path_name() if parent else None
except Exception as e: report['parent_error']=str(e)
try:
    names = mel.get_texture_parameter_names(mat)
    report['texture_parameter_names'] = [str(n) for n in names]
    vals=[]
    for n in names:
        try:
            val = mel.get_material_instance_texture_parameter_value(mat, n)
            vals.append({'name':str(n), 'value': val.get_path_name() if val else None})
        except Exception as e:
            vals.append({'name':str(n), 'error':str(e)})
    report['texture_parameter_values']=vals
except Exception as e: report['texture_parameter_error']=str(e)
try:
    raw = mat.get_editor_property('texture_parameter_values')
    report['raw_texture_params_count']=len(raw)
    report['raw_texture_params']=[str(x) for x in raw]
except Exception as e: report['raw_texture_error']=str(e)
with open(r'C:\Projects\DW3Remake\Scripts\mameo_material_report.json','w') as f:
    json.dump(report, f, indent=2)
