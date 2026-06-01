import time
import unreal

level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
level_subsystem.load_level('/Game/DW3/Maps/DW3_CharacterTest')

viewport_location = unreal.Vector(0.0, -400.0, 150.0)
rotation = unreal.Rotator(pitch=0.0, yaw=90.0, roll=0.0)
unreal.EditorLevelLibrary.set_level_viewport_camera_info(viewport_location, rotation)

world = unreal.EditorLevelLibrary.get_editor_world()
unreal.SystemLibrary.execute_console_command(world, 'viewmode lit')
unreal.SystemLibrary.execute_console_command(world, 'gameview')
unreal.SystemLibrary.execute_console_command(world, 'showflag.BillboardSprites 0')
unreal.SystemLibrary.execute_console_command(world, 'showflag.ActorIcons 0')
time.sleep(10)
unreal.SystemLibrary.execute_console_command(
    world,
    'HighResShot 1280x720 filename="C:/Projects/DW3Remake/Saved/Screenshots/DW3_CharacterTest_lighting_outline_adjusted.png"',
)
time.sleep(10)
