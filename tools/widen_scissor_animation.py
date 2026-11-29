import bpy

SOURCE = r"C:\Users\Niyazi\Desktop\JamAssets\Scissor_Blockout.blend"
# Her blade yaklaşık 45.8 derece; toplam açıklık yaklaşık 91.6 derece.
WIDE_ANGLE_RAD = 0.80

for object_name, sign in (("BladePivot_Left", 1.0), ("BladePivot_Right", -1.0)):
    obj = bpy.data.objects.get(object_name)
    if not obj or not obj.animation_data or not obj.animation_data.action:
        raise RuntimeError(object_name + " action bulunamadı")
    for fc in obj.animation_data.action.fcurves:
        if fc.data_path == "rotation_euler" and fc.array_index == 2:
            for key in fc.keyframe_points:
                if abs(key.co.x - 5.0) < 0.01:
                    key.co.y = sign * WIDE_ANGLE_RAD
                    key.handle_left.y = key.co.y
                    key.handle_right.y = key.co.y
            fc.update()

bpy.context.scene.frame_start = 1
bpy.context.scene.frame_end = 10
bpy.context.scene.render.fps = 24
bpy.ops.wm.save_as_mainfile(filepath=SOURCE)
print("WIDENED_SCISSOR", WIDE_ANGLE_RAD)
