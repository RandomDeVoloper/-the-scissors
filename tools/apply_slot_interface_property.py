import unreal

actor = unreal.EditorAssetLibrary.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor')
iface = unreal.EditorAssetLibrary.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BPI_SlotMachine')
if not actor or not iface:
    raise RuntimeError('asset missing')
try:
    current = actor.get_editor_property('implemented_interfaces')
    print('CURRENT_INTERFACES', current)
    item = unreal.BlueprintImplementedInterface()
    for prop in ('interface', 'interface_class'):
        try:
            item.set_editor_property(prop, iface.generated_class())
            break
        except Exception:
            pass
    actor.set_editor_property('implemented_interfaces', list(current) + [item])
except Exception as exc:
    raise RuntimeError('INTERFACE_PROPERTY_FAILED ' + repr(exc))
unreal.BlueprintEditorLibrary.compile_blueprint(actor)
unreal.EditorAssetLibrary.save_loaded_asset(actor)
print('INTERFACE_PROPERTY_READY')
