import unreal

path = '/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor'
bp = unreal.EditorAssetLibrary.load_asset(path)
if not bp:
    raise RuntimeError('BP_PhysicalSlotActor bulunamadi')
bel = unreal.BlueprintEditorLibrary
ge = unreal.BlueprintGraphEditor.get_graph_editor_by_name(bp, 'EventGraph')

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
def setv(name, x, y): return at(ge.add_set_member_variable_node(name), x, y)
def fn(path, x, y): return at(ge.add_call_function_node(path), x, y)

begin = ge.find_event_node('ReceiveBeginPlay')
if not begin:
    raise RuntimeError('BeginPlay bulunamadi')

active = setv('bSpinActive', 0, 3000)
inp(active, 'bSpinActive').set_pin_value('true')
elapsed = setv('SpinElapsed', 250, 3000)
inp(elapsed, 'SpinElapsed').set_pin_value('0.0')

def angle(x, y):
    r = fn('/Script/Engine.KismetMathLibrary.RandomIntegerInRange', x, y)
    inp(r, 'Min').set_pin_value('8')
    inp(r, 'Max').set_pin_value('19')
    m = fn('/Script/Engine.KismetMathLibrary.Multiply_IntInt', x + 150, y)
    inp(m, 'B').set_pin_value('90')
    out(r, 'ReturnValue').try_create_connection(inp(m, 'A'))
    return m

def target(name, x, y):
    s = setv(name, x, y)
    out(angle(x - 100, y + 220), 'ReturnValue').try_create_connection(inp(s, name))
    return s

t1 = target('TargetAngle1', 550, 3000)
t2 = target('TargetAngle2', 850, 3000)
t3 = target('TargetAngle3', 1150, 3000)
out(begin, 'then').try_create_connection(inp(active, 'execute'))
out(active, 'then').try_create_connection(inp(elapsed, 'execute'))
out(elapsed, 'then').try_create_connection(inp(t1, 'execute'))
out(t1, 'then').try_create_connection(inp(t2, 'execute'))
out(t2, 'then').try_create_connection(inp(t3, 'execute'))

bel.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp)
print('BEGINPLAY_PHYSICAL_SPIN_FORCED', path)
