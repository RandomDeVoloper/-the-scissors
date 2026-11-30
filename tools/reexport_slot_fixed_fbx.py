import bpy

source = r"C:\Users\Niyazi\Desktop\JamAssets\Slot_3Reel_Prototype_XAxis_Ready.blend"
output = r"C:\Users\Niyazi\-the-scissors\Content\Art\Slot\Slot_3Reel_Prototype_XAxis_Ready.fbx"

bpy.ops.wm.open_mainfile(filepath=source)
collection = bpy.data.collections.get("SLOT_EXPORT")
objects = list(collection.all_objects) if collection else []

for obj in bpy.context.selected_objects:
    obj.select_set(False)
for obj in objects:
    obj.select_set(True)

# Apply reel transforms into geometry. Reel_3 has negative Z scale in the
# source file; leaving it unapplied makes FBX import it edge-on in Unreal.
for obj in objects:
    if obj.type == 'MESH' and obj.name.startswith('SLOT_Reel_'):
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
        obj.rotation_euler = (0.0, 0.0, 0.0)
        obj.scale = (1.0, 1.0, 1.0)

bpy.context.view_layer.objects.active = next((o for o in objects if o.type == 'MESH'), None)
bpy.ops.export_scene.fbx(
    filepath=output,
    use_selection=True,
    object_types={'MESH'},
    apply_unit_scale=True,
    apply_scale_options='FBX_SCALE_ALL',
    axis_forward='-Z',
    axis_up='Y',
    bake_space_transform=False,
    mesh_smooth_type='FACE',
    add_leaf_bones=False,
    use_custom_props=True,
)
print('SLOT_FBX_FIXED_EXPORTED', output)
