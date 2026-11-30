import unreal

path = '/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor'
bp = unreal.EditorAssetLibrary.load_asset(path)
if not bp:
    raise RuntimeError('BP_PhysicalSlotActor bulunamadi')
bel = unreal.BlueprintEditorLibrary
ge = unreal.BlueprintGraphEditor.get_graph_editor_by_name(bp, 'EventGraph')
if not ge:
    raise RuntimeError('EventGraph bulunamadi')

if not bel.get_member_variable_type(bp, 'bAutoSpinOnBeginPlay'):
    bel.add_member_variable(bp, 'bAutoSpinOnBeginPlay', bel.get_basic_type_by_name('bool'))
    bel.set_blueprint_variable_category(bp, 'bAutoSpinOnBeginPlay', 'Physical Slot Spin')
    bel.set_blueprint_variable_instance_editable(bp, 'bAutoSpinOnBeginPlay', True)
bel.compile_blueprint(bp)
cdo = unreal.get_default_object(bp.generated_class())
cdo.set_editor_property('bAutoSpinOnBeginPlay', True)

def pins(node): return list(bel.list_all_pins(node))
def pin(node, name, direction=None):
    ps = [p for p in pins(node) if direction is None or p.get_pin_direction() == direction]
    n = lambda s: str(s).lower().replace(' ', '')
    for p in ps:
        if n(p.get_pin_name()) == n(name) or n(name) in n(p.get_pin_name()): return p
    raise RuntimeError('Pin bulunamadi: ' + name)
def inp(node, name): return pin(node, name, unreal.EdGraphPinDirection.EGPD_INPUT)
def out(node, name): return pin(node, name, unreal.EdGraphPinDirection.EGPD_OUTPUT)
def at(node, x, y): node.set_node_pos(unreal.IntPoint(x, y)); return node

begin = ge.find_event_node('ReceiveBeginPlay')
if not begin:
    begin = ge.create_node_from_name('AddEvent|EventBeginPlay', unreal.Vector2D(0, 2300), [])
branch = at(ge.add_branch_node(), 300, 2300)
out(begin, 'then').try_create_connection(inp(branch, 'execute'))
get_auto = at(ge.add_get_member_variable_node('bAutoSpinOnBeginPlay'), 80, 2500)
out(get_auto, 'bAutoSpinOnBeginPlay').try_create_connection(inp(branch, 'Condition'))

call = ge.add_call_function_node(bp.generated_class().get_path_name() + ':SpinFromSystem')
if not call:
    raise RuntimeError('SpinFromSystem call node olusturulamadi')
call = at(call, 600, 2300)
out(branch, 'then').try_create_connection(inp(call, 'execute'))

bel.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp)
print('SLOT_AUTOTEST_ADDED', path)
