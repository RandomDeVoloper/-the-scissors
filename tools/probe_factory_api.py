import unreal
for cls in (unreal.BlueprintFactory, unreal.BlueprintInterfaceFactory, unreal.Blueprint):
    unreal.log('FACTORY_API ' + cls.__name__ + ' ' + str([n for n in dir(cls) if not n.startswith('_')]))
raise RuntimeError('FACTORY_DONE')
