import unreal, pathlib, shutil, datetime
bp=unreal.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor')
s=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem); L=unreal.SubobjectDataBlueprintFunctionLibrary
def inv(): return {str(L.get_variable_name(L.get_data(h))):h for h in s.k2_gather_subobject_data_for_blueprint(bp)}
before=inv(); assert all('SlotResultPointer_'+str(i) not in before for i in (1,2,3))
root=pathlib.Path('C:/Users/Niyazi/-the-scissors'); backup=root/'Saved/SlotBackups'/datetime.datetime.now().strftime('%Y%m%d_%H%M%S'); backup.mkdir(parents=True)
shutil.copy2(root/'Content/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor.uasset',backup)
cone=unreal.load_asset('/Engine/BasicShapes/Cone'); brass=unreal.load_asset('/Game/Art/Slot/SLOT_Brass'); assert cone and brass
for i in (1,2,3):
    pivot=L.get_associated_object(L.get_data(before['ReelPivot_'+str(i)]))
    x=pivot.get_editor_property('relative_location').x
    h,reason=s.add_new_subobject(unreal.AddNewSubobjectParams(parent_handle=before['DefaultSceneRoot'],new_class=unreal.StaticMeshComponent,blueprint_context=bp,conform_transform_to_parent=False))
    assert L.get_data(h),str(reason)
    s.rename_subobject_member_variable(bp,h,'SlotResultPointer_'+str(i))
    c=L.get_associated_object(L.get_data(h)); c.set_static_mesh(cone); c.set_material(0,brass)
    # Flat in XY: tip faces +Y, toward the top centerline. Top reel envelope is Z=100.
    c.set_editor_property('relative_location',unreal.Vector(x,-30,108))
    c.set_editor_property('relative_rotation',unreal.Rotator(0,0,-90))
    c.set_editor_property('relative_scale3d',unreal.Vector(0.38,0.10,0.50))
    c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
    c.set_editor_property('cast_shadow',False)
unreal.BlueprintEditorLibrary.compile_blueprint(bp)
assert bp.get_editor_property('status') in (unreal.BlueprintStatus.BS_UP_TO_DATE,unreal.BlueprintStatus.BS_UP_TO_DATE_WITH_WARNINGS)
after=inv(); assert set(before).issubset(after) and len(after)==len(before)+3
assert unreal.EditorAssetLibrary.save_loaded_asset(bp,False)
unreal.log_warning('TOP_POINTERS_RESTORED count=3 user_components_preserved=true backup='+str(backup))
