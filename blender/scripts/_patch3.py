path = r"E:\cafe 3d booking application\blender\scripts\stage2_blockout.py"
text = open(path,'r',encoding='utf-8').read()

old = """    # Door openings for interior doors (cut into relevant walls)
    # D-INT-05 service door (1.0w x 2.1h) at X 8.5-9.5, Z=13
    if walls.get('int_z13_mid'):
        cut_opening(walls['int_z13_mid'], 'cut_D-INT-05', (1.0, T+0.2, 2.1), (9.0, 13.0, 1.05), cols['cutters'], mats['cutter'])
    # D-INT-06 food pass (2.0w x 1.2h) at X 3.0-5.0, Z=13, sill 1.05 => center z 1.65
    # create pass as opening in a short segment: easier to cut from a dedicated segment
    pass_wall = make_wall_segment('int_z13_pass_segment', 3.0, 5.0, y1, y2, 0, H, cols['int_walls'], mats['wall_int'])
    if pass_wall:
        cut_opening(pass_wall, 'cut_D-INT-06', (2.0, T+0.2, 1.2), (4.0, 13.0, 1.65), cols['cutters'], mats['cutter'])
        walls['int_z13_pass'] = pass_wall"""
new = """    # D-INT-05 service door at X 8.5-9.5, Z=13 is represented as a physical gap between
    # int_z13_mid (ends at x=8.5) and int_z13_east (starts at x=9.5). No boolean cut needed.
    # D-INT-06 food pass (2.0w x 1.2h) at X 3.0-5.0, Z=13, sill 1.05 => center z 1.65
    pass_wall = make_wall_segment('int_z13_pass_segment', 3.0, 5.0, 13.0 - T/2, 13.0 + T/2, 0, H, cols['int_walls'], mats['wall_int'])
    if pass_wall:
        cut_opening(pass_wall, 'cut_D-INT-06', (2.0, T+0.2, 1.2), (4.0, 13.0, 1.65), cols['cutters'], mats['cutter'])
        walls['int_z13_pass'] = pass_wall"""
if old not in text:
    print('NOT FOUND')
    raise SystemExit(1)
open(path,'w',encoding='utf-8').write(text.replace(old,new))
print('ok')
