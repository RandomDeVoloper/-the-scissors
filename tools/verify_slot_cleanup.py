import unreal, pathlib, shutil, datetime
B=unreal.BlueprintEditorLibrary; G=unreal.BlueprintGraphEditor
base='/Game/SurvivorsTemplate/Blueprints/Slot/'
actor=unreal.load_asset(base+'BP_PhysicalSlotActor')
ed=G.get_graph_editor_by_name(actor,'EventGraph'); ns=list(ed.list_all_nodes())
def pin(n,name): return next(p for p in B.list_all_pins(n) if str(p.get_pin_name())==name)
titles=[str(n.get_node_title()) for n in ns]
assert 'StartSpin' not in titles and 'SpinFromSystem' not in titles and 'Event Tick' not in titles
request=next(n for n in ns if str(n.get_node_title())=='Event RequestSpin')
assert len(pin(request,'then').list_connected_pins())==1
rotations=[n for n in ns if 'Apply Reel Rotation' in str(n.get_node_title()) or 'ApplyReelRotation' in str(n.get_node_title())]
assert len(rotations)==3,str(titles)
for n in rotations:
    for p in ('execute','Pivot','TargetAngle','Alpha'): assert pin(n,p).list_connected_pins(),p
timers=[n for n in ns if str(n.get_node_title())=='Set Timer by Event']
assert len(timers)==3,str(titles)
for n in timers:
    assert pin(n,'execute').list_connected_pins() and pin(n,'Delegate').list_connected_pins()
for n in ns: assert 'DynamicCast' not in n.get_class().get_name()
cdo=unreal.get_default_object(actor.generated_class())
assert cdo.get_editor_property('bAutoRepeatSpin')
component=unreal.load_asset(base+'BP_SlotSystemComponent')
ce=G.get_graph_editor_by_name(component,'EventGraph')
tick=ce.find_event_node('ReceiveTick')
if tick:
    assert not pin(tick,'then').list_connected_pins(),'Connected component Tick requires separate review'
    root=pathlib.Path('C:/Users/Niyazi/-the-scissors'); backup=root/'Saved/SlotBackups'/datetime.datetime.now().strftime('%Y%m%d_%H%M%S'); backup.mkdir(parents=True)
    shutil.copy2(root/'Content/SurvivorsTemplate/Blueprints/Slot/BP_SlotSystemComponent.uasset',backup)
    ce.remove_nodes([tick]); B.compile_blueprint(component)
    assert component.get_editor_property('status') in (unreal.BlueprintStatus.BS_UP_TO_DATE,unreal.BlueprintStatus.BS_UP_TO_DATE_WITH_WARNINGS)
    assert unreal.EditorAssetLibrary.save_loaded_asset(component,False)
unreal.log_warning('SLOT_PERSISTED_CHECK_PASS nodes='+str(len(ns))+' reels=3 timers=3 no_tick_cast=true repeat=true')
