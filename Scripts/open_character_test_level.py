import unreal
import time


level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
level_subsystem.load_level("/Game/DW3/Maps/DW3_CharacterTest")

camera_location = unreal.Vector(-500.0, 0.0, 150.0)
target = unreal.Vector(100.0, 0.0, 90.0)
direction = target - camera_location
rotation = direction.rotator()
unreal.EditorLevelLibrary.set_level_viewport_camera_info(camera_location, rotation)
unreal.log("DW3_CHARACTER_TEST_LEVEL_OPENED")
time.sleep(60)
