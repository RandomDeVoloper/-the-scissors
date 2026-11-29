import bpy
from mathutils import Vector

OUT = r"C:\Users\Niyazi\-the-scissors\Content\Art\Scissors\Scissor_OpenClose_Blender.fbx"

scene = bpy.context.scene
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 10

left = bpy.data.objects.get("BladePivot_Left")
right = bpy.data.objects.get("BladePivot_Right")
if not left or not right:
    raise RuntimeError("BladePivot_Left/Right bulunamadı")

# Geçici armature: Unreal'daki hedef kemik adlarını aynen kullan.
arm_data = bpy.data.armatures.new("Scissor_Rig_Export_Skeleton")
arm_obj = bpy.data.objects.new("Scissor_Rig_Export", arm_data)
scene.collection.objects.link(arm_obj)
arm_obj.show_in_front = True

scene.frame_set(1)
left_head = left.matrix_world.translation.copy()
right_head = right.matrix_world.translation.copy()

bpy.context.view_layer.objects.active = arm_obj
arm_obj.select_set(True)
bpy.ops.object.mode_set(mode="EDIT")

root = arm_data.edit_bones.new("root")
root.head = Vector((0, 0, 0))
root.tail = Vector((0, 0, 1))

bl = arm_data.edit_bones.new("Blade_Left")
bl.head = left_head
bl.tail = left_head + Vector((0, 1, 0))
bl.parent = root

br = arm_data.edit_bones.new("Blade_Right")
br.head = right_head
br.tail = right_head + Vector((0, 1, 0))
br.parent = root

bpy.ops.object.mode_set(mode="POSE")
pl = arm_obj.pose.bones["Blade_Left"]
pr = arm_obj.pose.bones["Blade_Right"]
pl.rotation_mode = "XYZ"
pr.rotation_mode = "XYZ"

action = bpy.data.actions.new("AN_Scissor_OpenClose")
arm_obj.animation_data_create()
arm_obj.animation_data.action = action

# Pivot actionlarını frame frame bake et; makaralar hiç okunmuyor.
for frame in range(1, 11):
    scene.frame_set(frame)
    pl.rotation_euler = left.rotation_euler
    pr.rotation_euler = right.rotation_euler
    pl.keyframe_insert(data_path="rotation_euler", frame=frame, group="Blade_Left")
    pr.keyframe_insert(data_path="rotation_euler", frame=frame, group="Blade_Right")

bpy.ops.object.mode_set(mode="OBJECT")
scene.frame_set(1)

# Interchange/FBX animasyon okuyucusunun gerçek asset üretmesi için
# Blender'daki tüm makas mesh'lerini skinned mesh olarak ekliyoruz.
# BladePivot altında olmayan parçalar root kemiğine sabitlenir.
export_meshes = []
for source in [o for o in scene.objects if o.type == "MESH"]:
    if source.name.startswith(("Spool_", "Pulley_", "Makara_")):
        continue
    if source.parent == left:
        bone_name = "Blade_Left"
    elif source.parent == right:
        bone_name = "Blade_Right"
    else:
        bone_name = "root"
    dup = source.copy()
    dup.data = source.data.copy()
    dup.name = source.name + "_Export"
    scene.collection.objects.link(dup)
    scene.frame_set(1)
    dup.matrix_world = source.matrix_world.copy()
    vg = dup.vertex_groups.new(name=bone_name)
    vg.add(list(range(len(dup.data.vertices))), 1.0, "REPLACE")
    mod = dup.modifiers.new(name="ScissorArmature", type="ARMATURE")
    mod.object = arm_obj
    export_meshes.append(dup)

# Yalnızca armature ve iki bıçak mesh'i seçili: FBX'te makara objeleri yok.
bpy.ops.object.select_all(action="DESELECT")
arm_obj.select_set(True)
for mesh in export_meshes:
    mesh.select_set(True)
bpy.context.view_layer.objects.active = arm_obj
bpy.ops.export_scene.fbx(
    filepath=OUT,
    use_selection=True,
    object_types={"ARMATURE", "MESH"},
    bake_anim=True,
    bake_anim_use_all_bones=True,
    bake_anim_use_nla_strips=False,
    bake_anim_use_all_actions=False,
    bake_anim_simplify_factor=0.0,
    add_leaf_bones=False,
    primary_bone_axis="Y",
    secondary_bone_axis="X",
    axis_forward="-Z",
    axis_up="Y",
    apply_unit_scale=True,
    use_space_transform=True,
    use_custom_props=False,
)
print("EXPORTED", OUT)
