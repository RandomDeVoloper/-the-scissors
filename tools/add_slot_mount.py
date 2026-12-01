import unreal, pathlib, shutil, datetime
root=pathlib.Path('C:/Users/Niyazi/-the-scissors')
bp=unreal.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor')
assert bp
s=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem); L=unreal.SubobjectDataBlueprintFunctionLibrary
handles=s.k2_gather_subobject_data_for_blueprint(bp)
byname={str(L.get_variable_name(L.get_data(h))):h for h in handles}
assert 'DefaultSceneRoot' in byname
assert 'SlotMountBase' not in byname,'Already installed'
backup=root/'Saved/SlotBackups'/datetime.datetime.now().strftime('%Y%m%d_%H%M%S'); backup.mkdir(parents=True)
shutil.copy2(root/'Content/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor.uasset',backup)
cube=unreal.load_asset('/Engine/BasicShapes/Cube')
cone=unreal.load_asset('/Engine/BasicShapes/Cone')
brass=unreal.load_asset('/Game/Art/Slot/SLOT_Brass')
assert cube and cone and brass
centers=[L.get_associated_object(L.get_data(byname['ReelPivot_'+str(i)])).get_editor_property('relative_location').x for i in (1,2,3)]
cx=(min(centers)+max(centers))*0.5
width=max(centers)-min(centers)+158.6
def add(name,mesh,location,scale,rotation=None):
    h,reason=s.add_new_subobject(unreal.AddNewSubobjectParams(parent_handle=byname['DefaultSceneRoot'],new_class=unreal.StaticMeshComponent,blueprint_context=bp,conform_transform_to_parent=False))
    d=L.get_data(h); assert d,str(reason)
    s.rename_subobject_member_variable(bp,h,name)
    c=L.get_associated_object(d)
    c.set_static_mesh(mesh); c.set_material(0,brass)
    c.set_editor_property('relative_location',unreal.Vector(*location))
    c.set_editor_property('relative_scale3d',unreal.Vector(*scale))
    if rotation: c.set_editor_property('relative_rotation',rotation)
    c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
    c.set_editor_property('cast_shadow',False)
    return c
# Thin saddle below the reel envelope; center stem meets the scissors body.
add('SlotMountBase',cube,(cx,0,-119),(width/100,0.58,0.18))
add('SlotMountStem',cube,(cx,0,-145),(0.64,0.58,0.36))
# Flattened cones read as triangular pointers, fixed to the frame rather than pivots.
for i,x in enumerate(centers,1):
    add('SlotResultPointer_'+str(i),cone,(x,-110,-85),(0.32,0.065,0.42))
B=unreal.BlueprintEditorLibrary
B.compile_blueprint(bp)
assert bp.get_editor_property('status') in (unreal.BlueprintStatus.BS_UP_TO_DATE,unreal.BlueprintStatus.BS_UP_TO_DATE_WITH_WARNINGS)
assert unreal.EditorAssetLibrary.save_loaded_asset(bp,False)
unreal.log_warning('SLOT_MOUNT_SAVED components=5 centers='+str(centers)+' backup='+str(backup))
