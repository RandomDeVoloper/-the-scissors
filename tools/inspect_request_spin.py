import unreal
B=unreal.BlueprintEditorLibrary
bp=unreal.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor')
for name in B.list_graph_names(bp):
    ed=unreal.BlueprintGraphEditor.get_graph_editor_by_name(bp,str(name))
    if not ed: continue
    unreal.log_warning('GRAPH '+str(name))
    for n in ed.list_all_nodes():
        title=str(n.get_node_title())
        if any(s in title.lower() for s in ('request','beginplay','spin active','timer','target angle')):
            unreal.log_warning('NODE '+n.get_name()+' '+title+' '+str([(str(p.get_pin_name()),len(p.list_connected_pins())) for p in B.list_all_pins(n)]))
