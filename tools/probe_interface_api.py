import unreal
classes = [n for n in dir(unreal) if 'blueprint' in n.lower() or 'interface' in n.lower()]
matches = {}
for n in classes:
    try:
        cls = getattr(unreal, n)
        vals = [m for m in dir(cls) if 'interface' in m.lower() or 'implemented' in m.lower()]
        if vals:
            matches[n] = vals
    except Exception:
        pass
for n in ('BlueprintImplementedInterface', 'BlueprintInterfaceFactory'):
    if hasattr(unreal, n):
        matches[n] = [m for m in dir(getattr(unreal, n)) if not m.startswith('_')]
raise RuntimeError('INTERFACE_API ' + str(classes) + ' ' + str(matches))
