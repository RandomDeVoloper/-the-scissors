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

reels = [bpy.data.objects.get('SLOT_Reel_%d' % i) for i in (1, 2, 3)]
source_reel = reels[0]
bpy.context.view_layer.objects.active = source_reel
source_reel.select_set(True)
bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
source_reel.rotation_euler = (0.0, 0.0, 0.0)
source_reel.scale = (1.0, 1.0, 1.0)
source_reel.location = (0.0, 0.0, 0.0)

# All three slots use the same normalized reel geometry/material layout.
for obj in reels[1:]:
    obj.data = source_reel.data.copy()
    obj.rotation_euler = (0.0, 0.0, 0.0)
    obj.scale = (1.0, 1.0, 1.0)
    obj.location = (0.0, 0.0, 0.0)

bpy.context.view_layer.objects.active = source_reel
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
print('SLOT_FBX_CONSISTENT_EXPORTED', output)
