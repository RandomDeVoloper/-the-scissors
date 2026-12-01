"""Run with the editor closed after saving the user's latest arrow placement."""
import unreal, pathlib, shutil, datetime
bp=unreal.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor')
s=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem); L=unreal.SubobjectDataBlueprintFunctionLibrary
def inventory(): return {str(L.get_variable_name(L.get_data(h))):h for h in s.k2_gather_subobject_data_for_blueprint(bp)}
parts=inventory()
arrows=['FrameLeft'+str(i) for i in range(1,7)]
assert all(n in parts for n in arrows),'Arrow components changed; inspect before editing'
root=pathlib.Path('C:/Users/Niyazi/-the-scissors'); backup=root/'Saved/SlotBackups'/datetime.datetime.now().strftime('%Y%m%d_%H%M%S'); backup.mkdir(parents=True)
shutil.copy2(root/'Content/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor.uasset',backup)
targets=[parts[n] for n in ('SlotResultPointer_1','SlotResultPointer_2','SlotResultPointer_3') if n in parts]
if targets: assert s.delete_subobjects(parts['DefaultSceneRoot'],targets,bp)==len(targets)
# The reused frame mesh is long on local Z. Thicken its transverse dimensions.
# Preserve tip alignment by retaining the arrow-head lengths; shorten only stems.
for name in arrows:
    c=L.get_associated_object(L.get_data(parts[name]))
    scale=c.get_editor_property('relative_scale3d')
    stem=name in ('FrameLeft1','FrameLeft5')
    c.set_editor_property('relative_scale3d',unreal.Vector(scale.x*1.4,scale.y*1.6,scale.z*(0.8 if stem else 1.0)))
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
assert bp.get_editor_property('status') in (unreal.BlueprintStatus.BS_UP_TO_DATE,unreal.BlueprintStatus.BS_UP_TO_DATE_WITH_WARNINGS)
assert unreal.EditorAssetLibrary.save_loaded_asset(bp,False)
unreal.log_warning('END_ARROWS_REFINED backup='+str(backup))
