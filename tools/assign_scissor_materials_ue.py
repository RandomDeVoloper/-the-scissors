import unreal

mesh = unreal.load_object(None, "/Game/Art/Scissors/SK_Scissor_Blockout_Blender.SK_Scissor_Blockout_Blender")
if not mesh:
    raise RuntimeError("SK_Scissor_Blockout_Blender bulunamadı")

material_paths = [
    "/Game/Art/Scissors/M_Wafer_Handle.M_Wafer_Handle",
    "/Game/Art/Scissors/M_Scissor_Peppermint_Metal.M_Scissor_Peppermint_Metal",
    "/Game/Art/Scissors/M_Blade_Edge.M_Blade_Edge",
]
materials = [unreal.load_object(None, p) for p in material_paths]
materials = [m for m in materials if m]
slots = mesh.get_editor_property("materials")
for i, slot in enumerate(slots):
    slot.set_editor_property("material_interface", materials[i % len(materials)])
mesh.set_editor_property("materials", slots)
unreal.EditorAssetLibrary.save_loaded_asset(mesh)
print("SCISSOR_MATERIALS", [s.material_interface.get_name() for s in slots])
