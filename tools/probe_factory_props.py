import unreal
f = unreal.BlueprintFactory()
found = []
for name in ('parent_class','interfaces','implemented_interfaces','interface','blueprint_type','supported_class'):
    try:
        found.append((name, f.get_editor_property(name)))
    except Exception as e:
        found.append((name, 'ERR'))
raise RuntimeError('FACTORY_PROPS ' + str(found))
