import unreal

path = '/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor'
bp = unreal.EditorAssetLibrary.load_asset(path)
if not bp:
    raise RuntimeError('BP_PhysicalSlotActor bulunamadi')

subsys = unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
lib = unreal.SubobjectDataBlueprintFunctionLibrary
handles = subsys.k2_gather_subobject_data_for_blueprint(bp)
changed = []
for handle in handles:
    data = lib.get_data(handle)
    if not data:
        continue
    name = str(lib.get_variable_name(data))
    if name in ('ReelMesh_1', 'ReelMesh_2', 'ReelMesh_3'):
        component = lib.get_associated_object(data)
        component.set_editor_property('relative_location', unreal.Vector(0, 0, 0))
        component.set_editor_property('relative_rotation', unreal.Rotator(0, 0, 0))
        changed.append(name)

unreal.BlueprintEditorLibrary.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp)
print('SLOT_COMPONENTS_NORMALIZED', changed)
