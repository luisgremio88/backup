import json
import unreal

REPORT = r'C:\Projects\DW3Remake\Scripts\add_character_test_environment_report.json'
level_path = '/Game/DW3/Maps/DW3_CharacterTest'
level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
level_subsystem.load_level(level_path)
actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

report = {'level': level_path, 'actors': {}}

def find_by_label_or_class(label, cls_name):
    for actor in actor_subsystem.get_all_level_actors():
        if actor.get_actor_label() == label or actor.get_class().get_name() == cls_name:
            return actor
    return None

# Sky Atmosphere
sky_atmo = find_by_label_or_class('SkyAtmosphere_Test', 'SkyAtmosphere')
if sky_atmo is None:
    sky_atmo = unreal.EditorLevelLibrary.spawn_actor_from_class(unreal.SkyAtmosphere, unreal.Vector(0, 0, 0), unreal.Rotator(0, 0, 0))
sky_atmo.set_actor_label('SkyAtmosphere_Test')
report['actors']['SkyAtmosphere_Test'] = {'class': sky_atmo.get_class().get_name()}

# Volumetric Cloud
vol_cloud = find_by_label_or_class('VolumetricCloud_Test', 'VolumetricCloud')
if vol_cloud is None:
    vol_cloud = unreal.EditorLevelLibrary.spawn_actor_from_class(unreal.VolumetricCloud, unreal.Vector(0, 0, 0), unreal.Rotator(0, 0, 0))
vol_cloud.set_actor_label('VolumetricCloud_Test')
report['actors']['VolumetricCloud_Test'] = {'class': vol_cloud.get_class().get_name()}

# Directional Light
sun = find_by_label_or_class('DirectionalLight_Test', 'DirectionalLight')
if sun is None:
    sun = unreal.EditorLevelLibrary.spawn_actor_from_class(unreal.DirectionalLight, unreal.Vector(-200, -300, 500), unreal.Rotator(-45, 0, 30))
sun.set_actor_label('DirectionalLight_Test')
sun.set_actor_rotation(unreal.Rotator(-45.0, 0.0, 30.0), False)
light_comp = sun.get_component_by_class(unreal.DirectionalLightComponent)
if light_comp:
    light_comp.set_editor_property('intensity', 10.0)
    try:
        light_comp.set_editor_property('used_as_atmosphere_sun_light', True)
    except Exception:
        pass
report['actors']['DirectionalLight_Test'] = {
    'rotation': [sun.get_actor_rotation().roll, sun.get_actor_rotation().pitch, sun.get_actor_rotation().yaw],
    'intensity': light_comp.get_editor_property('intensity') if light_comp else None,
}

# SkyLight
skylight = find_by_label_or_class('SkyLight_Test', 'SkyLight')
if skylight is None:
    skylight = unreal.EditorLevelLibrary.spawn_actor_from_class(unreal.SkyLight, unreal.Vector(0, 0, 300), unreal.Rotator(0, 0, 0))
skylight.set_actor_label('SkyLight_Test')
sky_comp = skylight.get_component_by_class(unreal.SkyLightComponent)
if sky_comp:
    sky_comp.set_editor_property('intensity', 1.0)
    # SLS Captured Scene is the captured scene enum value.
    try:
        sky_comp.set_editor_property('source_type', unreal.SkyLightSourceType.SLS_CAPTURED_SCENE)
    except Exception as e:
        report['skylight_source_type_error'] = str(e)
    try:
        sky_comp.recapture_sky()
    except Exception:
        pass
report['actors']['SkyLight_Test'] = {
    'intensity': sky_comp.get_editor_property('intensity') if sky_comp else None,
    'source_type': str(sky_comp.get_editor_property('source_type')) if sky_comp else None,
}

unreal.EditorLoadingAndSavingUtils.save_current_level()
with open(REPORT, 'w') as f:
    json.dump(report, f, indent=2)
