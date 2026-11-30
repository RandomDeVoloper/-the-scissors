import unreal

path = '/Game/SurvivorsTemplate/Blueprints/Slot/BP_SlotSystemComponent'
if unreal.EditorAssetLibrary.does_asset_exist(path):
    print('SLOT_SYSTEM_EXISTS', path)
else:
    bp = unreal.BlueprintEditorLibrary.create_blueprint_asset_with_parent(path, unreal.ActorComponent)
    if not bp:
        raise RuntimeError('BP_SlotSystemComponent olusturulamadi')

    bel = unreal.BlueprintEditorLibrary
    variables = (
        ('ReelCount', 'int', '3'),
        ('SymbolCount', 'int', '4'),
        ('AnglePerSymbol', 'real', '90.0'),
        ('MinExtraTurns', 'int', '2'),
        ('MaxExtraTurns', 'int', '4'),
        ('SpinDuration', 'real', '1.25'),
        ('bSpinInProgress', 'bool', 'false'),
    )
    for name, kind, default in variables:
        if not bel.add_member_variable(bp, name, bel.get_basic_type_by_name(kind)):
            raise RuntimeError('Variable eklenemedi: ' + name)
        bel.set_blueprint_variable_category(bp, name, 'Slot System')
        bel.set_blueprint_variable_instance_editable(bp, name, name not in ('bSpinInProgress',))

    bel.add_event_dispatcher(bp, 'OnSpinStarted')
    bel.add_event_dispatcher(bp, 'OnSpinCompleted')
    bel.add_event_dispatcher(bp, 'OnReelStopped')

    bel.compile_blueprint(bp)
    cdo = unreal.get_default_object(bp.generated_class())
    for name, value in (
        ('ReelCount', 3), ('SymbolCount', 4), ('AnglePerSymbol', 90.0),
        ('MinExtraTurns', 2), ('MaxExtraTurns', 4), ('SpinDuration', 1.25),
        ('bSpinInProgress', False),
    ):
        cdo.set_editor_property(name, value)
    unreal.EditorAssetLibrary.save_loaded_asset(bp)
    print('SLOT_SYSTEM_CREATED', path)
