import unreal
bp=unreal.EditorAssetLibrary.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor')
ed=unreal.BlueprintGraphEditor.get_graph_editor_by_name(bp,'EventGraph')
for n in ed.list_all_nodes():
    if n.get_class().get_name()=='K2Node_CallFunction':
        raise RuntimeError('PIN_API '+str([x for x in dir(unreal.BlueprintEditorLibrary.list_all_pins(n)[0]) if 'link' in x.lower() or 'connect' in x.lower()]))
