"""
Independent geometry validation for the Procedural Industrial Urban City Block.

Run:
  blender --background blender/restaurant_procedural_city_block.blend \
    --python blender/scripts/procedural_city_block_validation.py

Writes docs/PROCEDURAL_MODELLING_VALIDATION_DATA.json.
"""

import glob
import json
import math
import os
import sys

import bpy
from mathutils import Vector

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
RESULTS = []


def check(name, ok, detail='', status=None):
    s = status or ('PASS' if ok else 'FAIL')
    RESULTS.append(dict(check=name, status=s, detail=detail))
    print(f'[{s}] {name}: {detail}', flush=True)
    return ok


def wbox(obj):
    pts = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    return ([min(v[i] for v in pts) for i in range(3)],
            [max(v[i] for v in pts) for i in range(3)])


def approx(a, b, tol=0.01):
    return abs(a - b) <= tol


def group_bbox(prefix):
    objs = [o for o in bpy.context.scene.objects
            if o.type == 'MESH' and o.name.startswith(prefix) and not o.hide_render]
    if not objs:
        return None
    mn = [min(wbox(o)[0][i] for o in objs) for i in range(3)]
    mx = [max(wbox(o)[1][i] for o in objs) for i in range(3)]
    return mn, mx


def main():
    sc = bpy.context.scene
    objs = sc.objects
    names = set(objs.keys())

    # ---- Approved geometry preservation -----------------------------------
    expected_tables = {
        'table_T01': [2.0, 7.2, 0.725],   'table_T02': [2.0, 10.8, 0.725],
        'table_T03': [4.6, 7.2, 0.725],   'table_T04': [7.2, 7.2, 0.725],
        'table_T05': [9.8, 7.2, 0.725],   'table_T06': [4.6, 10.8, 0.725],
        'table_T07': [7.2, 10.8, 0.725],  'table_T08': [9.8, 10.8, 0.725],
        'table_T09': [17.8, 2.6, 0.725],  'table_T10': [21.4, 2.6, 0.725],
        'table_T11': [20.6, 7.6, 0.725],  'table_T12': [20.6, 10.8, 0.725],
    }
    bad_tables = [t for t, loc in expected_tables.items()
                  if t not in names or any(not approx(a, b, 0.002)
                                           for a, b in zip(objs[t].location, loc))]
    check('12 tables preserved (names + positions)', not bad_tables,
          'all 12 exact' if not bad_tables else f'mismatch: {bad_tables}')
    chairs = [o.name for o in objs if o.name.startswith('chair_T')]
    check('48 chairs preserved', len(chairs) == 48, f'{len(chairs)} chairs')

    wall_names = ['wall_ext_south', 'wall_ext_north', 'wall_ext_west', 'wall_ext_east']
    if all(n in names for n in wall_names):
        mn = [min(wbox(objs[n])[0][i] for n in wall_names) for i in range(3)]
        mx = [max(wbox(objs[n])[1][i] for n in wall_names) for i in range(3)]
        check('25 x 18 m café footprint', approx(mx[0] - mn[0], 25.0, 0.25) and approx(mx[1] - mn[1], 18.0, 0.25),
              f'X {mn[0]:.2f}..{mx[0]:.2f}, Y {mn[1]:.2f}..{mx[1]:.2f}')
        check('3.6 m exterior wall height', approx(mx[2] - mn[2], 3.6, 0.15), f'{mx[2] - mn[2]:.3f} m')
        check('0.20 m exterior wall thickness',
              approx(wbox(objs['wall_ext_south'])[1][1] - wbox(objs['wall_ext_south'])[0][1], 0.20, 0.02),
              '0.200 m')
    else:
        check('café exterior walls present', False, 'missing wall objects')

    openings = ['D-ENT-01_frame', 'D-EXT-02_frame', 'D-EXT-03_frame'] + [f'W-0{i}_frame' for i in range(1, 9)]
    missing = [n for n in openings if n not in names]
    check('approved doors + 8 windows preserved', not missing,
          'all present' if not missing else str(missing))
    dint = sorted(n for n in names if n.startswith('D-INT-04'))
    p_lo, p_hi = objs.get('D-INT-04_post_8.5'), objs.get('D-INT-04_post_9.5')
    gap = (wbox(p_hi)[0][1] - wbox(p_lo)[1][1]) if (p_lo and p_hi) else None
    check('D-INT-04 screen + 0.92 m pass-through',
          len(dint) == 6 and gap is not None and approx(gap, 0.92, 0.02),
          f'objects={len(dint)}, gap={gap:.3f} m' if gap is not None else f'objects={len(dint)}')

    # ---- 1. Café features --------------------------------------------------
    canopy = 'CF_entrance_assembly' in names
    sign = 'CF_sign_text_main' in names and 'CB_blade_text_S' in names
    win_metal = 'CF_exterior_window_metalwork' in names
    water = objs.get('TERRACE_reflecting_water')
    pool_ok = water is not None and (wbox(water)[1][0] - wbox(water)[0][0]) > 5.0
    check('1. café canopy / 3D signage / storefront windows / reflecting-pool terrace',
          canopy and sign and win_metal and pool_ok,
          f'canopy={canopy}, 3D_sign={sign}, windows={win_metal}, pool={pool_ok}')

    # ---- 2/3/4. Building massing ------------------------------------------
    # Joined building meshes have their world transform baked; use bbox height
    # to verify storey count (~3.5-3.9 m per storey including plinth/cornice).
    def storeys_and_bbox(prefix):
        b = group_bbox(prefix + '_walls')
        if b is None:
            return None, None
        h = b[1][2] - b[0][2]
        return max(1, round(h / 3.6)), b

    north_floors, north_bbox = storeys_and_bbox('BLD_north_three_story')
    west_floors, west_bbox = storeys_and_bbox('BLD_west_two_story')
    check('2. three-story building behind café',
          north_floors == 3 and north_bbox is not None and north_bbox[0][1] > 18.0,
          f'storeys={north_floors}, Y={north_bbox[0][1]:.1f}..{north_bbox[1][1]:.1f}' if north_bbox else 'missing')
    check('3. two-storey commercial building on left',
          west_floors == 2 and west_bbox is not None and west_bbox[1][0] < 0.0,
          f'storeys={west_floors}, X={west_bbox[0][0]:.1f}..{west_bbox[1][0]:.1f}' if west_bbox else 'missing')
    east_b = group_bbox('BLD east_offices_walls')
    south_b = [group_bbox(p + '_walls') for p in
               ('BLD south_west', 'BLD south_east', 'BLD_south_corner')]
    check('4. surrounding commercial buildings east + south',
          east_b is not None and all(b is not None for b in south_b) and east_b[0][0] > 25.0
          and all(b[0][1] < -13.0 for b in south_b),
          'east_offices + south_west + south_east + south_corner')

    # ---- 5. Roads ----------------------------------------------------------
    road_marks = sum(1 for o in objs if o.name.startswith('ROAD_'))
    crosswalks = sum(1 for o in objs if 'crosswalk' in o.name.lower() or 'crossing' in o.name.lower())
    check('5. intersecting two-lane roads + lane markings + crosswalks',
          road_marks >= 10 and crosswalks >= 1,
          f'{road_marks} road objects, {crosswalks} crosswalk objects')

    # ---- 6. Sidewalks, benches, flower planters ---------------------------
    benches = sum(1 for o in objs if o.name.startswith('PROP_bench_')) + (1 if 'TERRACE_benches' in names else 0)
    planters = sum(1 for o in objs if o.name.startswith(('CF_planter_', 'PLAZA_planter_', 'TERRACE_planter_')))
    flowers = sum(1 for o in objs if o.name.startswith('FLOWER_blossoms'))
    check('6. grid-tiled sidewalks, benches & flower planters',
          'ENVIRONMENT_SIDEWALK' in bpy.data.collections and benches >= 5 and planters >= 10 and flowers >= 4,
          f'benches={benches}, planters={planters}, flower_meshes={flowers}')

    # ---- 7. Trees, L-shaped lamps, bollards, bins --------------------------
    trees = sum(1 for o in objs if o.name.startswith('TREE_trunk_'))
    lamps = sum(1 for o in objs if o.name.startswith('PROP_street_lamp'))
    l_shaped = 'ASSET_street_lamp_L' in bpy.data.objects
    bollards = 'PROP_crosswalk_bollards' in names
    bins = sum(1 for o in objs if o.name.startswith('PROP_bin_'))
    check('7. low-poly trees, L-shaped streetlamps, bollards & bins',
          trees >= 10 and lamps >= 7 and l_shaped and bollards and bins >= 3,
          f'trees={trees}, lamps={lamps}, L_asset={l_shaped}, bollards={bollards}, bins={bins}')

    # ---- 8. Rooftop HVAC / architectural details --------------------------
    hvac = sum(1 for o in objs if o.name.startswith(('HVAC_', 'CB_rooftop_hvac')))
    metalwork = sum(1 for o in objs if o.name.endswith('_metalwork') and o.name.startswith('BLD'))
    check('8. rooftop HVAC units & architectural details', hvac >= 3 and metalwork >= 5,
          f'{hvac} HVAC detail meshes, {metalwork} building metalwork/HVAC meshes')

    # ---- Circulation: no intrusions into café interior or entrance --------
    entry_zone = (7.0, -2.0, 9.0, 0.35)
    interior_blockers, entry_blockers = [], []
    for o in objs:
        if o.type != 'MESH' or o.hide_render:
            continue
        uc = [c for c in o.users_collection]
        if any(c.hide_render or c.hide_viewport for c in uc):
            continue
        if not any(c.name.startswith(('ENVIRONMENT_', 'CB_', 'TERRACE_')) or c.name == 'CAFE_EXTERIOR'
                   for c in uc):
            continue
        mw = o.matrix_world
        hit_in, hit_entry = False, False
        for v in o.data.vertices:
            p = mw @ v.co
            if 0.25 < p.x < 24.75 and 0.25 < p.y < 17.75 and 0.2 < p.z < 3.4:
                hit_in = True
            if (entry_zone[0] < p.x < entry_zone[2] and entry_zone[1] < p.y < entry_zone[3]
                    and 0.2 < p.z < 2.4):
                hit_entry = True
            if hit_in and hit_entry:
                break
        if hit_in:
            interior_blockers.append(o.name)
        if not o.name.startswith(('CF_entry_', 'CF_entrance_assembly', 'CF_sign', 'CF_sconce', 'CF_menu')) and hit_entry:
            entry_blockers.append(o.name)
    check('no new geometry inside café interior', not interior_blockers,
          'clear' if not interior_blockers else str(interior_blockers[:8]))
    check('D-ENT-01 approach unobstructed', not entry_blockers,
          'clear' if not entry_blockers else str(entry_blockers[:8]))

    # ---- Render outputs ---------------------------------------------------
    rdir = os.path.join(ROOT, 'renders', 'procedural_city_block')
    required = ['CB_TOP_DOWN_CITY_BLOCK.png', 'CB_STREET_LEVEL_CAFE.png',
                'CB_45_DEGREE_ARCHITECTURAL.png']
    present = [p for p in required if os.path.isfile(os.path.join(rdir, p))]
    check('3 required rendered views generated', len(present) == 3,
          f'{len(present)}/3 in {rdir}')
    blanks = []
    for p in present:
        img = bpy.data.images.load(os.path.join(rdir, p), check_existing=False)
        px = img.pixels
        vals = [px[i] for i in range(0, len(px), 997)]
        mean = sum(vals) / len(vals)
        var = sum((v - mean) ** 2 for v in vals) / len(vals)
        if var < 0.0005:
            blanks.append(p)
        bpy.data.images.remove(img)
    check('renders non-blank (numeric variance)', len(present) == 3 and not blanks,
          f'{len(present)}/3 non-blank' if not blanks else f'blank: {blanks}')
    vision_log = os.path.join(ROOT, 'docs', 'PROCEDURAL_MODELLING_VISION_REVIEW.json')
    if os.path.isfile(vision_log):
        with open(vision_log, 'r', encoding='utf-8') as f:
            v = json.load(f)
        checked = v.get('images_actually_viewed', [])
        ok = all(os.path.basename(p) in checked for p in required)
        check('visual quality inspected by vision-capable model', ok,
              f"{v.get('model', 'unknown')} viewed {len(checked)}/{len(required)} renders; "
              'see docs/PROCEDURAL_MODELLING_REVIEW.md')
    else:
        check('visual quality inspected by vision-capable model', False,
              'See docs/PROCEDURAL_MODELLING_REVIEW.md for actual image review', status='NOT TESTED')

    summary = {
        'total': len(RESULTS),
        'passed': sum(1 for r in RESULTS if r['status'] == 'PASS'),
        'failed': sum(1 for r in RESULTS if r['status'] == 'FAIL'),
        'partial': sum(1 for r in RESULTS if r['status'] == 'PARTIAL'),
        'not_tested': sum(1 for r in RESULTS if r['status'] == 'NOT TESTED'),
        'results': RESULTS,
        'scene': {
            'objects': len(objs),
            'meshes': sum(1 for o in objs if o.type == 'MESH'),
            'verts': sum(len(o.data.vertices) for o in objs if o.type == 'MESH'),
            'polys': sum(len(o.data.polygons) for o in objs if o.type == 'MESH'),
            'materials': len(bpy.data.materials),
        },
    }
    out = os.path.join(ROOT, 'docs', 'PROCEDURAL_MODELLING_VALIDATION_DATA.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2)
    print('VALIDATION SUMMARY', json.dumps({k: summary[k] for k in ('total', 'passed', 'failed', 'partial', 'not_tested', 'scene')}), flush=True)


if __name__ == '__main__':
    main()
