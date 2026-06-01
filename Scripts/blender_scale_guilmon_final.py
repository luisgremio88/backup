import os
import bpy

src = r"C:\Projects\DW3Remake\Content\DW3\Digimon\Rookies\Mobile - Digimon New Century - Rookie Digimon - Guilmon\Guilmon\g140_b.fbx"
dst = r"C:\Projects\DW3Remake\Intermediate\ScaledFBX_Final\Guilmon\g140_b.fbx"
scale = 7.60

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete()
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
