import unreal
bp=unreal.EditorAssetLibrary.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor')
ed=unreal.BlueprintGraphEditor.get_graph_editor_by_name(bp,'EventGraph')
rows=[]
for n in ed.list_all_nodes():
    ps=unreal.BlueprintEditorLibrary.list_all_pins(n)
    names=[str(p.get_pin_name()) for p in ps]
    if 'NewRotation' in names and 'self' in [x.lower() for x in names]:
        vals=[]
        for p in ps:
            try: vals.append((str(p.get_pin_name()),[(q.get_outer().get_name()) for q in unreal.BlueprintEditorLibrary.list_connected_pins(p)]))
            except: pass
        rows.append((n.get_name(),names,vals))
raise RuntimeError('ROTATION_LINKS '+str(rows))
