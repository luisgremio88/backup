import unreal, json
mel = unreal.MaterialEditingLibrary
methods = [m for m in dir(mel) if 'parameter' in m.lower() or 'material' in m.lower() or 'connect' in m.lower()]
mat = unreal.EditorAssetLibrary.load_asset('/Game/DW3/Characters/Mameo/z008_body')
report={'methods':methods, 'dir_mat':[m for m in dir(mat) if 'parameter' in m.lower() or 'parent' in m.lower() or 'texture' in m.lower()]}
with open(r'C:\Projects\DW3Remake\Scripts\material_api_report.json','w') as f:
    json.dump(report,f,indent=2)
