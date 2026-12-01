import unreal, pathlib, shutil, datetime
B=unreal.BlueprintEditorLibrary; G=unreal.BlueprintGraphEditor
base='/Game/SurvivorsTemplate/Blueprints/Slot/'
component=unreal.load_asset(base+'BP_SlotSystemComponent'); actor=unreal.load_asset(base+'BP_PhysicalSlotActor')
root=pathlib.Path('C:/Users/Niyazi/-the-scissors'); backup=root/'Saved/SlotBackups'/datetime.datetime.now().strftime('%Y%m%d_%H%M%S'); backup.mkdir(parents=True)
for bp in (component,actor): shutil.copy2(root/('Content/SurvivorsTemplate/Blueprints/Slot/'+bp.get_name()+'.uasset'),backup)
def pin(n,s): return next(p for p in B.list_all_pins(n) if str(p.get_pin_name())==s)
def link(a,b): assert a.try_create_connection(b)
def fn(ed,name):
    n=ed.add_call_function_node('/Script/Engine.KismetMathLibrary.'+name); assert n,name
    return n
assert 'EvaluateResult' not in [str(g) for g in B.list_graph_names(component)]
f=G.create_and_edit_function_graph(component,'EvaluateResult')
for name in ('Symbol1','Symbol2','Symbol3'): assert f.add_graph_input_parameter(name,B.get_basic_type_by_name('int'),'0')
assert f.add_graph_output_parameter('RewardTier',B.get_basic_type_by_name('int'))
entry=next(n for n in f.list_all_nodes() if n.get_class().get_name()=='K2Node_FunctionEntry')
eq=[]
for a,b in ((1,2),(1,3),(2,3)):
    n=fn(f,'EqualEqual_IntInt'); link(pin(entry,'Symbol'+str(a)),pin(n,'A')); link(pin(entry,'Symbol'+str(b)),pin(n,'B')); eq.append(n)
both=fn(f,'BooleanAND'); link(pin(eq[0],'ReturnValue'),pin(both,'A')); link(pin(eq[1],'ReturnValue'),pin(both,'B'))
any1=fn(f,'BooleanOR'); link(pin(eq[0],'ReturnValue'),pin(any1,'A')); link(pin(eq[1],'ReturnValue'),pin(any1,'B'))
any2=fn(f,'BooleanOR'); link(pin(any1,'ReturnValue'),pin(any2,'A')); link(pin(eq[2],'ReturnValue'),pin(any2,'B'))
small=fn(f,'SelectInt'); pin(small,'A').set_pin_value('1'); pin(small,'B').set_pin_value('0'); link(pin(any2,'ReturnValue'),pin(small,'bPickA'))
large=fn(f,'SelectInt'); pin(large,'A').set_pin_value('2'); link(pin(small,'ReturnValue'),pin(large,'B')); link(pin(both,'ReturnValue'),pin(large,'bPickA'))
ret=f.add_return_node(); link(f.find_graph_entry_pin(),pin(ret,'execute')); link(pin(large,'ReturnValue'),pin(ret,'RewardTier'))
B.compile_blueprint(component)
assert component.get_editor_property('status') in (unreal.BlueprintStatus.BS_UP_TO_DATE,unreal.BlueprintStatus.BS_UP_TO_DATE_WITH_WARNINGS)
assert B.add_member_variable(actor,'LastRewardTier',B.get_basic_type_by_name('int'))
B.set_blueprint_variable_category(actor,'LastRewardTier','Slot Result')
B.compile_blueprint(actor)
ed=G.get_graph_editor_by_name(actor,'EventGraph')
done=next(n for n in ed.list_all_nodes() if n.get_class().get_name()=='K2Node_VariableSet' and str(n.get_node_title())=='Set bSpinActive' and pin(n,'bSpinActive').get_pin_value()=='false')
nextpins=list(pin(done,'then').list_connected_pins())
call=ed.add_call_function_node(base+'BP_SlotSystemComponent.BP_SlotSystemComponent_C.EvaluateResult'); assert call
system=ed.add_get_member_variable_node('SlotSystem'); link(pin(system,'SlotSystem'),pin(call,'self'))
angle=ed.add_get_member_variable_node('AnglePerSymbol',component.generated_class().get_path_name()); link(pin(system,'SlotSystem'),pin(angle,'self'))
for i in (1,2,3):
    target=ed.add_get_member_variable_node('TargetAngle'+str(i))
    divide=fn(ed,'Divide_DoubleDouble'); link(pin(target,'TargetAngle'+str(i)),pin(divide,'A')); link(pin(angle,'AnglePerSymbol'),pin(divide,'B'))
    rounded=fn(ed,'Round'); link(pin(divide,'ReturnValue'),pin(rounded,'A'))
    mod=fn(ed,'Percent_IntInt'); link(pin(rounded,'ReturnValue'),pin(mod,'A'))
    # Set the divisor after connection, avoiding promotable-pin reset.
    pin(mod,'B').set_pin_value('4')
    link(pin(mod,'ReturnValue'),pin(call,'Symbol'+str(i)))
store=ed.add_set_member_variable_node('LastRewardTier'); link(pin(call,'RewardTier'),pin(store,'LastRewardTier'))
pin(done,'then').break_pin_links(); link(pin(done,'then'),pin(call,'execute')); link(pin(call,'then'),pin(store,'execute'))
for p in nextpins: link(pin(store,'then'),p)
B.compile_blueprint(actor)
assert actor.get_editor_property('status') in (unreal.BlueprintStatus.BS_UP_TO_DATE,unreal.BlueprintStatus.BS_UP_TO_DATE_WITH_WARNINGS)
for bp in (component,actor): assert unreal.EditorAssetLibrary.save_loaded_asset(bp,False)
unreal.log_warning('SLOT_RESULT_RULES_SAVED tier=0:none,1:pair,2:triple')
