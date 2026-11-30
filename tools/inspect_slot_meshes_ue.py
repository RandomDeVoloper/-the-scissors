import unreal

for name in ('SLOT_Reel_1', 'SLOT_Reel_2', 'SLOT_Reel_3'):
    path = '/Game/Art/Slot/' + name + '.' + name
    asset = unreal.EditorAssetLibrary.load_asset(path)
    if not asset:
        print('MISSING', path)
        continue
    bounds = asset.get_bounds()
    print('UE_MESH', name, 'origin', bounds.origin, 'box_extent', bounds.box_extent, 'sphere_radius', bounds.sphere_radius, 'verts', asset.get_num_vertices(0))
