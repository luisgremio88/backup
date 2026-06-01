import time

import unreal


level_subsystem = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
level_subsystem.load_level("/Game/DW3/Maps/DW3_CharacterTest")

camera = None
for actor in unreal.EditorLevelLibrary.get_all_level_actors():
    if actor.get_actor_label() == "Camera_CharacterTest":
        camera = actor
        break

if not camera:
    raise RuntimeError("Camera_CharacterTest not found")

unreal.AutomationLibrary.finish_loading_before_screenshot()
task = unreal.AutomationLibrary.take_high_res_screenshot(
    1280,
    720,
    r"C:\Projects\DW3Remake\Saved\Screenshots\DW3_CharacterTest_camera.png",
    camera=camera,
    mask_enabled=False,
    capture_hdr=False,
    delay=1.0,
    force_game_view=True,
)

for _ in range(60):
    if hasattr(task, "is_task_done") and task.is_task_done():
        break
    time.sleep(1)

time.sleep(2)
