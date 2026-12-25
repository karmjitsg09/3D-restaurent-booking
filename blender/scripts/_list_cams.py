import bpy, math, os
blend = r'E:\cafe 3d booking application\blender\restaurant_stage2_blockout.blend'
bpy.ops.wm.open_mainfile(filepath=blend)
print('CAMERAS:', [o.name for o in bpy.data.objects if o.type=='CAMERA'])
