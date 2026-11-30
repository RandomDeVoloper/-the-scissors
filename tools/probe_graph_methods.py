import unreal
vals = {n:getattr(unreal.BlueprintGraphEditor,n) for n in dir(unreal.BlueprintGraphEditor) if 'component' in n.lower() or 'event' in n.lower() or 'node' in n.lower()}
raise RuntimeError('GRAPH_METHODS ' + str(list(vals.keys())))
