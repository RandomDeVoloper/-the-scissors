import unreal
B=unreal.BlueprintEditorLibrary
for name in ('BP_PhysicalSlotActor','BP_SlotSystemComponent'):
    bp=unreal.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/'+name)
    for graph in B.list_graph_names(bp):
        ed=unreal.BlueprintGraphEditor.get_graph_editor_by_name(bp,str(graph))
        if not ed: continue
        for n in ed.list_all_nodes():
            unreal.log_warning('AUDIT '+name+' '+str(graph)+' '+n.get_name()+' '+str(n.get_node_title()).replace('\n',' ')+' '+str([(str(p.get_pin_name()),str(p.get_pin_value()),len(p.list_connected_pins())) for p in B.list_all_pins(n)]))
