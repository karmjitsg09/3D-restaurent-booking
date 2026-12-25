path = r"E:\cafe 3d booking application\blender\scripts\stage2_blockout.py"
text = open(path, 'r', encoding='utf-8').read()
old = """    # D-INT-07/08/09 staff doors
    for wall_key, door_name, ycenter in [('int_x10_south','D-INT-07',15.45), ('int_x10_north','D-INT-07b',None)]:
        pass
    # D-INT-07 at X=10, Z 15.0-15.9
    # already split walls; opening exists as gap. No cut needed.
    # D-INT-08 at X=14 similar gap
    # D-INT-09 at X=17 similar gap"""
new = """    # D-INT-07/08/09 staff doors are represented as physical gaps between split wall segments:
    # D-INT-07 at X=10, Z 15.0-15.9 (0.9m)
    # D-INT-08 at X=14, Z 15.0-15.9 (0.9m)
    # D-INT-09 at X=17, Z 15.0-15.9 (0.9m)"""
if old not in text:
    print('NOT FOUND')
    raise SystemExit(1)
open(path,'w',encoding='utf-8').write(text.replace(old,new))
print('ok')
