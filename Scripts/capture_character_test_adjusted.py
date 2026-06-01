import time
import unreal

level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
level_subsystem.load_level('/Game/DW3/Maps/DW3_CharacterTest')

camera_location = unreal.Vector(-400.0, 0.0, 200.0)
# Slight yaw offset keeps the exact camera position while making the depth-separated characters both readable.
target = unreal.Vector(75.0, 45.0, 85.0)
rotation = (target - camera_location).rotator()
unreal.EditorLevelLibrary.set_level_viewport_camera_info(camera_location, rotation)

# Give the editor a moment to load/render shaders before the high-res shot.
time.sleep(5)
world = unreal.EditorLevelLibrary.get_editor_world()
unreal.SystemLibrary.execute_console_command(
    world,
    'HighResShot 1280x720 filename="C:/Projects/DW3Remake/Saved/Screenshots/DW3_CharacterTest_adjusted.png"',
)
time.sleep(8)
