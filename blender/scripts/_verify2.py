import bpy, json, os, math
bpy.ops.wm.open_mainfile(filepath=r'E:\cafe 3d booking application\blender\restaurant_stage2_blockout.blend')

def d(o):
    return [round(o.dimensions.x,3), round(o.dimensions.y,3), round(o.dimensions.z,3)]
def l(o):
    return [round(o.location.x,3), round(o.location.y,3), round(o.location.z,3)]

out = {}
# key objects
for name in ['floor_slab','wall_ext_south','wall_ext_north','wall_ext_west','wall_ext_east',
 'int_z5_mid','int_z13_pass_segment','D-EXT-02_frame','D-EXT-03_frame','D-INT-06_frame',
 'D-INT-04_screen_panel_1','D-INT-04_screen_panel_2','D-INT-04_screen_panel_3',
 'reception_counter','waiting_bench','kitchen_counter_island']:
    o = bpy.data.objects.get(name)
    if o: out[name] = {'loc':l(o),'dim':d(o)}

# tables
tables=[]
for i in range(1,13):
    tid=f'T{i:02d}'
    t=bpy.data.objects.get(f'table_{tid}')
    if not t: continue
    chairs=[o.name for o in bpy.data.objects if o.name.startswith(f'chair_{tid}_')]
    base=bpy.data.objects.get(f'table_{tid}_base')
    clr=bpy.data.objects.get(f'table_{tid}_clearance')
    tables.append({'id':tid,'name':t.name,'loc':l(t),'dim':d(t),'chairs':len(chairs),'base_dim':d(base) if base else None,'clearance_dim':d(clr) if clr else None})
out['tables']=tables
out['camera_names']=sorted([o.name for o in bpy.data.objects if o.type=='CAMERA'])
out['object_count']=len(bpy.data.objects)
# wall opening gaps evidence by checking some wall segments exist
out['has_D_INT_05_gap'] = ('int_z13_mid' in bpy.data.objects and 'int_z13_east' in bpy.data.objects)
out['has_D_INT_07_gap'] = ('int_x10_south' in bpy.data.objects and 'int_x10_north' in bpy.data.objects)
out['has_D_INT_08_gap'] = ('int_x14_south' in bpy.data.objects and 'int_x14_north' in bpy.data.objects)
out['has_D_INT_09_gap'] = ('int_x17_boh_south' in bpy.data.objects and 'int_x17_boh_north' in bpy.data.objects)
open(r'E:\cafe 3d booking application\docs\stage-2\blender-verification.json','w').write(json.dumps(out, indent=2))
print('ok')
