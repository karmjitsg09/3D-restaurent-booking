path = r"E:\cafe 3d booking application\blender\scripts\stage2_blockout.py"
text = open(path,'r',encoding='utf-8').read()
old = '''for cam_name in ["CAM_iso_overview","CAM_top_down","CAM_entrance","CAM_main_dining","CAM_private_dining","CAM_window_dining"]:'''
new = '''for cam_name in ["CAM_top_down","CAM_front_south","CAM_side_east","CAM_perspective","CAM_iso_overview","CAM_entrance","CAM_main_dining","CAM_private_dining","CAM_window_dining"]:'''
if old in text:
    open(path,'w',encoding='utf-8').write(text.replace(old,new))
    print('patched')
else:
    print('already ok or not found')
