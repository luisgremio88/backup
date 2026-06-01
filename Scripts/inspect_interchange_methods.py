import json
import unreal

targets = {}
for cls_name in ("InterchangeManager", "InterchangeEditorScriptLibrary", "AssetImportTask"):
    obj = getattr(unreal, cls_name)
    try:
        inst = obj()
    except Exception:
        try:
            inst = obj.get_interchange_manager_scripted()
        except Exception:
            inst = obj
    methods = []
    for name in dir(inst):
        if name.startswith("_"):
            continue
        if any(token in name.lower() for token in ("import", "pipeline", "source")):
            methods.append(name)
    targets[cls_name] = methods

with open(r"C:\Projects\DW3Remake\Scripts\interchange_methods.json", "w", encoding="utf-8") as handle:
    json.dump(targets, handle, indent=2)
