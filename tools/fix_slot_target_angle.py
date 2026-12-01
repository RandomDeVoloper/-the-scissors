"""
fix_slot_target_angle.py
------------------------
Tüm 3 int*int node'unun B pinini besleyen sahte Truncate(0.0) node'unu
keser ve yerine MakeLiteral_Integer(90) bağlar.
Böylece TargetAngle = random(8..19) * 90 derece olur (720°–1710°).

Editor AÇIK iken Python Console'dan çalıştır:
  exec(open("C:/Users/Niyazi/-the-scissors/tools/fix_slot_target_angle.py").read())
"""
import unreal, pathlib, shutil, datetime

PATH = '/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor'
root = pathlib.Path('C:/Users/Niyazi/-the-scissors')

bp = unreal.load_asset(PATH)
assert bp, 'BP yüklenemedi'
B  = unreal.BlueprintEditorLibrary
G  = unreal.BlueprintGraphEditor
ed = G.get_graph_editor_by_name(bp, 'EventGraph')
assert ed, 'EventGraph bulunamadı'

# ── Yedek ──────────────────────────────────────────────────────────────────
backup = root / 'Saved/SlotBackups' / datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
backup.mkdir(parents=True)
shutil.copy2(root / 'Content/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor.uasset', backup)

def all_pins(node):
    return list(B.list_all_pins(node))

def get_pin(node, name):
    for p in all_pins(node):
        if str(p.get_pin_name()) == name:
            return p
    return None

def link(src, dst):
    assert src.try_create_connection(dst), \
        f'Bağlantı başarısız: {src.get_pin_name()} -> {dst.get_pin_name()}'

# ── int*int node'larını ve B pinlerini topla ────────────────────────────────
mul_b_pins = []
for n in ed.list_all_nodes():
    if str(n.get_node_title()) == 'int * int':
        b = get_pin(n, 'B')
        assert b, f'int*int node\'unda B pini yok: {n.get_name()}'
        mul_b_pins.append((n, b))

assert len(mul_b_pins) == 3, \
    f'3 int*int node beklendi, {len(mul_b_pins)} bulundu'

# ── Truncate node'unu bul ve B bağlantılarını kes ──────────────────────────
truncate_nodes_found = set()
for mul_node, b_pin in mul_b_pins:
    for src_pin in list(b_pin.list_connected_pins()):
        truncate_nodes_found.add(src_pin.get_owning_node())
    b_pin.break_pin_links()

unreal.log_warning(f'B baglantilari kesildi, truncate_nodes={len(truncate_nodes_found)}')

# Truncate node'larını sil (grafı temizle)
if truncate_nodes_found:
    ed.remove_nodes(list(truncate_nodes_found))
    unreal.log_warning('Truncate node silindi')

# ── MakeLiteral_Integer(90) node'u ekle ve tüm B pinlerine bağla ───────────
lit = ed.add_call_function_node('/Script/Engine.KismetMathLibrary.MakeLiteral_Integer')
assert lit, 'MakeLiteral_Integer eklenemedi'

val_pin = get_pin(lit, 'Value')
assert val_pin, 'MakeLiteral_Integer: Value pini bulunamadı'
val_pin.set_pin_value('90')

# Pozisyonu ilk multiply'ın soluna hizala
try:
    pos = mul_b_pins[0][0].get_node_pos()
    lit.set_node_pos(unreal.IntPoint(pos.x - 200, pos.y + 80))
except Exception:
    pass

ret_pin = get_pin(lit, 'ReturnValue')
assert ret_pin, 'MakeLiteral_Integer: ReturnValue pini bulunamadı'

for mul_node, b_pin in mul_b_pins:
    link(ret_pin, b_pin)

unreal.log_warning('MakeLiteral_Integer(90) tum 3 B pinine baglandi')

# ── Derle ve kaydet ────────────────────────────────────────────────────────
B.compile_blueprint(bp)
status = bp.get_editor_property('status')
assert status in (
    unreal.BlueprintStatus.BS_UP_TO_DATE,
    unreal.BlueprintStatus.BS_UP_TO_DATE_WITH_WARNINGS,
), f'Derleme basarisiz: {status}'

assert unreal.EditorAssetLibrary.save_loaded_asset(bp, False), 'Kaydetme basarisiz'

unreal.log_warning(
    f'TARGET_ANGLE_FIXED backup={backup} '
    f'formula=random(8..19)*90 range=720..1710_degrees'
)
