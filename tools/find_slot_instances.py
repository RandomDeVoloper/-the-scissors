import unreal
maps=['/Game/SurvivorsTemplate/Maps/M_MainMenu','/Game/SurvivorsTemplate/Maps/M_Lobby','/Game/SurvivorsTemplate/Maps/M_Demo2','/Game/SurvivorsTemplate/Maps/M_Demo','/Game/Arena/Maps/M_Arena']
found=[]
for path in maps:
    try:
        unreal.EditorLoadingAndSavingUtils.load_map(path)
        for actor in unreal.EditorLevelLibrary.get_all_level_actors():
            if 'Slot' in actor.get_class().get_name() or 'Reel' in actor.get_name(): found.append((path,actor.get_name(),actor.get_class().get_name()))
    except Exception: pass
raise RuntimeError('SLOT_INSTANCES '+str(found))
