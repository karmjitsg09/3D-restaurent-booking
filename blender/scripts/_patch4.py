path = r"E:\cafe 3d booking application\blender\scripts\stage2_blockout.py"
text = open(path,'r',encoding='utf-8').read()

old = r"""def add_cameras(cols):
    cams = []

    def make_cam(name, loc, rot_deg, lens=35, ortho=False, ortho_scale=30):
        cam_data = bpy.data.cameras.new(name)
        cam_data.lens = lens
        if ortho:
            cam_data.type = 'ORTHO'
            cam_data.ortho_scale = ortho_scale
        cam_obj = bpy.data.objects.new(name, cam_data)
        cam_obj.location = loc
        cam_obj.rotation_euler = tuple(math.radians(a) for a in rot_deg)
        link_to_collection(cam_obj, cols["cameras"])
        cams.append(cam_obj)
        return cam_obj

    # Required evidence views
    make_cam("CAM_top_down", (12.5, 9.0, 30.0), (0, 0, 0), ortho=True, ortho_scale=28)
    make_cam("CAM_front_south", (12.5, -18.0, 4.5), (90, 0, 0), ortho=True, ortho_scale=30)  # looking north from south
    make_cam("CAM_side_east", (42.0, 9.0, 4.5), (90, 0, 90), ortho=True, ortho_scale=22)       # looking west from east
    make_cam("CAM_perspective", (-10, -10, 16), (60, 0, -45), lens=35)

    # Supplementary views
    make_cam("CAM_iso_overview", (-8, -8, 18), (60, 0, -45), lens=35)
    make_cam("CAM_entrance", (8.0, -6.0, 2.2), (75, 0, 0), lens=28)
    make_cam("CAM_main_dining", (8.5, 2.5, 2.4), (72, 0, 10), lens=28)
    make_cam("CAM_private_dining", (14.5, 6.0, 2.4), (72, 0, 35), lens=28)
    make_cam("CAM_window_dining", (20.0, -1.5, 2.2), (74, 0, -15), lens=28)

    bpy.context.scene.camera = bpy.data.objects.get("CAM_perspective")
    return cams"""

new = r"""def add_cameras(cols):
    cams = []

    # target empty at building center
    target = bpy.data.objects.new("CAM_target_center", None)
    target.location = (12.5, 9.0, 1.6)
    target.empty_display_type = 'PLAIN_AXES'
    link_to_collection(target, cols["cameras"])

    def make_cam(name, loc, lens=35, ortho=False, ortho_scale=30, track=True):
        cam_data = bpy.data.cameras.new(name)
        cam_data.lens = lens
        cam_data.clip_end = 200
        if ortho:
            cam_data.type = 'ORTHO'
            cam_data.ortho_scale = ortho_scale
        cam_obj = bpy.data.objects.new(name, cam_data)
        cam_obj.location = loc
        link_to_collection(cam_obj, cols["cameras"])
        if track:
            con = cam_obj.constraints.new(type='TRACK_TO')
            con.target = target
            con.track_axis = 'TRACK_NEGATIVE_Z'
            con.up_axis = 'UP_Y'
        cams.append(cam_obj)
        return cam_obj

    # Required evidence views
    top = make_cam("CAM_top_down", (12.5, 9.0, 35.0), ortho=True, ortho_scale=28, track=False)
    top.rotation_euler = (0, 0, 0)

    front = make_cam("CAM_front_south", (12.5, -20.0, 3.0), ortho=True, ortho_scale=30, track=False)
    front.rotation_euler = (math.radians(90), 0, 0)

    side = make_cam("CAM_side_east", (45.0, 9.0, 3.0), ortho=True, ortho_scale=22, track=False)
    side.rotation_euler = (math.radians(90), 0, math.radians(90))

    make_cam("CAM_perspective", (-10.0, -12.0, 16.0), lens=35, ortho=False, track=True)

    # Supplementary views
    make_cam("CAM_iso_overview", (-8, -8, 18), lens=35, ortho=False, track=True)
    make_cam("CAM_entrance", (8.0, -6.0, 2.2), lens=28, ortho=False, track=True)
    make_cam("CAM_main_dining", (8.5, 2.5, 2.4), lens=28, ortho=False, track=True)
    make_cam("CAM_private_dining", (14.5, 6.0, 2.4), lens=28, ortho=False, track=True)
    make_cam("CAM_window_dining", (20.0, -1.5, 2.2), lens=28, ortho=False, track=True)

    bpy.context.scene.camera = bpy.data.objects.get("CAM_perspective")
    return cams"""
if old not in text:
    print('NOT FOUND')
    raise SystemExit(1)
open(path,'w',encoding='utf-8').write(text.replace(old,new))
print('ok')
