import unreal
bp = unreal.EditorAssetLibrary.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor')
cdo = unreal.get_default_object(bp.generated_class())
raise RuntimeError('DEFAULTS auto=%s active=%s duration=%s' % (cdo.get_editor_property('bAutoSpinOnBeginPlay'), cdo.get_editor_property('bSpinActive'), cdo.get_editor_property('SpinDuration')))
