import unreal, pathlib, shutil, datetime
root=pathlib.Path('C:/Users/Niyazi/-the-scissors')
backup=root/'Saved'/'SlotBackups'/datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
backup.mkdir(parents=True)
src=root/'Content/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor.uasset'
shutil.copy2(src,backup/src.name)
B=unreal.BlueprintEditorLibrary
path='/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor'
bp=unreal.load_asset(path)
ed=unreal.BlueprintGraphEditor.get_graph_editor_by_name(bp,'EventGraph')
def pin(n,name):
    return next(p for p in B.list_all_pins(n) if str(p.get_pin_name())==name)
def link(a,b):
    assert a.try_create_connection(b),str(a)+' -> '+str(b)
nodes=list(ed.list_all_nodes())
begin=next(n for n in nodes if str(n.get_node_title())=='Event BeginPlay')
request=next(n for n in nodes if str(n.get_node_title())=='Event RequestSpin')
dest=list(pin(begin,'then').list_connected_pins())
assert len(dest)==1 and not pin(request,'then').list_connected_pins(),'Unexpected existing wiring'
branch=ed.add_branch_node()
busy=ed.add_get_member_variable_node('bSpinActive')
link(pin(busy,'bSpinActive'),pin(branch,'Condition'))
pin(begin,'then').break_pin_links()
link(pin(request,'then'),pin(branch,'execute'))
link(pin(branch,'else'),dest[0])
call=ed.add_call_function_node(path+'.BP_PhysicalSlotActor_C.RequestSpin')
assert call,'RequestSpin call unavailable'
link(pin(begin,'then'),pin(call,'execute'))
# Use connected integer constants: promotable operators can discard literal defaults.
fixed=0
for n in nodes:
    ps={str(p.get_pin_name()):p for p in B.list_all_pins(n)}
    if n.get_class().get_name()=='K2Node_PromotableOperator' and 'B' in ps and not ps['B'].list_connected_pins():
        if 'int' in str(ps['B'].get_pin_type_display_string()).lower() and '*' in str(n.get_node_title()):
            literal=ed.add_call_function_node('/Script/Engine.KismetSystemLibrary.MakeLiteralInt')
            assert literal
            pin(literal,'Value').set_pin_value('90')
            link(pin(literal,'ReturnValue'),ps['B'])
            fixed+=1
B.compile_blueprint(bp)
assert bp.get_editor_property('status') in (unreal.BlueprintStatus.BS_UP_TO_DATE,unreal.BlueprintStatus.BS_UP_TO_DATE_WITH_WARNINGS)
assert pin(request,'then').list_connected_pins()
assert unreal.EditorAssetLibrary.save_loaded_asset(bp,False)
unreal.log_warning('REQUEST_SPIN_SAVED constant_fixes='+str(fixed)+' backup='+str(backup))
