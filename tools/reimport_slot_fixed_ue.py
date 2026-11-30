import unreal

fbx = r"C:\Users\Niyazi\-the-scissors\Content\Art\Slot\Slot_3Reel_Prototype_XAxis_Ready.fbx"
ui = unreal.FbxImportUI()
ui.import_mesh = True
ui.import_as_skeletal = False
ui.import_animations = False
ui.import_materials = True
ui.import_textures = True
ui.mesh_type_to_import = unreal.FBXImportType.FBXIT_STATIC_MESH
ui.static_mesh_import_data.combine_meshes = False

task = unreal.AssetImportTask()
task.filename = fbx
task.destination_path = "/Game/Art/Slot"
task.automated = True
task.replace_existing = True
task.save = True
task.options = ui
unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])
print("SLOT_FIXED_REIMPORT_DONE", task.imported_object_paths)
