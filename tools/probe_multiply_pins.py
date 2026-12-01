"""B pin durumunu ve set_pin_value'nun tutup tutmadığını test eder."""
import unreal
bp = unreal.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor')
B = unreal.BlueprintEditorLibrary
ed = unreal.BlueprintGraphEditor.get_graph_editor_by_name(bp, 'EventGraph')

for n in ed.list_all_nodes():
    if str(n.get_node_title()) != 'int * int':
        continue
    for p in B.list_all_pins(n):
        nm = str(p.get_pin_name())
        connected = len(list(p.list_connected_pins()))
        val = p.get_pin_value()
        unreal.log_warning(f'  PIN {nm} connected={connected} val={repr(val)}')
        if nm == 'B' and connected == 0:
            p.set_pin_value('90')
            unreal.log_warning(f'  B after set_pin_value: {repr(p.get_pin_value())}')
