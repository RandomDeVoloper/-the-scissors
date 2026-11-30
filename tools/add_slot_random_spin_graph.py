import unreal

PATH = '/Game/SurvivorsTemplate/Blueprints/Slot/BP_SlotSystemComponent'
bp = unreal.EditorAssetLibrary.load_asset(PATH)
if not bp:
    raise RuntimeError('BP_SlotSystemComponent bulunamadi')

bel = unreal.BlueprintEditorLibrary
ge = unreal.BlueprintGraphEditor.get_graph_editor_by_name(bp, 'EventGraph')
if not ge:
    raise RuntimeError('EventGraph bulunamadi')

for name in ('TargetReel1', 'TargetReel2', 'TargetReel3'):
    if not bel.get_member_variable_type(bp, name):
        bel.add_member_variable(bp, name, bel.get_basic_type_by_name('int'))
        bel.set_blueprint_variable_category(bp, name, 'Spin Result')

bel.compile_blueprint(bp)

def pins(node):
    return list(bel.list_all_pins(node))

def pin(node, name, direction=None):
    candidates = [p for p in pins(node) if direction is None or p.get_pin_direction() == direction]
    norm = lambda s: str(s).lower().replace(' ', '')
    for p in candidates:
        if norm(p.get_pin_name()) == norm(name):
            return p
    for p in candidates:
        if norm(name) in norm(p.get_pin_name()):
            return p
    raise RuntimeError('Pin bulunamadi: ' + name)

def exec_in(node):
    return pin(node, 'execute', unreal.EdGraphPinDirection.EGPD_INPUT)

def then(node):
    return pin(node, 'then', unreal.EdGraphPinDirection.EGPD_OUTPUT)

def at(node, x, y):
    node.set_node_pos(unreal.IntPoint(x, y))
    return node

def set_var(name, x, y):
    return at(ge.add_set_member_variable_node(name), x, y)

def random_node(x, y):
    n = at(ge.add_call_function_node('/Script/Engine.KismetMathLibrary.RandomIntegerInRange'), x, y)
    pin(n, 'Min', unreal.EdGraphPinDirection.EGPD_INPUT).set_pin_value('0')
    pin(n, 'Max', unreal.EdGraphPinDirection.EGPD_INPUT).set_pin_value('3')
    return n

spin = at(ge.add_custom_event_node('Spin'), 0, 0)
set_busy = set_var('bSpinInProgress', 300, 0)
pin(set_busy, 'bSpinInProgress', unreal.EdGraphPinDirection.EGPD_INPUT).set_pin_value('true')
r1 = random_node(300, 180)
s1 = set_var('TargetReel1', 600, 0)
r2 = random_node(600, 180)
s2 = set_var('TargetReel2', 900, 0)
r3 = random_node(900, 180)
s3 = set_var('TargetReel3', 1200, 0)

then(spin).try_create_connection(exec_in(set_busy))
then(set_busy).try_create_connection(exec_in(s1))
then(s1).try_create_connection(exec_in(s2))
then(s2).try_create_connection(exec_in(s3))
pin(r1, 'ReturnValue', unreal.EdGraphPinDirection.EGPD_OUTPUT).try_create_connection(pin(s1, 'TargetReel1', unreal.EdGraphPinDirection.EGPD_INPUT))
pin(r2, 'ReturnValue', unreal.EdGraphPinDirection.EGPD_OUTPUT).try_create_connection(pin(s2, 'TargetReel2', unreal.EdGraphPinDirection.EGPD_INPUT))
pin(r3, 'ReturnValue', unreal.EdGraphPinDirection.EGPD_OUTPUT).try_create_connection(pin(s3, 'TargetReel3', unreal.EdGraphPinDirection.EGPD_INPUT))

complete = at(ge.add_custom_event_node('CompleteSpin'), 0, 500)
clear_busy = set_var('bSpinInProgress', 350, 500)
pin(clear_busy, 'bSpinInProgress', unreal.EdGraphPinDirection.EGPD_INPUT).set_pin_value('false')
then(complete).try_create_connection(exec_in(clear_busy))

bel.compile_blueprint(bp)
unreal.EditorAssetLibrary.save_loaded_asset(bp)
print('SLOT_RANDOM_GRAPH_CREATED', PATH)
