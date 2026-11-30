import unreal

PATH = '/Game/SurvivorsTemplate/Blueprints/Slot/BP_SlotSystemComponent'
bp = unreal.EditorAssetLibrary.load_asset(PATH)
if not bp:
    raise RuntimeError('BP_SlotSystemComponent bulunamadi')
B = unreal.BlueprintEditorLibrary
G = unreal.BlueprintGraphEditor
if 'RequestSpin' in [str(x) for x in B.list_graph_names(bp)]:
    print('REQUEST_SPIN_ALREADY_EXISTS')
    raise SystemExit
ed = G.create_and_edit_function_graph(bp, 'RequestSpin')
if not ed:
    raise RuntimeError('RequestSpin function graph olusturulamadi')
for name in ('TargetReel1', 'TargetReel2', 'TargetReel3'):
    if not B.get_member_variable_type(bp, name):
        B.add_member_variable(bp, name, B.get_basic_type_by_name('int'))

def pins(n): return list(B.list_all_pins(n))
def pin(n, name, direction=None):
    for p in pins(n):
        if (direction is None or p.get_pin_direction() == direction) and str(p.get_pin_name()).lower() == name.lower(): return p
    raise RuntimeError('Pin yok: ' + name)
def fn(path,x,y):
    n=ed.add_call_function_node(path); n.set_node_pos(unreal.IntPoint(x,y)); return n
def setv(name,x,y):
    n=ed.add_set_member_variable_node(name); n.set_node_pos(unreal.IntPoint(x,y)); return n
entry = [n for n in ed.list_all_nodes() if n.get_class().get_name() == 'K2Node_FunctionEntry'][0]
pending = pin(entry, 'then', unreal.EdGraphPinDirection.EGPD_OUTPUT)
for i,name in enumerate(('TargetReel1','TargetReel2','TargetReel3')):
    rnd=fn('/Script/Engine.KismetMathLibrary.RandomIntegerInRange',300+i*350,0)
    pin(rnd,'Min',unreal.EdGraphPinDirection.EGPD_INPUT).set_pin_value('0')
    pin(rnd,'Max',unreal.EdGraphPinDirection.EGPD_INPUT).set_pin_value('3')
    st=setv(name,550+i*350,0)
    if not pending.try_create_connection(pin(st,'execute',unreal.EdGraphPinDirection.EGPD_INPUT)): raise RuntimeError('exec link')
    if not pin(rnd,'ReturnValue',unreal.EdGraphPinDirection.EGPD_OUTPUT).try_create_connection(pin(st,name,unreal.EdGraphPinDirection.EGPD_INPUT)): raise RuntimeError('value link')
    pending=pin(st,'then',unreal.EdGraphPinDirection.EGPD_OUTPUT)
B.compile_blueprint(bp)
if not unreal.EditorAssetLibrary.save_loaded_asset(bp): raise RuntimeError('save failed')
print('REQUEST_SPIN_FUNCTION_READY')
