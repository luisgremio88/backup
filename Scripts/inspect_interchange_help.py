import json
import inspect
import unreal

manager = unreal.InterchangeManager.get_interchange_manager_scripted()
data = {}
for name in ("import_asset", "scripted_import_asset_async", "reimport_asset", "scripted_reimport_asset_async"):
    fn = getattr(manager, name)
    try:
        sig = str(inspect.signature(fn))
    except Exception as exc:
        sig = "signature_error: " + str(exc)
    data[name] = {
        "signature": sig,
        "doc": getattr(fn, "__doc__", None),
    }

with open(r"C:\Projects\DW3Remake\Scripts\interchange_help.json", "w", encoding="utf-8") as handle:
    json.dump(data, handle, indent=2)
