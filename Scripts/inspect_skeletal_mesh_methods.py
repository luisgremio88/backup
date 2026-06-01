import json
import unreal

mesh = unreal.load_asset("/Game/DW3/Digimon/Rookies/Kotemon/g139_m.g139_m")
methods = []
props = []
for name in dir(mesh):
    if name.startswith("_"):
        continue
    if any(token in name.lower() for token in ("mesh", "vertex", "lod", "bounds", "scale", "import", "model", "description")):
        methods.append(name)
        try:
            props.append({"name": name, "value": str(mesh.get_editor_property(name))})
        except Exception:
            pass

with open(r"C:\Projects\DW3Remake\Scripts\skeletal_mesh_methods.json", "w", encoding="utf-8") as handle:
    json.dump({"methods": methods, "props": props}, handle, indent=2)
