path = r"E:\cafe 3d booking application\blender\scripts\stage2_blockout.py"
text = open(path,'r',encoding='utf-8').read()
old = '''def add_box(name, size, location, collection, material=None):
    # size = (x,y,z), location = center
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    link_to_collection(obj, collection)
    if material:
        assign_mat(obj, material)
    return obj'''
new = '''def add_box(name, size, location, collection, material=None):
    # size = (x,y,z), location = center
    # primitive_cube_add(size=1) creates a 1x1x1 cube, so scale == desired dimensions.
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = (size[0], size[1], size[2])
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    link_to_collection(obj, collection)
    if material:
        assign_mat(obj, material)
    return obj'''
if old not in text:
    print('NOT FOUND')
    raise SystemExit(1)
open(path,'w',encoding='utf-8').write(text.replace(old,new))
print('ok')
