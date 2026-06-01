import json
import inspect
import unreal

out = {}
for name in dir(unreal.AutomationLibrary):
    if "screenshot" in name.lower() or "shot" in name.lower():
        fn = getattr(unreal.AutomationLibrary, name)
        try:
            sig = str(inspect.signature(fn))
        except Exception as exc:
            sig = "signature_error: " + str(exc)
        out[name] = {"doc": getattr(fn, "__doc__", None), "signature": sig}

with open(r"C:\Projects\DW3Remake\Scripts\screenshot_api.json", "w", encoding="utf-8") as handle:
    json.dump(out, handle, indent=2)
