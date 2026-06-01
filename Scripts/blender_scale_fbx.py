import os
import sys

import bpy


def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete()


def scale_fbx(src, dst, scale):
    clear_scene()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    bpy.ops.import_scene.fbx(filepath=src, automatic_bone_orientation=False)

    bpy.ops.object.select_all(action="SELECT")
    for obj in bpy.context.selected_objects:
        obj.scale = (obj.scale.x * scale, obj.scale.y * scale, obj.scale.z * scale)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)

    bpy.ops.export_scene.fbx(
        filepath=dst,
        use_selection=False,
        add_leaf_bones=False,
        bake_anim=True,
        apply_unit_scale=True,
        apply_scale_options="FBX_SCALE_NONE",
    )


def main():
    if "--" not in sys.argv:
        raise SystemExit("usage: blender --background --python blender_scale_fbx.py -- src dst scale")
    args = sys.argv[sys.argv.index("--") + 1:]
    src, dst, scale = args[0], args[1], float(args[2])
    scale_fbx(src, dst, scale)


main()
