import json
import unreal

mesh = unreal.load_asset("/Game/DW3/Digimon/Rookies/Kotemon/g139_m.g139_m")
subsystem = unreal.SkeletalMeshEditorSubsystem()
settings = subsystem.get_lod_build_settings(mesh, 0)
rows = []
for name in dir(settings):
    if name.startswith("_"):
        continue
    try:
        value = settings.get_editor_property(name)
        rows.append({"name": name, "value": str(value)})
    except Exception:
        pass

with open(r"C:\Projects\DW3Remake\Scripts\skeletal_build_settings.json", "w", encoding="utf-8") as handle:
    json.dump(rows, handle, indent=2)
