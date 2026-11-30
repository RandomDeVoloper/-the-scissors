import unreal
bp = unreal.EditorAssetLibrary.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor')
ge = unreal.BlueprintGraphEditor.get_graph_editor_by_name(bp, 'EventGraph')
nodes = ge.list_all_nodes()
classes = [(n.get_class().get_name(), n.get_name()) for n in nodes]
raise RuntimeError('EVENTS ' + str(classes))
