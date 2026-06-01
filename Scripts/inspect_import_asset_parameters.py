import json
import unreal

names = [name for name in dir(unreal) if "ImportAssetParameters" in name or name == "ImportAssetParameters"]
out = {"names": names, "props": {}}
for name in names:
    cls = getattr(unreal, name)
    try:
        inst = cls()
    except Exception as exc:
        out["props"][name] = {"error": str(exc)}
        continue
    props = []
    for prop in dir(inst):
        if prop.startswith("_"):
            continue
        try:
            value = inst.get_editor_property(prop)
            props.append({"name": prop, "value": str(value)})
        except Exception:
            pass
    out["props"][name] = props

with open(r"C:\Projects\DW3Remake\Scripts\import_asset_parameters_props.json", "w", encoding="utf-8") as handle:
    json.dump(out, handle, indent=2)
