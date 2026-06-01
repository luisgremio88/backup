import json
import unreal

out = {}
for name in dir(unreal):
    if "SkeletalMesh" in name and any(token in name for token in ("Subsystem", "Library", "Build", "Reduction")):
        obj = getattr(unreal, name)
        try:
            inst = unreal.get_editor_subsystem(obj)
        except Exception:
            try:
                inst = obj()
            except Exception:
                inst = obj
        methods = []
        props = []
        for item in dir(inst):
            if item.startswith("_"):
                continue
            if any(token in item.lower() for token in ("lod", "build", "scale", "mesh", "import")):
                methods.append(item)
        out[name] = methods

with open(r"C:\Projects\DW3Remake\Scripts\skeletal_mesh_tools.json", "w", encoding="utf-8") as handle:
    json.dump(out, handle, indent=2)
