import json

import unreal


src_path = "/Interchange/Pipelines/DefaultAssetsPipeline.DefaultAssetsPipeline"
dst_dir = "/Game/DW3/_ImportPipelines"
dst_name = "DW3_Scale100AssetsPipeline"
dst_path = dst_dir + "/" + dst_name

library = unreal.EditorAssetLibrary
library.make_directory(dst_dir)

if library.does_asset_exist(dst_path + "." + dst_name):
    pipeline = unreal.load_asset(dst_path + "." + dst_name)
else:
    asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
    src = unreal.load_asset(src_path)
    pipeline = asset_tools.duplicate_asset(dst_name, dst_dir, src)

pipeline.set_editor_property("import_offset_uniform_scale", 100.0)
pipeline.get_editor_property("mesh_pipeline").set_editor_property("import_skeletal_meshes", True)
pipeline.get_editor_property("mesh_pipeline").set_editor_property("import_static_meshes", False)
pipeline.get_editor_property("mesh_pipeline").set_editor_property("combine_skeletal_meshes", True)
pipeline.get_editor_property("mesh_pipeline").set_editor_property("build_scale3d", unreal.Vector(100.0, 100.0, 100.0))
pipeline.get_editor_property("material_pipeline").set_editor_property("import_materials", True)
pipeline.get_editor_property("material_pipeline").get_editor_property("texture_pipeline").set_editor_property("import_textures", True)
pipeline.get_editor_property("common_meshes_properties").set_editor_property("auto_detect_mesh_type", False)
pipeline.get_editor_property("common_meshes_properties").set_editor_property("force_all_mesh_as_type", unreal.InterchangeForceMeshType.IFMT_SKELETAL_MESH)

library.save_asset(dst_path, only_if_is_dirty=False)

out = {
    "asset": pipeline.get_path_name(),
    "scale": pipeline.get_editor_property("import_offset_uniform_scale"),
}
with open(r"C:\Projects\DW3Remake\Scripts\scale100_pipeline_asset.json", "w", encoding="utf-8") as handle:
    json.dump(out, handle, indent=2)
