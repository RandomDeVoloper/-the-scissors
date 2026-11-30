import unreal
items = {
    'BEL': [n for n in dir(unreal.BlueprintEditorLibrary) if 'timeline' in n.lower()],
    'GE': [n for n in dir(unreal.BlueprintGraphEditor) if 'timeline' in n.lower()],
    'TT': [n for n in dir(unreal.TimelineTemplate) if not n.startswith('_')],
}
raise RuntimeError('API_NAMES ' + str(items))
