import unreal, pathlib, shutil, datetime
s=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
L=unreal.SubobjectDataBlueprintFunctionLibrary
bp=unreal.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor')
def inventory(): return {str(L.get_variable_name(L.get_data(h))):h for h in s.k2_gather_subobject_data_for_blueprint(bp)}
before=inventory()
targets=['SlotResultPointer_'+str(i) for i in (1,2,3)]
assert all(n in before for n in targets)
root=pathlib.Path('C:/Users/Niyazi/-the-scissors')
backup=root/'Saved/SlotBackups'/datetime.datetime.now().strftime('%Y%m%d_%H%M%S'); backup.mkdir(parents=True)
shutil.copy2(root/'Content/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor.uasset',backup)
assert s.delete_subobjects(before['DefaultSceneRoot'],[before[n] for n in targets],bp)==3
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
assert bp.get_editor_property('status') in (unreal.BlueprintStatus.BS_UP_TO_DATE,unreal.BlueprintStatus.BS_UP_TO_DATE_WITH_WARNINGS)
after=inventory()
assert set(before)-set(after)==set(targets)
assert 'SlotMountBase' in after and 'SlotMountStem' in after
assert unreal.EditorAssetLibrary.save_loaded_asset(bp,False)
unreal.log_warning('INDICATORS_FINALIZED removed=3 other_components_preserved=true backup='+str(backup))
