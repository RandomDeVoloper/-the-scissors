import unreal, pathlib, shutil, datetime
B=unreal.BlueprintEditorLibrary; G=unreal.BlueprintGraphEditor
root=pathlib.Path('C:/Users/Niyazi/-the-scissors')
backup=root/'Saved/SlotBackups'/datetime.datetime.now().strftime('%Y%m%d_%H%M%S'); backup.mkdir(parents=True)
base='/Game/SurvivorsTemplate/Blueprints/Slot/'
bp=unreal.load_asset(base+'BP_PhysicalSlotActor'); ed=G.get_graph_editor_by_name(bp,'EventGraph')
nodes=list(ed.list_all_nodes())
# Preserve all code reachable from engine/interface events and the timer callback.
roots=[n for n in nodes if n.get_class().get_name()=='K2Node_Event' or str(n.get_node_title())=='SpinTimerStep']
keep={n.get_name():n for n in roots}; pending=list(roots)
while pending:
    n=pending.pop()
    for p in B.list_all_pins(n):
        for q in p.list_connected_pins():
            owner=q.get_owning_node()
            # Data inputs and execution outputs are the dependencies we need.
            is_exec=str(p.get_pin_type_display_string()).lower()=='exec'
            forward=p.get_pin_direction()==unreal.EdGraphPinDirection.EGPD_OUTPUT
            if (is_exec and forward) or (not is_exec and not forward):
                if owner.get_name() not in keep:
                    keep[owner.get_name()]=owner; pending.append(owner)
assert len(keep)>20,'Traversal failed: '+str(len(keep))
remove=[n for n in nodes if n.get_name() not in keep]
shutil.copy2(root/'Content/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor.uasset',backup)
ed.remove_nodes(remove)
B.compile_blueprint(bp)
assert bp.get_editor_property('status') in (unreal.BlueprintStatus.BS_UP_TO_DATE,unreal.BlueprintStatus.BS_UP_TO_DATE_WITH_WARNINGS)
assert unreal.EditorAssetLibrary.save_loaded_asset(bp,False)
unreal.log_warning('CLEAN_SLOT_SAVED removed='+str(len(remove))+' kept='+str(len(keep)))
