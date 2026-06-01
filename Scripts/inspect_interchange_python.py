import json

import unreal


names = [name for name in dir(unreal) if "Interchange" in name or "Pipeline" in name]
interesting = {}
for name in names:
    obj = getattr(unreal, name)
    try:
        inst = obj()
    except Exception:
        continue
    props = []
    for prop in dir(inst):
        if prop.startswith("_"):
            continue
        if any(token in prop.lower() for token in ("scale", "offset", "mesh", "material", "texture", "skeletal", "import")):
            try:
                value = inst.get_editor_property(prop)
                props.append({"name": prop, "value": str(value)})
            except Exception:
                pass
    if props:
        interesting[name] = props

with open(r"C:\Projects\DW3Remake\Scripts\interchange_python_props.json", "w", encoding="utf-8") as handle:
    json.dump({"names": names, "interesting": interesting}, handle, indent=2)
