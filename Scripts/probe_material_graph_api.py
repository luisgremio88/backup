import unreal, json
classes = [c for c in dir(unreal) if 'MaterialExpression' in c and ('Poster' in c or 'Floor' in c or 'Texture' in c or 'Normal' in c or 'Multiply' in c or 'Divide' in c or 'Constant' in c)]
props = [p for p in dir(unreal.MaterialProperty) if p.startswith('MP_')]
with open(r'C:\Projects\DW3Remake\Scripts\material_graph_api_probe.json','w') as f:
    json.dump({'classes':classes, 'material_properties':props}, f, indent=2)
