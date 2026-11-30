import unreal, pathlib, shutil, datetime
B=unreal.BlueprintEditorLibrary; G=unreal.BlueprintGraphEditor
path='/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor'
bp=unreal.load_asset(path); ed=G.get_graph_editor_by_name(bp,'EventGraph')
root=pathlib.Path('C:/Users/Niyazi/-the-scissors')
backup=root/'Saved/SlotBackups'/datetime.datetime.now().strftime('%Y%m%d_%H%M%S'); backup.mkdir(parents=True)
shutil.copy2(root/'Content/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor.uasset',backup)
def pin(n,s): return next(p for p in B.list_all_pins(n) if str(p.get_pin_name())==s)
def link(a,b): assert a.try_create_connection(b)
def source(n,s):
    links=list(pin(n,s).list_connected_pins()); assert len(links)==1
    return links[0]
assert 'ApplyReelRotation' not in [str(g) for g in B.list_graph_names(bp)]
f=G.create_and_edit_function_graph(bp,'ApplyReelRotation')
t=unreal.EdGraphPinType(); t.import_text('(PinCategory="object",PinSubCategoryObject="/Script/CoreUObject.Class\'/Script/Engine.SceneComponent\'")')
assert f.add_graph_input_parameter('Pivot',t,'')
for name in ('TargetAngle','Alpha'): assert f.add_graph_input_parameter(name,B.get_basic_type_by_name('real'),'0.0')
entry=next(n for n in f.list_all_nodes() if n.get_class().get_name()=='K2Node_FunctionEntry')
mul=f.add_call_function_node('/Script/Engine.KismetMathLibrary.Multiply_DoubleDouble')
link(pin(entry,'TargetAngle'),pin(mul,'A')); link(pin(entry,'Alpha'),pin(mul,'B'))
make=f.add_call_function_node('/Script/Engine.KismetMathLibrary.MakeRotator')
link(pin(mul,'ReturnValue'),pin(make,'Roll'))
rot=f.add_call_function_node('/Script/Engine.SceneComponent.K2_SetRelativeRotation')
link(f.find_graph_entry_pin(),pin(rot,'execute')); link(pin(entry,'Pivot'),pin(rot,'self')); link(pin(make,'ReturnValue'),pin(rot,'NewRotation'))
B.compile_blueprint(bp)
replaced=0
for n in list(ed.list_all_nodes()):
    if str(n.get_node_title())!='Set Relative Rotation': continue
    make=source(n,'NewRotation').get_owning_node()
    mul=source(make,'Roll').get_owning_node()
    args=[source(n,'self'),source(mul,'A'),source(mul,'B')]
    incoming=list(pin(n,'execute').list_connected_pins()); outgoing=list(pin(n,'then').list_connected_pins())
    call=ed.add_call_function_node(path+'.BP_PhysicalSlotActor_C.ApplyReelRotation'); assert call
    pin(n,'execute').break_pin_links(); pin(n,'then').break_pin_links()
    for p,name in zip(args,('Pivot','TargetAngle','Alpha')): link(p,pin(call,name))
    for p in incoming: link(p,pin(call,'execute'))
    for p in outgoing: link(pin(call,'then'),p)
    ed.remove_nodes([n,make,mul]); replaced+=1
settings=[('SpinUpdateInterval','real',0.02),('MinSpinSteps','int',8),('MaxSpinSteps','int',19)]
getters={}
for name,typ,value in settings:
    assert B.add_member_variable(bp,name,B.get_basic_type_by_name(typ))
    B.set_blueprint_variable_category(bp,name,'Slot Settings')
    getters[name]=ed.add_get_member_variable_node(name)
B.compile_blueprint(bp)
for n in list(ed.list_all_nodes()):
    title=str(n.get_node_title())
    if title=='RandomIntegerInRange' and str(pin(n,'Min').get_pin_value())=='8' and str(pin(n,'Max').get_pin_value())=='19':
        link(pin(getters['MinSpinSteps'],'MinSpinSteps'),pin(n,'Min')); link(pin(getters['MaxSpinSteps'],'MaxSpinSteps'),pin(n,'Max'))
    if title=='Set Timer by Event' and not pin(n,'Time').list_connected_pins() and abs(float(pin(n,'Time').get_pin_value())-0.02)<0.00001:
        link(pin(getters['SpinUpdateInterval'],'SpinUpdateInterval'),pin(n,'Time'))
    if title=='float + float' and str(pin(n,'B').get_pin_value())=='0.02':
        link(pin(getters['SpinUpdateInterval'],'SpinUpdateInterval'),pin(n,'B'))
B.compile_blueprint(bp)
assert bp.get_editor_property('status') in (unreal.BlueprintStatus.BS_UP_TO_DATE,unreal.BlueprintStatus.BS_UP_TO_DATE_WITH_WARNINGS)
cdo=unreal.get_default_object(bp.generated_class())
for name,typ,value in settings: cdo.set_editor_property(name,value)
assert unreal.EditorAssetLibrary.save_loaded_asset(bp,False)
unreal.log_warning('SLOT_MODULAR_SAVED rotation_chains='+str(replaced))
