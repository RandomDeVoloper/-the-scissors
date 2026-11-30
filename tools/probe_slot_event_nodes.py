import unreal
bp=unreal.EditorAssetLibrary.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor')
ed=unreal.BlueprintGraphEditor.get_graph_editor_by_name(bp,'EventGraph')
rows=[]
for n in ed.list_all_nodes():
    if n.get_class().get_name() in ('K2Node_Event','K2Node_CustomEvent'):
        vals={'attrs':[x for x in dir(n) if any(k in x.lower() for k in ('event','function','title','custom'))]}
        try: vals['title']=str(n.get_node_title())
        except Exception as e: vals['title_err']=str(e)
        for p in ('event_reference','event_name','custom_function_name','function_name','node_title'):
            try: vals[p]=str(n.get_editor_property(p))
            except Exception: pass
        rows.append((n.get_class().get_name(),n.get_name(),vals))
raise RuntimeError('EVENT_NODES '+str(rows))
