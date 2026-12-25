import bpy, json, math
bpy.ops.wm.open_mainfile(filepath=r'E:\cafe 3d booking application\blender\restaurant_stage2_blockout.blend')

# footprint check from floor slab
floor = bpy.data.objects.get('floor_slab')
dims = floor.dimensions if floor else None
print('FLOOR_DIMS', dims.x, dims.y, dims.z if dims else None)
print('FLOOR_LOC', floor.location[:] if floor else None)

# table checks
tables = [o for o in bpy.data.objects if o.name.startswith('table_T') and not o.name.endswith('_base') and not o.name.endswith('_clearance')]
tables = sorted(tables, key=lambda o: o.name)
print('TABLE_COUNT', len(tables))
for t in tables:
    chairs = [c for c in bpy.data.objects if c.name.startswith('chair_' + t.name.replace('table_','') + '_')]
    print(t.name, 'loc', tuple(round(v,3) for v in t.location), 'dim', tuple(round(v,3) for v in t.dimensions), 'chairs', len(chairs))

# cameras
cams = sorted([o.name for o in bpy.data.objects if o.type=='CAMERA'])
print('CAMERAS', cams)

# key openings/objects existence
names = ['wall_ext_south','wall_ext_north','wall_ext_west','wall_ext_east','D-INT-06_frame','D-EXT-02_frame','D-EXT-03_frame','D-INT-04_screen_panel_1']
for n in names:
    print(n, n in bpy.data.objects)

# counts
print('OBJECT_COUNT', len(bpy.data.objects))
