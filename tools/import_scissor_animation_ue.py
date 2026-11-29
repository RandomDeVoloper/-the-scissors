import unreal

fbx = r"C:\Users\Niyazi\-the-scissors\Content\Art\Scissors\Scissor_OpenClose_Blender.fbx"
dest = "/Game/Art/Scissors"
skeleton = unreal.load_asset("/Game/Art/Scissors/SK_Scissor_Blockout_Blender_Skeleton")

ui = unreal.FbxImportUI()
ui.import_mesh = False
ui.import_as_skeletal = True
ui.import_animations = True
ui.import_materials = False
ui.import_textures = False
ui.mesh_type_to_import = unreal.FBXImportType.FBXIT_ANIMATION
ui.skeleton = skeleton

task = unreal.AssetImportTask()
task.filename = fbx
task.destination_path = dest
task.destination_name = "SK_Scissor_Blockout_Blender_Anim"
task.automated = True
task.replace_existing = True
task.save = True
task.options = ui

unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])
print("SCISSOR_ANIMATION_IMPORT", task.imported_object_paths)
