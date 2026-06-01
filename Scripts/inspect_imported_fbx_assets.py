import json

import unreal


PATHS = {
    "Kotemon": "/Game/DW3/Digimon/Rookies/Kotemon",
    "Monmon": "/Game/DW3/Digimon/Rookies/Monmon",
    "Patamon": "/Game/DW3/Digimon/Rookies/Patamon",
    "Agumon": "/Game/DW3/Digimon/Rookies/Agumon",
    "Guilmon": "/Game/DW3/Digimon/Rookies/Guilmon",
    "Renamon": "/Game/DW3/Digimon/Rookies/Renamon",
    "Mameo": "/Game/DW3/Characters/Mameo",
    "Satoru": "/Game/DW3/Characters/Satoru",
}


def class_name(asset_data):
    return str(asset_data.asset_class_path.asset_name)


def main():
    registry = unreal.AssetRegistryHelpers.get_asset_registry()
    registry.scan_paths_synchronous(list(PATHS.values()), True)

    report = []
    for label, path in PATHS.items():
        assets = registry.get_assets_by_path(path, recursive=True)
        rows = []
        for asset in sorted(assets, key=lambda data: str(data.package_name)):
            rows.append({
                "name": str(asset.asset_name),
                "package": str(asset.package_name),
                "class": class_name(asset),
            })
        report.append({
            "label": label,
            "path": path,
            "assets": rows,
            "classes": sorted(set(row["class"] for row in rows)),
        })

    out = r"C:\Projects\DW3Remake\Scripts\fbx_import_inspection.json"
    with open(out, "w", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2)
    unreal.log("DW3 FBX inspection written to " + out)


main()
