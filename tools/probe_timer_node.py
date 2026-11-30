import unreal
bp=unreal.EditorAssetLibrary.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor')
ed=unreal.BlueprintGraphEditor.get_graph_editor_by_name(bp,'EventGraph')
n=ed.add_call_function_node('/Script/Engine.KismetSystemLibrary.K2_SetTimerDelegate')
raise RuntimeError('TIMER_PINS '+str([(str(p.get_pin_name()),str(p.get_pin_direction())) for p in unreal.BlueprintEditorLibrary.list_all_pins(n)]))
