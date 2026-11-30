import unreal
bp = unreal.EditorAssetLibrary.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor')
sub = unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
lib = unreal.SubobjectDataBlueprintFunctionLibrary
names = []
for h in sub.k2_gather_subobject_data_for_blueprint(bp):
    d = lib.get_data(h)
    if d: names.append(str(lib.get_variable_name(d)))
raise RuntimeError('ACTOR_COMPONENTS ' + str(names))
