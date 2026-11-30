import unreal

actor_path = '/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor'
system_path = '/Game/SurvivorsTemplate/Blueprints/Slot/BP_SlotSystemComponent'
bp = unreal.EditorAssetLibrary.load_asset(actor_path)
system_bp = unreal.EditorAssetLibrary.load_asset(system_path)
if not bp or not system_bp:
    raise RuntimeError('Slot assetleri bulunamadi')
bel = unreal.BlueprintEditorLibrary
ge = unreal.BlueprintGraphEditor.get_graph_editor_by_name(bp, 'EventGraph')
system_class = system_bp.generated_class().get_path_name()

def pins(node): return list(bel.list_all_pins(node))
def pin(node, name, direction=None):
    ps = [p for p in pins(node) if direction is None or p.get_pin_direction() == direction]
    n = lambda s: str(s).lower().replace(' ', '')
    for p in ps:
        if n(p.get_pin_name()) == n(name) or n(name) in n(p.get_pin_name()): return p
    raise RuntimeError('Pin yok: ' + name)
def inp(node, name): return pin(node, name, unreal.EdGraphPinDirection.EGPD_INPUT)
def out(node, name): return pin(node, name, unreal.EdGraphPinDirection.EGPD_OUTPUT)
def at(node, x, y): node.set_node_pos(unreal.IntPoint(x, y)); return node
def fn(path, x, y): return at(ge.add_call_function_node(path), x, y)
def setv(name, x, y): return at(ge.add_set_member_variable_node(name), x, y)

event = at(ge.add_custom_event_node('SpinFromSystem'), 0, 1600)
slot_get = at(ge.add_get_member_variable_node('SlotSystem'), 250, 1800)
call = fn(system_class + ':Spin', 500, 1600)
out(event, 'then').try_create_connection(inp(call, 'execute'))
out(slot_get, 'SlotSystem').try_create_connection(inp(call, 'self'))

active = setv('bSpinActive', 800, 1600)
inp(active, 'bSpinActive').set_pin_value('true')
elapsed = setv('SpinElapsed', 1050, 1600)
inp(elapsed, 'SpinElapsed').set_pin_value('0.0')
out(call, 'then').try_create_connection(inp(active, 'execute'))
out(active, 'then').try_create_connection(inp(elapsed, 'execute'))

def target_set(index, x, y):
    get = at(ge.add_get_member_variable_node('TargetReel%d' % index, system_class), x, y + 180)
    out(slot_get, 'SlotSystem').try_create_connection(inp(get, 'self'))
    add = fn('/Script/Engine.KismetMathLibrary.Add_IntInt', x + 160, y + 180)
    inp(add, 'B').set_pin_value('8')
    out(get, 'TargetReel%d' % index).try_create_connection(inp(add, 'A'))
    mul = fn('/Script/Engine.KismetMathLibrary.Multiply_IntInt', x + 320, y + 180)
    inp(mul, 'B').set_pin_value('90')
    out(add, 'ReturnValue').try_create_connection(inp(mul, 'A'))
    target = setv('TargetAngle%d' % index, x + 500, y)
    out(mul, 'ReturnValue').try_create_connection(inp(target, 'TargetAngle%d' % index))
    return target

t1 = target_set(1, 1250, 1600)
t2 = target_set(2, 1800, 1600)
t3 = target_set(3, 2350, 1600)
out(elapsed, 'then').try_create_connection(inp(t1, 'execute'))
out(t1, 'then').try_create_connection(inp(t2, 'execute'))
out(t2, 'then').try_create_connection(inp(t3, 'execute'))

bel.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp)
print('SLOT_SYSTEM_BRIDGE_CREATED', actor_path)
