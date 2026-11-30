import unreal

actor_path = '/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor'
system_path = '/Game/SurvivorsTemplate/Blueprints/Slot/BP_SlotSystemComponent'
actor_bp = unreal.EditorAssetLibrary.load_asset(actor_path)
system_bp = unreal.EditorAssetLibrary.load_asset(system_path)
if not actor_bp or not system_bp:
    raise RuntimeError('Slot Blueprint assetleri bulunamadi')

subsys = unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
lib = unreal.SubobjectDataBlueprintFunctionLibrary
handles = subsys.k2_gather_subobject_data_for_blueprint(actor_bp)
root_handle = None
for handle in handles:
    data = lib.get_data(handle)
    if data and str(lib.get_variable_name(data)) == 'SlotSystem':
        print('SLOT_SYSTEM_ALREADY_ATTACHED')
        raise SystemExit
    if data and str(lib.get_variable_name(data)) == 'DefaultSceneRoot':
        root_handle = handle
if root_handle is None:
    raise RuntimeError('DefaultSceneRoot handle bulunamadi')
params = unreal.AddNewSubobjectParams(
    parent_handle=root_handle,
    new_class=system_bp.generated_class(),
    blueprint_context=actor_bp,
    conform_transform_to_parent=False,
)
new_handle, reason = subsys.add_new_subobject(params)
data = lib.get_data(new_handle)
if not data:
    raise RuntimeError('SlotSystem component eklenemedi: ' + str(reason))
subsys.rename_subobject_member_variable(actor_bp, new_handle, 'SlotSystem')
unreal.BlueprintEditorLibrary.compile_blueprint(actor_bp)
unreal.EditorAssetLibrary.save_loaded_asset(actor_bp)
print('SLOT_SYSTEM_ATTACHED')
