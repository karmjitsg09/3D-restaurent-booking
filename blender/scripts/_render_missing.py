import bpy, math, os

blend = r'E:\cafe 3d booking application\blender\restaurant_stage2_blockout.blend'
render_dir = r'E:\cafe 3d booking application\docs\stage-2\renders'
bpy.ops.wm.open_mainfile(filepath=blend)
scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items.keys() else 'BLENDER_EEVEE'
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.image_settings.file_format = 'PNG'

# render only the missing required ones
for name in ['CAM_top_down','CAM_front_south','CAM_side_east','CAM_perspective']:
    cam = bpy.data.objects.get(name)
    if not cam:
        print('MISSING', name)
        continue
    scene.camera = cam
    out = os.path.join(render_dir, name + '.png')
    scene.render.filepath = out
    bpy.ops.render.render(write_still=True)
    print('RENDERED', out)
