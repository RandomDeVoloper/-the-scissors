import unreal
bp=unreal.EditorAssetLibrary.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor')
ed=unreal.BlueprintGraphEditor.get_graph_editor_by_name(bp,'EventGraph')
rows=[]
for n in ed.list_all_nodes():
    if n.get_class().get_name() in ('K2Node_Event','K2Node_CustomEvent'):
        try: title=str(n.get_node_title())
        except: title=n.get_name()
        outs=[]
        for p in unreal.BlueprintEditorLibrary.list_all_pins(n):
            if p.get_pin_direction()==unreal.EdGraphPinDirection.EGPD_OUTPUT:
                try:
                    links=p.get_editor_property('linked_to')
                    outs.append((str(p.get_pin_name()), [str(x.get_outer().get_name()) for x in links]))
                except Exception as e: outs.append((str(p.get_pin_name()),'ERR'))
        rows.append((title,outs))
raise RuntimeError('LINKS '+str(rows))
