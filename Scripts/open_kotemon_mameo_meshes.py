import unreal


assets = [
    unreal.load_asset("/Game/DW3/Digimon/Rookies/Kotemon/g139_m.g139_m"),
    unreal.load_asset("/Game/DW3/Characters/Mameo/z008_with_animations.z008_with_animations"),
]

subsystem = unreal.get_editor_subsystem(unreal.AssetEditorSubsystem)
subsystem.open_editor_for_assets([asset for asset in assets if asset])
