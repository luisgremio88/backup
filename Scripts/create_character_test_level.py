import math

import unreal


MAP_PACKAGE = "/Game/DW3/Maps/DW3_CharacterTest"


def look_at_rotation(from_location, to_location):
    direction = to_location - from_location
    yaw = math.degrees(math.atan2(direction.y, direction.x))
    xy = math.sqrt(direction.x * direction.x + direction.y * direction.y)
    pitch = math.degrees(math.atan2(direction.z, xy))
    return unreal.Rotator(pitch, yaw, 0.0)


def main():
    editor_level = unreal.EditorLevelLibrary
    asset_library = unreal.EditorAssetLibrary
    level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)

    if asset_library.does_asset_exist(MAP_PACKAGE + ".DW3_CharacterTest"):
        asset_library.delete_asset(MAP_PACKAGE + ".DW3_CharacterTest")

    level_subsystem.new_level(MAP_PACKAGE)

    plane_mesh = unreal.load_asset("/Engine/BasicShapes/Plane.Plane")
    default_material = unreal.load_asset("/Engine/EngineMaterials/DefaultMaterial.DefaultMaterial")
    mameo_mesh = unreal.load_asset("/Game/DW3/Characters/Mameo/z008_with_animations.z008_with_animations")
    kotemon_mesh = unreal.load_asset("/Game/DW3/Digimon/Rookies/Kotemon/g139_m.g139_m")

    plane = editor_level.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(0.0, 0.0, 0.0))
    plane.set_actor_label("SM_TestFloor")
    plane.set_actor_scale3d(unreal.Vector(10.0, 10.0, 1.0))
    plane_component = plane.static_mesh_component
    plane_component.set_static_mesh(plane_mesh)
    if default_material:
        plane_component.set_material(0, default_material)

    mameo = editor_level.spawn_actor_from_class(unreal.SkeletalMeshActor, unreal.Vector(0.0, 0.0, 0.0))
    mameo.set_actor_label("SK_Mameo_Test")
    mameo.skeletal_mesh_component.set_skeletal_mesh(mameo_mesh)

    kotemon = editor_level.spawn_actor_from_class(unreal.SkeletalMeshActor, unreal.Vector(200.0, 0.0, 0.0))
    kotemon.set_actor_label("SK_Kotemon_Test")
    kotemon.skeletal_mesh_component.set_skeletal_mesh(kotemon_mesh)

    light = editor_level.spawn_actor_from_class(unreal.DirectionalLight, unreal.Vector(-200.0, -300.0, 500.0))
    light.set_actor_label("DirectionalLight_Test")
    light.set_actor_rotation(unreal.Rotator(-45.0, -30.0, 0.0), False)
    light.light_component.set_intensity(6.0)

    camera_location = unreal.Vector(-500.0, 0.0, 150.0)
    camera_target = unreal.Vector(100.0, 0.0, 90.0)
    camera = editor_level.spawn_actor_from_class(unreal.CameraActor, camera_location)
    camera.set_actor_label("Camera_CharacterTest")
    camera.set_actor_rotation(look_at_rotation(camera_location, camera_target), False)
    camera.camera_component.set_editor_property("field_of_view", 45.0)

    level_subsystem.set_current_level_by_name("Persistent Level")
    editor_level.set_level_viewport_camera_info(camera_location, camera.get_actor_rotation())
    editor_level.save_current_level()


main()
