import json

import unreal


def props(obj):
    rows = []
    for name in dir(obj):
        if name.startswith("_"):
            continue
        try:
            value = obj.get_editor_property(name)
            if "scale" in name.lower() or "unit" in name.lower() or "convert" in name.lower():
                rows.append({"name": name, "value": str(value)})
        except Exception:
            pass
    return rows


ui = unreal.FbxImportUI()
data = ui.get_editor_property("skeletal_mesh_import_data")
out = {
    "ui": props(ui),
    "skeletal_mesh_import_data_class": data.get_class().get_name() if data else None,
    "skeletal_mesh_import_data": props(data) if data else [],
}
with open(r"C:\Projects\DW3Remake\Scripts\fbx_import_options_props.json", "w", encoding="utf-8") as handle:
    json.dump(out, handle, indent=2)
