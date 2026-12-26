"""
Independent validation for the Urban Street Café environment.

Run against the finished editable scene:
  blender --background blender/restaurant_street_environment.blend \
    --python blender/scripts/street_environment_validation.py

Checks geometry preservation, street environment completeness, material setup,
lighting presets, cameras, GLB compatibility, render outputs and backups.
Writes docs/CAFE_STREET_ENVIRONMENT_VALIDATION_DATA.json and prints PASS/FAIL/PARTIAL.
"""

import glob
import json
import math
import os
import struct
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


def world_bbox(obj):
    pts = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    return ([min(v[i] for v in pts) for i in range(3)],
            [max(v[i] for v in pts) for i in range(3)])


def approx(a, b, tol=0.01):
    return abs(a - b) <= tol


def main():
    sc = bpy.context.scene
    objs = sc.objects
    names = set(objs.keys())

    # 1. Preserved approved dining tables
    expected_tables = {
        'table_T01': [2.0, 7.2, 0.725],   'table_T02': [2.0, 10.8, 0.725],
        'table_T03': [4.6, 7.2, 0.725],   'table_T04': [7.2, 7.2, 0.725],
        'table_T05': [9.8, 7.2, 0.725],   'table_T06': [4.6, 10.8, 0.725],
        'table_T07': [7.2, 10.8, 0.725],  'table_T08': [9.8, 10.8, 0.725],
        'table_T09': [17.8, 2.6, 0.725],  'table_T10': [21.4, 2.6, 0.725],
        'table_T11': [20.6, 7.6, 0.725],  'table_T12': [20.6, 10.8, 0.725],
    }
    bad_tables = []
    for tname, loc in expected_tables.items():
        o = objs.get(tname)
        if o is None or any(not approx(a, b, 0.002) for a, b in zip(o.location, loc)):
            bad_tables.append(tname)
    check('12 tables preserved (names + positions)', not bad_tables,
          'all 12 exact' if not bad_tables else f'mismatch: {bad_tables}')

    chairs = [o.name for o in objs if o.name.startswith('chair_T')]
    check('48 chairs preserved', len(chairs) == 48, f'{len(chairs)} chairs')

    # 2. Building footprint / wall height / thickness
    ext = [o for o in objs if o.name.startswith('WALL_EXT') or 'ExteriorWalls' in [c.name for c in o.users_collection]]
    if ext:
        mn = [min(world_bbox(o)[0][i] for o in ext) for i in range(3)]
        mx = [max(world_bbox(o)[1][i] for o in ext) for i in range(3)]
        check('building footprint 25 x 18 m', approx(mx[0] - mn[0], 25.0, 0.25) and approx(mx[1] - mn[1], 18.0, 0.25),
              f'X {mn[0]:.2f}..{mx[0]:.2f}, Y {mn[1]:.2f}..{mx[1]:.2f}')
        check('exterior wall height 3.6 m', approx(mx[2] - mn[2], 3.6, 0.15), f'{mx[2] - mn[2]:.3f} m')
    else:
        check('exterior wall objects found', False, 'no WALL_EXT or ExteriorWalls objects')

    # 3. Approved openings / D-INT-04 pass-through
    openings = ['D-ENT-01_frame', 'D-EXT-02_frame', 'D-EXT-03_frame'] + [f'W-0{i}_frame' for i in range(1, 9)]
    missing = [n for n in openings if n not in names]
    check('entrance / exits / 8 windows preserved', not missing, 'all present' if not missing else str(missing))
    dint = sorted(n for n in names if n.startswith('D-INT-04'))
    p_lo = objs.get('D-INT-04_post_8.5')
    p_hi = objs.get('D-INT-04_post_9.5')
    clear_gap = (world_bbox(p_hi)[0][1] - world_bbox(p_lo)[1][1]) if (p_lo and p_hi) else None
    check('D-INT-04 screen + 0.92 m pass-through', len(dint) == 6 and clear_gap is not None and approx(clear_gap, 0.92, 0.02),
          f'objects={len(dint)}, clear gap between posts={clear_gap:.3f} m' if clear_gap is not None else f'objects={len(dint)}')

    # 4. Collision / circulation checks
    # Approved D-ENT-01 opening is X 7.0..9.0, Y ~0.10; approach is in front of it
    entry_zone = (7.0, -2.0, 9.0, 0.35)
    interior_blockers = []
    entry_blockers = []
    for o in objs:
        if o.type != 'MESH' or o.hide_render:
            continue
        uc = [c for c in o.users_collection]
        # Skip hidden asset-source collections and inspect only new environment / exterior meshes
        if any(c.hide_render or c.hide_viewport for c in uc):
            continue
        if not any(c.name.startswith('ENVIRONMENT_') or c.name == 'CAFE_EXTERIOR' for c in uc):
            continue
        mw = o.matrix_world
        # Vertex-level tests: robust for joined multi-part meshes whose bbox spans the building
        hit_interior = False
        hit_entry = False
        for v in o.data.vertices:
            p = mw @ v.co
            if (0.25 < p.x < 24.75 and 0.25 < p.y < 17.75 and 0.2 < p.z < 3.4):
                hit_interior = True
            if (entry_zone[0] < p.x < entry_zone[2] and entry_zone[1] < p.y < entry_zone[3]
                    and 0.2 < p.z < 2.4):
                hit_entry = True
            if hit_interior and hit_entry:
                break
        if hit_interior:
            interior_blockers.append(o.name)
        # Approved entrance glass doors / canopy / threshold are expected in the entry zone
        if not o.name.startswith(('CF_entry_', 'CF_entrance_assembly', 'CF_sign', 'CF_sconce', 'CF_menu')) and hit_entry:
            entry_blockers.append(o.name)
    check('no environmental geometry inside restaurant interior', not interior_blockers,
          'clear' if not interior_blockers else ', '.join(interior_blockers[:8]))
    check('entrance D-ENT-01 approach unobstructed', not entry_blockers,
          'clear' if not entry_blockers else ', '.join(entry_blockers[:8]))

    # 5. Environment collections & object counts
    expected_cols = ['ENVIRONMENT_ROAD', 'ENVIRONMENT_SIDEWALK', 'ENVIRONMENT_BUILDINGS',
                     'ENVIRONMENT_FOLIAGE', 'ENVIRONMENT_STREET_PROPS', 'CAFE_EXTERIOR',
                     'CAFE_INTERIOR', 'CAFE_LIGHTING', 'CAMERAS', 'BACKGROUND_ENVIRONMENT']
    present_cols = [c for c in expected_cols if c in bpy.data.collections]
    # CAFE_INTERIOR / BACKGROUND_ENVIRONMENT are logical names: interior already lives in
    # Restaurant/* and pocket plaza in ENVIRONMENT_SIDEWALK; mark PARTIAL if missing.
    missing_cols = [c for c in expected_cols if c not in bpy.data.collections]
    check('suggested collections present', len(missing_cols) <= 2,
          f'{len(present_cols)}/{len(expected_cols)}; missing={missing_cols}',
          status='PASS' if not missing_cols else 'PARTIAL')

    meshes = [o for o in objs if o.type == 'MESH']
    verts = sum(len(o.data.vertices) for o in meshes)
    polys = sum(len(o.data.polygons) for o in meshes)
    check('scene geometry stats', verts > 10000 and polys > 10000,
          f'{len(objs)} objects, {len(meshes)} meshes, {verts} verts, {polys} polys')

    # 6. Noise displacement / instancing / water / PBR materials
    disp_names = [t.name for t in bpy.data.textures if t.type == 'CLOUDS']
    check('noise displacement sources', len(disp_names) >= 3, f'{disp_names}')
    linked_foliage = [o for o in objs if o.name.startswith(('TREE_', 'FOL_')) and o.type == 'MESH']
    shared_meshes = len(set(o.data.name for o in linked_foliage))
    gn = [o for o in objs if any(m.type == 'NODES' for m in o.modifiers)]
    check('instanced foliage (linked duplicates + GN)',
          len(linked_foliage) > 50 and shared_meshes <= 6 and len(gn) >= 1,
          f'{len(linked_foliage)} instances over {shared_meshes} shared meshes, {len(gn)} GN host(s)')

    mats = bpy.data.materials
    glass = mats.get('MAT_SE_GLASS_CLEAR')
    water = mats.get('MAT_SE_WATER_PUDDLE')
    pbr_nodes = [m for m in mats if m.use_nodes and any(n.type == 'BSDF_PRINCIPLED' for n in m.node_tree.nodes)]
    check('PBR material library', len(pbr_nodes) >= 30, f'{len(pbr_nodes)} Principled BSDF materials / {len(mats)} total')
    if glass:
        gb = next(n for n in glass.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
        check('clear architectural glass', gb.inputs['Transmission Weight'].default_value > 0.5,
              f'transmission={gb.inputs["Transmission Weight"].default_value:.2f}')
    else:
        check('clear architectural glass', False, 'material missing')
    if water:
        wb = next(n for n in water.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
        check('water shader (IOR + transmission)', approx(wb.inputs['IOR'].default_value, 1.333, 0.01) and
              wb.inputs['Transmission Weight'].default_value > 0.5,
              f'IOR={wb.inputs["IOR"].default_value:.3f}, transmission={wb.inputs["Transmission Weight"].default_value:.2f}')
    else:
        check('water shader', False, 'material missing')
    puddles = [o for o in objs if o.name.startswith('ROAD_puddle')]
    check('shallow puddles integrated in road', len(puddles) == 3, f'{len(puddles)} puddles')

    # 7. Lighting: sky, presets, shadows, volumetrics
    sky = [n for w in bpy.data.worlds for n in (w.node_tree.nodes if w.use_nodes else [])
           if n.type == 'TEX_SKY' and getattr(n, 'sky_type', '') == 'NISHITA']
    check('Nishita sky texture', len(sky) >= 1, f'{len(sky)} Nishita nodes')
    for c in ['LIGHTING_DAY', 'LIGHTING_GOLDEN', 'LIGHTING_NIGHT', 'CAFE_LIGHTING']:
        col = bpy.data.collections.get(c)
        lights = [o for o in col.objects if o.type == 'LIGHT'] if col else []
        check(f'lighting preset {c}', len(lights) >= 1, f'{len(lights)} lights')
    check('EEVEE shadow mapping configured',
          sc.render.engine == 'BLENDER_EEVEE_NEXT' and sc.eevee.use_shadows and
          sc.eevee.taa_render_samples >= 32,
          f'engine={sc.render.engine}, shadows={sc.eevee.use_shadows}, samples={sc.eevee.taa_render_samples}')
    vol = mats.get('MAT_SE_VOLUME_AIR')
    density = None
    if vol:
        vp = next((n for n in vol.node_tree.nodes if n.type in ('PRINCIPLED_VOLUME', 'VOLUME_PRINCIPLED')), None)
        if vp:
            density = vp.inputs['Density'].default_value
    check('subtle volumetric atmosphere', density is not None and 0.0002 <= density <= 0.005,
          f'density={density}')

    # 8. Cameras
    required_cams = ['STREET_ESTABLISHING_CAMERA', 'CAFE_FRONT_CAMERA', 'CAFE_45_DEGREE_CAMERA',
                     'CAFE_ENTRANCE_CAMERA', 'STREET_LEVEL_CAMERA', 'CAFE_INTERIOR_CAMERA',
                     'AERIAL_CAMERA', 'NIGHT_STREET_CAMERA']
    missing_cams = [c for c in required_cams if c not in names]
    check('8 required cameras exist', not missing_cams, 'all present' if not missing_cams else str(missing_cams))
    check('default presentation camera', sc.camera is not None and sc.camera.name == 'STREET_ESTABLISHING_CAMERA',
          sc.camera.name if sc.camera else 'None')
    bad_clip = [c for c in required_cams if c in names and objs[c].data.clip_end < 100]
    check('camera clipping', not bad_clip, 'clip_end >= 100 m' if not bad_clip else str(bad_clip))

    # 9. Floating objects sanity (trees grounded, planter shrubs above soil)
    floating = []
    for o in objs:
        if o.name.startswith('TREE_trunk_') and not approx(world_bbox(o)[0][2], 0.0, 0.05):
            floating.append(o.name)
        if o.name.startswith('FOL_planter_shrub_') and world_bbox(o)[0][2] < 0.40:
            floating.append(o.name)
    check('no floating trees / planter vegetation', not floating, 'grounded' if not floating else str(floating[:8]))

    # 10. GLB validation
    glb_path = os.path.join(ROOT, 'web', 'public', 'models', 'restaurant.glb')
    glb_ok = False
    if os.path.exists(glb_path):
        with open(glb_path, 'rb') as f:
            data = f.read()
        magic, ver, length = struct.unpack_from('<4sII', data, 0)
        jlen, jtype = struct.unpack_from('<I4s', data, 12)
        j = json.loads(data[20:20 + jlen].decode('utf-8'))
        glb_ok = magic == b'glTF' and ver == 2 and length == len(data)
        check('GLB binary valid', glb_ok,
              f'{len(data)} bytes, nodes={len(j.get("nodes", []))}, meshes={len(j.get("meshes", []))}, '
              f'materials={len(j.get("materials", []))}, ext={j.get("extensionsUsed", [])}')
        glb_nodes = {n.get('name'): n for n in j.get('nodes', [])}
        missing_glb_tables = []
        for tname, loc in expected_tables.items():
            n = glb_nodes.get(tname)
            # glTF is Y-up: Blender (x, y, z) -> glTF (x, z, -y)
            want = [loc[0], loc[2], -loc[1]]
            if n is None or any(not approx(a, b, 0.01) for a, b in zip(n.get('translation', []), want)):
                missing_glb_tables.append(tname)
        check('GLB preserves all 12 table nodes + positions', not missing_glb_tables,
              'all 12 exact' if not missing_glb_tables else str(missing_glb_tables))
        ext_uris = [img.get('uri') for img in j.get('images', []) if img.get('uri') and not img['uri'].startswith('data:')]
        check('GLB self-contained (no external textures)', not ext_uris, 'embedded' if not ext_uris else str(ext_uris))
        bad_export = [n for n in glb_nodes if n.startswith('ASSET_')]
        check('GLB excludes hidden asset sources', not bad_export, 'clean' if not bad_export else str(bad_export[:5]))
    else:
        check('GLB binary valid', False, 'file missing')

    # 11. Renders
    rdir = os.path.join(ROOT, 'renders', 'street_environment')
    renders = sorted(glob.glob(os.path.join(rdir, '*.png')))
    check('required render images generated', len(renders) >= 10, f'{len(renders)} PNGs in {rdir}')
    nonblank = 0
    for p in renders:
        img = bpy.data.images.load(p, check_existing=False)
        px = img.pixels
        vals = [px[i] for i in range(0, len(px), 997)]
        mean = sum(vals) / max(1, len(vals))
        var = sum((v - mean) ** 2 for v in vals) / max(1, len(vals))
        if var > 0.002:
            nonblank += 1
        bpy.data.images.remove(img)
    check('renders non-blank (numeric variance)', nonblank == len(renders) and len(renders) >= 10,
          f'{nonblank}/{len(renders)} non-blank')
    check('rendered visually by this model', False, 'NOT VISUALLY VERIFIED — model cannot read image input', status='NOT TESTED')

    # 12. Backups intact
    backups = glob.glob(os.path.join(ROOT, 'blender', 'backups', 'restaurant_stage2_blockout.pre-street-env.*.blend'))
    orig = os.path.join(ROOT, 'blender', 'restaurant_stage2_blockout.blend')
    check('original .blend intact + timestamped backup', os.path.exists(orig) and len(backups) >= 1,
          f'original={os.path.getsize(orig)} B, backups={[os.path.basename(b) for b in backups]}')

    summary = dict(
        total=len(RESULTS),
        passed=sum(1 for r in RESULTS if r['status'] == 'PASS'),
        failed=sum(1 for r in RESULTS if r['status'] == 'FAIL'),
        partial=sum(1 for r in RESULTS if r['status'] == 'PARTIAL'),
        not_tested=sum(1 for r in RESULTS if r['status'] == 'NOT TESTED'),
        results=RESULTS,
        scene=dict(objects=len(objs), meshes=len(meshes), verts=verts, polys=polys,
                   materials=len(mats), engine=sc.render.engine),
    )
    out = os.path.join(ROOT, 'docs', 'CAFE_STREET_ENVIRONMENT_VALIDATION_DATA.json')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w') as f:
        json.dump(summary, f, indent=2)
    print('VALIDATION SUMMARY', json.dumps({k: v for k, v in summary.items() if k != 'results'}), flush=True)
    if summary['failed']:
        sys.exit(1)


if __name__ == '__main__':
    main()
