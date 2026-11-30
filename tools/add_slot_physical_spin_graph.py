import unreal

PATH = '/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor'
bp = unreal.EditorAssetLibrary.load_asset(PATH)
if not bp:
    raise RuntimeError('BP_PhysicalSlotActor bulunamadi')
bel = unreal.BlueprintEditorLibrary
ge = unreal.BlueprintGraphEditor.get_graph_editor_by_name(bp, 'EventGraph')
if not ge:
    raise RuntimeError('EventGraph bulunamadi')

real = bel.get_basic_type_by_name('real')
boolean = bel.get_basic_type_by_name('bool')
for name, typ in (('bSpinActive', boolean), ('SpinElapsed', real),
                  ('TargetAngle1', real), ('TargetAngle2', real), ('TargetAngle3', real)):
    if not bel.get_member_variable_type(bp, name):
        bel.add_member_variable(bp, name, typ)
        bel.set_blueprint_variable_category(bp, name, 'Physical Slot Spin')
bel.compile_blueprint(bp)

def pins(node):
    return list(bel.list_all_pins(node))

def pin(node, name, direction=None):
    ps = [p for p in pins(node) if direction is None or p.get_pin_direction() == direction]
    norm = lambda s: str(s).lower().replace(' ', '')
    for p in ps:
        if norm(p.get_pin_name()) == norm(name) or norm(name) in norm(p.get_pin_name()):
            return p
    raise RuntimeError('Pin bulunamadi: ' + name)

def inp(node, name):
    return pin(node, name, unreal.EdGraphPinDirection.EGPD_INPUT)

def out(node, name):
    return pin(node, name, unreal.EdGraphPinDirection.EGPD_OUTPUT)

def at(node, x, y):
    node.set_node_pos(unreal.IntPoint(x, y))
    return node

def set_var(name, x, y):
    return at(ge.add_set_member_variable_node(name), x, y)

def get_var(name, x, y):
    return at(ge.add_get_member_variable_node(name), x, y)

def fn(path, x, y):
    node = ge.add_call_function_node(path)
    if not node:
        raise RuntimeError('Function node olusturulamadi: ' + path)
    return at(node, x, y)

def connect_exec(a, b):
    if not out(a, 'then').try_create_connection(inp(b, 'execute')):
        raise RuntimeError('Exec baglantisi kurulamadi')

def random_angle(x, y):
    rnd = fn('/Script/Engine.KismetMathLibrary.RandomIntegerInRange', x, y)
    inp(rnd, 'Min').set_pin_value('8')
    inp(rnd, 'Max').set_pin_value('19')
    mul = fn('/Script/Engine.KismetMathLibrary.Multiply_IntInt', x + 180, y)
    inp(mul, 'B').set_pin_value('90')
    out(rnd, 'ReturnValue').try_create_connection(inp(mul, 'A'))
    return mul

start = at(ge.add_custom_event_node('StartSpin'), 0, 0)
active = set_var('bSpinActive', 300, 0)
inp(active, 'bSpinActive').set_pin_value('true')
elapsed = set_var('SpinElapsed', 520, 0)
inp(elapsed, 'SpinElapsed').set_pin_value('0.0')
a1 = random_angle(300, 180)
t1 = set_var('TargetAngle1', 760, 0)
a2 = random_angle(620, 260)
t2 = set_var('TargetAngle2', 1000, 0)
a3 = random_angle(940, 340)
t3 = set_var('TargetAngle3', 1240, 0)
connect_exec(start, active)
connect_exec(active, elapsed)
connect_exec(elapsed, t1)
connect_exec(t1, t2)
connect_exec(t2, t3)
out(a1, 'ReturnValue').try_create_connection(inp(t1, 'TargetAngle1'))
out(a2, 'ReturnValue').try_create_connection(inp(t2, 'TargetAngle2'))
out(a3, 'ReturnValue').try_create_connection(inp(t3, 'TargetAngle3'))

tick = ge.find_event_node('ReceiveTick')
if not tick:
    tick = ge.create_node_from_name('AddEvent|EventTick', unreal.Vector2D(0, 700), [])
tick = at(tick, 0, 700)
branch = at(ge.add_branch_node(), 280, 700)
connect_exec(tick, branch)
out(get_var('bSpinActive', 80, 900), 'bSpinActive').try_create_connection(inp(branch, 'Condition'))

add = fn('/Script/Engine.KismetMathLibrary.Add_DoubleDouble', 520, 700)
out(get_var('SpinElapsed', 350, 900), 'SpinElapsed').try_create_connection(inp(add, 'A'))
out(tick, 'DeltaSeconds').try_create_connection(inp(add, 'B'))
set_elapsed = set_var('SpinElapsed', 760, 700)
connect_exec(branch, set_elapsed)
out(add, 'ReturnValue').try_create_connection(inp(set_elapsed, 'SpinElapsed'))
div = fn('/Script/Engine.KismetMathLibrary.Divide_DoubleDouble', 980, 700)
out(add, 'ReturnValue').try_create_connection(inp(div, 'A'))
out(get_var('SpinDuration', 820, 900), 'SpinDuration').try_create_connection(inp(div, 'B'))
clamp = fn('/Script/Engine.KismetMathLibrary.FClamp', 1210, 700)
out(div, 'ReturnValue').try_create_connection(inp(clamp, 'Value'))
inp(clamp, 'Min').set_pin_value('0.0')
inp(clamp, 'Max').set_pin_value('1.0')

def set_pivot_rotation(pivot_name, target_name, x, y):
    mul = fn('/Script/Engine.KismetMathLibrary.Multiply_DoubleDouble', x, y)
    out(get_var(target_name, x - 180, y + 160), target_name).try_create_connection(inp(mul, 'A'))
    out(clamp, 'ReturnValue').try_create_connection(inp(mul, 'B'))
    make = fn('/Script/Engine.KismetMathLibrary.MakeRotator', x + 230, y)
    out(mul, 'ReturnValue').try_create_connection(inp(make, 'Roll'))
    set_rot = fn('/Script/Engine.SceneComponent.K2_SetRelativeRotation', x + 520, y)
    connect_exec(set_elapsed, set_rot)
    out(get_var(pivot_name, x - 180, y + 330), pivot_name).try_create_connection(inp(set_rot, 'self'))
    out(make, 'ReturnValue').try_create_connection(inp(set_rot, 'NewRotation'))
    return set_rot

r1 = set_pivot_rotation('ReelPivot_1', 'TargetAngle1', 1450, 500)
r2 = set_pivot_rotation('ReelPivot_2', 'TargetAngle2', 1450, 760)
r3 = set_pivot_rotation('ReelPivot_3', 'TargetAngle3', 1450, 1020)
done = fn('/Script/Engine.KismetMathLibrary.GreaterEqual_DoubleDouble', 1450, 1260)
out(clamp, 'ReturnValue').try_create_connection(inp(done, 'A'))
inp(done, 'B').set_pin_value('1.0')
done_branch = at(ge.add_branch_node(), 1700, 700)
connect_exec(r3, done_branch)
out(done, 'ReturnValue').try_create_connection(inp(done_branch, 'Condition'))
clear = set_var('bSpinActive', 1950, 650)
inp(clear, 'bSpinActive').set_pin_value('false')
connect_exec(done_branch, clear)

bel.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp)
print('SLOT_PHYSICAL_SPIN_GRAPH_CREATED', PATH)
