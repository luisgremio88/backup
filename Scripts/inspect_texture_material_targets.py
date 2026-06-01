import unreal, json
assets = [
 '/Game/DW3/Characters/Mameo/z008_body',
 '/Game/DW3/Characters/Mameo/z008_c00',
 '/Game/DW3/Characters/Mameo/z008_f00',
 '/Game/DW3/Characters/Mameo/z008_with_animations',
 '/Game/DW3/Digimon/Rookies/Kotemon/body_0_b',
 '/Game/DW3/Digimon/Rookies/Kotemon/body_0_b_LOD2',
 '/Game/DW3/Digimon/Rookies/Kotemon/longshoushou_base',
 '/Game/DW3/Digimon/Rookies/Kotemon/g139_m',
]
report=[]
for p in assets:
    a=unreal.EditorAssetLibrary.load_asset(p)
    item={'path':p,'exists':bool(a),'class':a.get_class().get_name() if a else None}
    if a and a.get_class().get_name() == 'SkeletalMesh':
        mats=[]
        for sm in a.get_editor_property('materials'):
            mat = sm.get_editor_property('material_interface')
            mats.append({'slot': str(sm.get_editor_property('material_slot_name')), 'material': mat.get_path_name() if mat else None})
        item['materials']=mats
    report.append(item)
with open(r'C:\Projects\DW3Remake\Scripts\texture_material_target_report.json','w') as f:
    json.dump(report,f,indent=2)
