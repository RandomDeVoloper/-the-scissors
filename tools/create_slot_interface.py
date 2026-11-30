import unreal

PATH = '/Game/SurvivorsTemplate/Blueprints/Slot/BPI_SlotMachine'
BP_PATH = '/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor'
if unreal.EditorAssetLibrary.does_asset_exist(PATH):
    iface = unreal.EditorAssetLibrary.load_asset(PATH)
else:
    tools = unreal.AssetToolsHelpers.get_asset_tools()
    iface = tools.create_asset('BPI_SlotMachine', '/Game/SurvivorsTemplate/Blueprints/Slot', unreal.Blueprint, unreal.BlueprintInterfaceFactory())
if not iface:
    raise RuntimeError('BPI asset olusturulamadi')

bel = unreal.BlueprintEditorLibrary
ge = unreal.BlueprintGraphEditor
graphs = [str(x) for x in bel.list_graph_names(iface)]
for name in ('RequestSpin', 'CanSpin'):
    if name not in graphs:
        ed = ge.create_and_edit_function_graph(iface, name)
        if not ed:
            raise RuntimeError(name + ' graph olusturulamadi')
        if name == 'CanSpin':
            ed.add_graph_output_parameter('bCanSpin', bel.get_basic_type_by_name('bool'))

bel.compile_blueprint(iface)
if not unreal.EditorAssetLibrary.save_loaded_asset(iface):
    raise RuntimeError('BPI save edilemedi')

actor = unreal.EditorAssetLibrary.load_asset(BP_PATH)
if not actor:
    raise RuntimeError('BP_PhysicalSlotActor bulunamadi')

print('SLOT_INTERFACE_ASSET_READY', PATH)
