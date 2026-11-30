import unreal

names = {}
for cls in (unreal.TimelineComponent, unreal.Blueprint, unreal.BlueprintEditorLibrary,
            unreal.BlueprintGraphEditor, unreal.SubobjectDataSubsystem,
            unreal.BlueprintInterfaceFactory, unreal.AssetToolsHelpers):
    names[cls.__name__] = [n for n in dir(cls) if any(k in n.lower() for k in ('curve','interp','interface','function','graph','subobject','asset','implemented'))]
names['EditorAssetLibrary'] = [n for n in dir(unreal.EditorAssetLibrary) if 'asset' in n.lower() or 'save' in n.lower()]
names['AssetTools'] = [n for n in dir(unreal.AssetToolsHelpers.get_asset_tools()) if 'asset' in n.lower()]
raise RuntimeError('SLOT_API ' + str(names))
