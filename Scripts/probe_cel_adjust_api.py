import unreal, json
classes = [c for c in dir(unreal) if 'MaterialExpression' in c and any(k in c for k in ['Dot', 'Saturate', 'Clamp', 'LinearInterpolate', 'Lerp', 'Camera', 'Vector'])]
with open(r'C:\Projects\DW3Remake\Scripts\cel_adjust_api_probe.json','w') as f:
    json.dump({'classes':classes}, f, indent=2)
