import unreal
bp=unreal.load_asset('/Game/SurvivorsTemplate/Blueprints/Slot/BP_PhysicalSlotActor')
s=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem); L=unreal.SubobjectDataBlueprintFunctionLibrary
for h in s.k2_gather_subobject_data_for_blueprint(bp):
    d=L.get_data(h); o=L.get_associated_object(d)
    if isinstance(o,unreal.SceneComponent):
        unreal.log_warning('MOUNT '+str(L.get_variable_name(d))+' loc='+str(o.get_editor_property('relative_location'))+' scale='+str(o.get_editor_property('relative_scale3d'))+' rot='+str(o.get_editor_property('relative_rotation')))
        if isinstance(o,unreal.StaticMeshComponent):
            mesh=o.get_editor_property('static_mesh')
            if mesh: unreal.log_warning('MESH '+mesh.get_path_name()+' bounds='+str(mesh.get_bounding_box()))
