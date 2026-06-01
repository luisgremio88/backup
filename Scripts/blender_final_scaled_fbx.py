import json
import os
import sys

import bpy


ITEMS = [
    ["Kotemon", r"C:\Projects\DW3Remake\Content\DW3\Digimon\Rookies\Mobile - Digimon New Century - Rookie Digimon - Kotemon\Kotemon\g139_m.fbx", "g139_m.fbx", 9.505],
    ["Monmon", r"C:\Projects\DW3Remake\Content\DW3\Digimon\Rookies\Mobile - Digital Beast (Bootleg) - Rookie Digimon - Monmon\Monmon\1780006101_skin.prefab.fbx", "1780006101_skin_prefab.fbx", 7.503],
    ["Patamon", r"C:\Projects\DW3Remake\Content\DW3\Digimon\Rookies\Mobile - Digimon Links - Rookie Digimon - Patamon _ Tsukaimon\Patamon Tsukaimon\chr096 With Animations.fbx", "chr096_With_Animations.fbx", 6.270],
    ["Agumon", r"C:\Projects\DW3Remake\Content\DW3\Digimon\Rookies\Mobile - Digimon Links - Rookie Digimon - Agumon _ BlackAgumon\Agumon BlackAgumon\chr050 With Animations.fbx", "chr050_With_Animations.fbx", 7.596],
    ["Guilmon", r"C:\Projects\DW3Remake\Content\DW3\Digimon\Rookies\Mobile - Digimon New Century - Rookie Digimon - Guilmon\Guilmon\g140_b.fbx", "g140_b.fbx", 3.965],
    ["Renamon", r"C:\Projects\DW3Remake\Content\DW3\Digimon\Rookies\Mobile - Digimon Links - Rookie Digimon - Renamon\Renamon\chr391 with animations.fbx", "chr391_with_animations.fbx", 6.749],
    ["Mameo", r"C:\Projects\DW3Remake\Content\DW3\Characters\PlayStation Vita - Digimon World_ Next Order - Characters - Mameo\Mameo\z008 with animations.fbx", "z008_with_animations.fbx", 9.410],
    ["Satoru", r"C:\Projects\DW3Remake\Content\DW3\Characters\Mobile - Digimon New Century - Characters - Satoru Sakamoto\Satoru Sakamoto\a4001_m more anims.fbx", "a4001_m_more_anims.fbx", 10.097],
]


def clear_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete()


def scale_one(label, src, out_root, out_name, scale):
    clear_scene()
    dst_dir = os.path.join(out_root, label)
    os.makedirs(dst_dir, exist_ok=True)
    dst = os.path.join(dst_dir, out_name)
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
    return dst


def main():
    if "--" not in sys.argv:
        raise SystemExit("usage: blender --background --python blender_final_scaled_fbx.py -- out_root")
    out_root = sys.argv[sys.argv.index("--") + 1]
    results = []
    for label, src, out_name, scale in ITEMS:
        results.append({
            "label": label,
            "source": src,
            "scale_factor": scale,
            "output": scale_one(label, src, out_root, out_name, scale),
        })
    with open(os.path.join(out_root, "final_scaled_fbx.json"), "w", encoding="utf-8") as handle:
        json.dump(results, handle, indent=2)


main()
