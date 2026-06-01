import unreal, json
paths = [
 '/Game/DW3/Characters/Mameo/z008_c00',
 '/Game/DW3/Characters/Mameo/z008_body',
 '/Game/DW3/Characters/Mameo/z008_f00',
 '/Game/DW3/Characters/Mameo/z008_with_animations'
]
report=[]
for p in paths:
    a=unreal.EditorAssetLibrary.load_asset(p)
    report.append({'path':p,'exists':bool(a),'class':a.get_class().get_name() if a else None})
with open(r'C:\Projects\DW3Remake\Scripts\mameo_asset_classes.json','w') as f:
    json.dump(report, f, indent=2)
