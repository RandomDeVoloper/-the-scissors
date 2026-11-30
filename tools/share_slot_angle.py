import unreal, pathlib, shutil, datetime
B=unreal.BlueprintEditorLibrary
root=pathlib.Path('C:/Users/Niyazi/-the-scissors')
path='/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor'
bp=unreal.load_asset(path)
ed=unreal.BlueprintGraphEditor.get_graph_editor_by_name(bp,'EventGraph')
def pin(n,name): return next(p for p in B.list_all_pins(n) if str(p.get_pin_name())==name)
system=unreal.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BP_SlotSystemComponent')
targets=[n for n in ed.list_all_nodes() if 'LiteralInt' in str(n.get_node_title()) and str(pin(n,'Value').get_pin_value())=='90']
assert targets,'No 90 literals found'
backup=root/'Saved/SlotBackups'/datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
backup.mkdir(parents=True)
shutil.copy2(root/'Content/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor.uasset',backup)
source=ed.add_get_member_variable_node('SlotSystem')
angle=ed.add_get_member_variable_node('AnglePerSymbol',system.generated_class().get_path_name())
assert pin(source,'SlotSystem').try_create_connection(pin(angle,'self'))
# Existing target operators are integers; explicitly convert the component's angle if needed.
value=pin(angle,'AnglePerSymbol')
if 'int' not in str(value.get_pin_type_display_string()).lower():
    conv=ed.add_call_function_node('/Script/Engine.KismetMathLibrary.FTrunc')
    assert value.try_create_connection(pin(conv,'A'))
    value=pin(conv,'ReturnValue')
count=0
for n in targets:
    output=pin(n,'ReturnValue')
    consumers=list(output.list_connected_pins())
    output.break_pin_links()
    for dest in consumers:
        assert value.try_create_connection(dest)
        count+=1
ed.remove_nodes(targets)
B.compile_blueprint(bp)
assert bp.get_editor_property('status') in (unreal.BlueprintStatus.BS_UP_TO_DATE,unreal.BlueprintStatus.BS_UP_TO_DATE_WITH_WARNINGS)
assert unreal.EditorAssetLibrary.save_loaded_asset(bp,False)
unreal.log_warning('SHARED_ANGLE_SAVED removed='+str(len(targets))+' connections='+str(count))
