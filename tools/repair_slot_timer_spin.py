import unreal

PATH='/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor'
bp=unreal.EditorAssetLibrary.load_asset(PATH)
if not bp: raise RuntimeError('BP yok')
B=unreal.BlueprintEditorLibrary; G=unreal.BlueprintGraphEditor
ed=G.get_graph_editor_by_name(bp,'EventGraph')

def pins(n): return list(B.list_all_pins(n))
def pin(n,name,d=None):
    for p in pins(n):
        if (d is None or p.get_pin_direction()==d) and str(p.get_pin_name()).lower()==name.lower(): return p
    raise RuntimeError('Pin yok '+name+' on '+n.get_name())
def inp(n,name): return pin(n,name,unreal.EdGraphPinDirection.EGPD_INPUT)
def out(n,name): return pin(n,name,unreal.EdGraphPinDirection.EGPD_OUTPUT)
def pos(n,x,y): n.set_node_pos(unreal.IntPoint(x,y)); return n
def fn(path,x,y): return pos(ed.add_call_function_node(path),x,y)
def setv(name,x,y): return pos(ed.add_set_member_variable_node(name),x,y)
def getv(name,x,y): return pos(ed.add_get_member_variable_node(name),x,y)
def link(a,b):
    if not a.try_create_connection(b): raise RuntimeError('link failed '+str(a.get_pin_name())+' -> '+str(b.get_pin_name()))
def exec_link(a,b): link(out(a,'then'),inp(b,'execute'))

# Remove polling completely.
tick=ed.find_event_node('ReceiveTick')
if tick: ed.remove_nodes([tick])

begin=ed.find_event_node('ReceiveBeginPlay')
if not begin: raise RuntimeError('BeginPlay yok')
out(begin,'then').break_pin_links()

# Event-driven callback used by the non-looping timer.
step=None
for n in ed.list_all_nodes():
    try:
        if str(n.get_node_title())=='SpinTimerStep': step=n
    except: pass
if not step: step=pos(ed.add_custom_event_node('SpinTimerStep'),0,1800)

# BeginPlay: initialize one deterministic spin request and arm timer.
active=setv('bSpinActive',0,0); inp(active,'bSpinActive').set_pin_value('true')
elapsed=setv('SpinElapsed',220,0); inp(elapsed,'SpinElapsed').set_pin_value('0.0')
def random_angle(x,y):
    r=fn('/Script/Engine.KismetMathLibrary.RandomIntegerInRange',x,y)
    inp(r,'Min').set_pin_value('8'); inp(r,'Max').set_pin_value('19')
    m=fn('/Script/Engine.KismetMathLibrary.Multiply_IntInt',x+160,y)
    inp(m,'B').set_pin_value('90'); link(out(r,'ReturnValue'),inp(m,'A'))
    return m
targets=[]
for i,name in enumerate(('TargetAngle1','TargetAngle2','TargetAngle3')):
    s=setv(name,520+i*260,0); link(out(random_angle(360+i*260,160),'ReturnValue'),inp(s,name)); targets.append(s)
timer0=fn('/Script/Engine.KismetSystemLibrary.K2_SetTimerDelegate',1450,0)
inp(timer0,'Time').set_pin_value('0.02'); inp(timer0,'bLooping').set_pin_value('false')
link(out(step,'OutputDelegate'),inp(timer0,'Delegate'))
exec_link(begin,active); exec_link(active,elapsed)
for a,b in zip([elapsed]+targets,targets+[timer0]): exec_link(a,b)

# Step: elapsed += 0.02, alpha = clamp(elapsed / duration).
add=fn('/Script/Engine.KismetMathLibrary.Add_DoubleDouble',300,1800)
link(out(getv('SpinElapsed',80,2050),'SpinElapsed'),inp(add,'A')); inp(add,'B').set_pin_value('0.02')
set_elapsed=setv('SpinElapsed',520,1800); link(out(add,'ReturnValue'),inp(set_elapsed,'SpinElapsed')); link(out(step,'then'),inp(set_elapsed,'execute'))
div=fn('/Script/Engine.KismetMathLibrary.Divide_DoubleDouble',760,1800)
link(out(add,'ReturnValue'),inp(div,'A')); link(out(getv('SpinDuration',650,2080),'SpinDuration'),inp(div,'B'))
clamp=fn('/Script/Engine.KismetMathLibrary.FClamp',990,1800); link(out(div,'ReturnValue'),inp(clamp,'Value')); inp(clamp,'Min').set_pin_value('0.0'); inp(clamp,'Max').set_pin_value('1.0')

rot_nodes=[]
for i,(pivot,target,x) in enumerate((('ReelPivot_1','TargetAngle1',1240),('ReelPivot_2','TargetAngle2',1240),('ReelPivot_3','TargetAngle3',1240))):
    mul=fn('/Script/Engine.KismetMathLibrary.Multiply_DoubleDouble',x,1800+i*260)
    link(out(getv(target,x-220,2180+i*260),target),inp(mul,'A')); link(out(clamp,'ReturnValue'),inp(mul,'B'))
    make=fn('/Script/Engine.KismetMathLibrary.MakeRotator',x+240,1800+i*260); link(out(mul,'ReturnValue'),inp(make,'Roll'))
    sr=fn('/Script/Engine.SceneComponent.K2_SetRelativeRotation',x+520,1800+i*260)
    link(out(getv(pivot,x-220,2360+i*260),pivot),inp(sr,'self')); link(out(make,'ReturnValue'),inp(sr,'NewRotation')); rot_nodes.append(sr)
exec_link(set_elapsed,rot_nodes[0]); exec_link(rot_nodes[0],rot_nodes[1]); exec_link(rot_nodes[1],rot_nodes[2])

done=fn('/Script/Engine.KismetMathLibrary.GreaterEqual_DoubleDouble',1800,2650); link(out(clamp,'ReturnValue'),inp(done,'A')); inp(done,'B').set_pin_value('1.0')
branch=pos(ed.add_branch_node(),2050,1800); exec_link(rot_nodes[2],branch); link(out(done,'ReturnValue'),inp(branch,'Condition'))
finished=setv('bSpinActive',2350,1700); inp(finished,'bSpinActive').set_pin_value('false'); link(out(branch,'then'),inp(finished,'execute'))
timer_next=fn('/Script/Engine.KismetSystemLibrary.K2_SetTimerDelegate',2350,2050); inp(timer_next,'Time').set_pin_value('0.02'); inp(timer_next,'bLooping').set_pin_value('false'); link(out(step,'OutputDelegate'),inp(timer_next,'Delegate')); link(out(branch,'else'),inp(timer_next,'execute'))

B.compile_blueprint(bp)
if not unreal.EditorAssetLibrary.save_loaded_asset(bp): raise RuntimeError('save failed')
print('SLOT_TIMER_SPIN_REPAIRED_NO_TICK')
