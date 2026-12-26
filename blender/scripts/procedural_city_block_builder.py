"""
Procedural Modelling - Industrial Urban City Block
=================================================

Extends the approved café street environment into a complete procedural urban
block while preserving every approved architectural element:
  * 25 m x 18 m café footprint, 3.6 m wall height, 0.20 m wall thickness
  * D-ENT-01, D-EXT-02, D-EXT-03, W-01_frame..W-08_frame, D-INT-04 screen
  * table_T01..table_T12 exact names/positions, 48 chairs, booking compatibility

Works ONLY on a copied backup .blend; never writes to the original file.

Headless run:
  blender --background blender/backups/restaurant_street_environment.pre-city-block.<ts>.blend \
    --python blender/scripts/procedural_city_block_builder.py -- \
    --out-blend blender/restaurant_procedural_city_block.blend \
    --render-dir renders/procedural_city_block

Block layout (Blender Z-up):
  Café            X 0..25, Y 0..18
  3-storey north  X -2..28, Y 21.5..33.5 (behind café)
  2-storey west   X -15..-0.4, Y 0..20 (left of café)
  East + south    commercial buildings framing intersecting two-lane roads
  Reflecting-pool terrace  X 15.8..23.4, Y -2.80..-0.70 (front-right bay,
                  clear of D-ENT-01, crosswalk X 7..10.2, bistro bay X 11.2..15.6)
"""

import argparse
import json
import math
import os
import random
import sys
import time

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import street_environment_builder as seb

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
RNG = random.Random(20301227)

MATS = seb.MATS


def ensure_materials():
    """Bind existing PBR library and add city-block-specific materials."""
    for m in bpy.data.materials:
        MATS[m.name] = m
    seb.pbr('MAT_CB_TERRACE_TILE', (0.56, 0.54, 0.50), 0.72, 0.0, 2.4, 0.12, 0.16, 0.008, 'VORONOI')
    seb.pbr('MAT_CB_POOL_COPING', (0.30, 0.29, 0.28), 0.46, 0.0, 3.6, 0.12, 0.14, 0.008, 'NOISE')
    seb.pbr('MAT_CB_POOL_BASIN', (0.055, 0.070, 0.082), 0.32, 0.0, 2.0, 0.10, 0.06, 0.004, 'NOISE')
    seb.pbr('MAT_CB_WATER_REFLECT', (0.055, 0.085, 0.10), 0.035, 0.0, 1.8, 0.04, 0.06, 0.002, 'WAVE',
            transmission=0.72, ior=1.333, coat=0.85, alpha=0.62, blend=True)
    seb.pbr('MAT_CB_FLOWER_CORAL', (0.82, 0.28, 0.24), 0.62, 0.0, 6.0, 0.15, 0.10, 0.004, 'NOISE')
    seb.pbr('MAT_CB_FLOWER_GOLD', (0.90, 0.64, 0.18), 0.62, 0.0, 6.0, 0.15, 0.10, 0.004, 'NOISE')
    seb.pbr('MAT_CB_FLOWER_IVORY', (0.92, 0.88, 0.78), 0.66, 0.0, 6.0, 0.10, 0.08, 0.004, 'NOISE')
    seb.pbr('MAT_CB_FLOWER_VIOLET', (0.50, 0.30, 0.66), 0.62, 0.0, 6.0, 0.14, 0.10, 0.004, 'NOISE')
    return MATS


def ensure_collection(name):
    return seb.ensure_collection(name)


def col(name):
    return bpy.data.collections.get(name) or ensure_collection(name)


def snapshot_approved():
    tables = {}
    for o in bpy.data.objects:
        if o.name.startswith('table_T') and len(o.name) == 9:
            tables[o.name] = tuple(round(v, 5) for v in o.matrix_world.translation)
    chairs = sorted(o.name for o in bpy.data.objects if o.name.startswith('chair_T'))
    openings = sorted(o.name for o in bpy.data.objects
                      if o.name.startswith(('D-ENT-01', 'D-EXT-02', 'D-EXT-03', 'W-0')))
    screen = sorted(o.name for o in bpy.data.objects if o.name.startswith('D-INT-04'))
    walls = {n: tuple(round(v, 4) for v in bpy.data.objects[n].dimensions)
             for n in ['wall_ext_south', 'wall_ext_north', 'wall_ext_west', 'wall_ext_east']}
    return {'tables': tables, 'chairs': chairs, 'openings': openings, 'screen': screen, 'walls': walls}


def verify_approved(before):
    after = snapshot_approved()
    errors = []
    if after['tables'] != before['tables']:
        errors.append('table names/positions changed')
    if after['chairs'] != before['chairs']:
        errors.append('chair names/count changed')
    if after['openings'] != before['openings']:
        errors.append('door/window names changed')
    if after['screen'] != before['screen']:
        errors.append('D-INT-04 screen objects changed')
    if after['walls'] != before['walls']:
        errors.append('exterior wall dimensions changed')
    return errors, after


def delete_prefix(prefix):
    removed = 0
    for o in list(bpy.data.objects):
        if o.name.startswith(prefix):
            bpy.data.objects.remove(o, do_unlink=True)
            removed += 1
    return removed


# ---------------------------------------------------------------------------
# 1. Building massing: 3-storey behind, 2-storey left, east/south commercial
# ---------------------------------------------------------------------------

def replace_building(prefix, name, x0, y0, w, d, h, floors, wall_mat, trim_mat,
                     col, front='S', storefront_sign=None, balconies=False):
    delete_prefix(prefix)
    seb.build_building(name, x0, y0, w, d, h, floors, wall_mat, trim_mat, col,
                       front=front, storefront_sign=storefront_sign,
                       balconies=balconies, brick_pilasters=True)
    return (x0, y0, w, d, h, floors)


def build_block_buildings(col):
    specs = {}
    # Behind café: three-storey industrial-commercial building (3 x 3.5 m)
    specs['BLD_north_three_story'] = replace_building(
        'BLD north_foundry', 'BLD_north_three_story',
        -2.0, 21.5, 30.0, 12.0, 10.6, 3,
        MATS['MAT_SE_PLASTER_DARK'], MATS['MAT_SE_CONCRETE'], col,
        front='S', storefront_sign=None, balconies=False)
    # Left (west) of café: two-storey commercial building (2 x 3.8 m)
    specs['BLD_west_two_story'] = replace_building(
        'BLD west_mercer', 'BLD_west_two_story',
        -15.0, 0.0, 14.6, 20.0, 7.8, 2,
        MATS['MAT_SE_BRICK'], MATS['MAT_SE_STONE'], col,
        front='S', storefront_sign='MERCER GOODS', balconies=False)
    # East across the side street: commercial offices
    specs['BLD_east_offices'] = (-1, -1, -1, -1, 12.6, 3)  # unchanged existing
    # South across the avenue (open pocket plaza between the two blocks)
    specs['BLD_south_west'] = (-1, -1, -1, -1, 10.2, 3)
    specs['BLD_south_east'] = (-1, -1, -1, -1, 12.0, 3)
    # South-east corner infill beyond side street: 2-storey corner commercial
    specs['BLD_south_corner'] = replace_building(
        'BLD_south_corner', 'BLD_south_corner',
        38.0, -30.0, 14.0, 13.6, 7.8, 2,
        MATS['MAT_SE_BRICK'], MATS['MAT_SE_STONE'], col,
        front='N', storefront_sign='CORNER SUPPLY', balconies=False)
    return specs


def add_rooftop_hvac_details(col, roof_specs):
    """HVAC ducts, exhaust stacks, roof hatches and parapet rails on every block roof."""
    dark = MATS['MAT_SE_METAL_DARK']
    painted = MATS['MAT_SE_METAL_PAINTED']
    iron = MATS['MAT_SE_METAL_IRON']
    stone = MATS['MAT_SE_CONCRETE']
    groups = {'ducts': [], 'vents': [], 'rails': []}
    for name, (x0, y0, w, d, h, floors) in roof_specs.items():
        if w <= 0:
            continue
        cx, cy = x0 + w / 2, y0 + d / 2
        # Raised duct run + elbow
        groups['ducts'].append(seb.add_box(f'HVAC_{name}_duct', (w * 0.36, 0.42, 0.34),
                                           (cx - w * 0.16, cy - d * 0.18, h + 0.21), col, painted))
        groups['ducts'].append(seb.add_box(f'HVAC_{name}_duct2', (0.42, d * 0.28, 0.34),
                                           (cx + w * 0.02, cy - d * 0.30, h + 0.21), col, painted))
        # Two exhaust stacks with rain caps
        for k, (dx, dy) in enumerate([(0.26, 0.24), (-0.24, -0.28)]):
            sx, sy = cx + w * dx, cy + d * dy
            groups['vents'].append(seb.add_cylinder(f'HVAC_{name}_stack_{k}', 0.13, 0.85,
                                                    (sx, sy, h + 0.46), col, iron, 10))
            groups['vents'].append(seb.add_cylinder(f'HVAC_{name}_cap_{k}', 0.20, 0.06,
                                                    (sx, sy, h + 0.90), col, dark, 10))
        # Roof access hatch + perimeter safety railing
        groups['vents'].append(seb.add_box(f'HVAC_{name}_hatch', (1.15, 0.95, 0.28),
                                           (cx + w * 0.28, cy + d * 0.30, h + 0.16), col, dark))
        for edge_y in (y0 + 0.35, y0 + d - 0.35):
            groups['rails'].append(seb.add_box(f'HVAC_{name}_rail', (w - 0.8, 0.04, 0.04),
                                               (cx, edge_y, h + 0.92), col, iron))
            for k in range(5):
                px = x0 + 0.6 + k * (w - 1.2) / 4
                groups['rails'].append(seb.add_box(f'HVAC_{name}_railpost', (0.04, 0.04, 0.90),
                                                   (px, edge_y, h + 0.47), col, iron))
        # Parapet stone cap detail
        groups['rails'].append(seb.add_box(f'HVAC_{name}_parapet_edge', (w + 0.34, 0.18, 0.12),
                                           (cx, y0 - 0.04, h + 0.11), col, stone))
    for suffix, parts in groups.items():
        if parts:
            seb.join_meshes(parts, 'CB_rooftop_hvac_' + suffix, col)


# ---------------------------------------------------------------------------
# 2. Café 3D signage upgrade (deeper extruded letters + projecting blade sign)
# ---------------------------------------------------------------------------

def upgrade_signage(col):
    # Deepen existing extruded 3D lettering along its local extrusion axis
    for name, factor in [('CF_sign_text_main', 3.4), ('CF_sign_text_sub', 3.0)]:
        obj = bpy.data.objects.get(name)
        if obj and obj.type == 'MESH':
            for v in obj.data.vertices:
                v.co.z *= factor
            obj.data.update()
    # Projecting blade sign with double-sided 3D 'CAFE' letters (east corner)
    blade = []
    bx, by, bz = 24.45, -0.62, 3.05
    blade.append(seb.add_box('CB_blade_backing', (0.10, 1.25, 0.66), (bx, by, bz), col,
                             MATS['MAT_SE_SIGN_BACK']))
    blade.append(seb.add_box('CB_blade_frame', (0.14, 1.32, 0.05), (bx, by, bz + 0.34), col,
                             MATS['MAT_SE_METAL_BRASS']))
    blade.append(seb.add_box('CB_blade_arm', (0.06, 0.75, 0.06), (bx, -0.18, bz + 0.42), col,
                             MATS['MAT_SE_METAL_DARK']))
    seb.join_meshes(blade, 'CB_blade_sign_structure', col)
    seb.make_text_mesh('CB_blade_text_S', 'CAFE', 0.26, (bx - 0.075, by, bz), col,
                       MATS['MAT_SE_SIGN_GLOW'], extrude=0.035,
                       rotation=(math.pi / 2, 0, -math.pi / 2))
    seb.make_text_mesh('CB_blade_text_N', 'CAFE', 0.26, (bx + 0.075, by, bz), col,
                       MATS['MAT_SE_SIGN_GLOW'], extrude=0.035,
                       rotation=(math.pi / 2, 0, math.pi / 2))


# ---------------------------------------------------------------------------
# 3. Outdoor reflecting-pool terrace
# ---------------------------------------------------------------------------

def build_reflecting_pool_terrace(col):
    """Grid-paved café terrace with a shallow dark-stone reflecting pool."""
    x0, x1, y0, y1 = 15.80, 23.40, -2.80, -0.70
    tile = MATS['MAT_CB_TERRACE_TILE']
    coping = MATS['MAT_CB_POOL_COPING']
    basin_mat = MATS['MAT_CB_POOL_BASIN']
    water = MATS['MAT_CB_WATER_REFLECT']
    dark = MATS['MAT_SE_METAL_DARK']

    # Clear old terrace parts if rebuilding
    delete_prefix('TERRACE_')

    # Grid-tiled terrace deck (0.6 m square slabs, 8 mm joints, subtle jitter)
    tiles = []
    step = 0.6
    nx = int((x1 - x0) / step)
    ny = int((y1 - y0) / step)
    for i in range(nx):
        for j in range(ny):
            tx = x0 + (i + 0.5) * step
            ty = y0 + (j + 0.5) * step
            jitter = RNG.uniform(-0.003, 0.003)
            tiles.append(seb.add_box('TERRACE_tile', (step - 0.008, step - 0.008, 0.045),
                                     (tx, ty, 0.0225 + jitter), col, tile))
    seb.join_meshes(tiles, 'TERRACE_grid_paving', col)

    # Reflecting pool basin: X 16.45..22.75, Y -2.45..-1.05, shallow 0.24 m water
    px0, px1, py0, py1 = 16.45, 22.75, -2.45, -1.05
    pcx, pcy = (px0 + px1) / 2, (py0 + py1) / 2
    pw, pd = px1 - px0, py1 - py0
    rim_h, rim_t = 0.30, 0.16
    rim = []
    rim.append(seb.add_box('TERRACE_pool_rim_S', (pw + 2 * rim_t, rim_t, rim_h),
                           (pcx, py0 - rim_t / 2, 0.045 + rim_h / 2), col, coping))
    rim.append(seb.add_box('TERRACE_pool_rim_N', (pw + 2 * rim_t, rim_t, rim_h),
                           (pcx, py1 + rim_t / 2, 0.045 + rim_h / 2), col, coping))
    rim.append(seb.add_box('TERRACE_pool_rim_W', (rim_t, pd, rim_h),
                           (px0 - rim_t / 2, pcy, 0.045 + rim_h / 2), col, coping))
    rim.append(seb.add_box('TERRACE_pool_rim_E', (rim_t, pd, rim_h),
                           (px1 + rim_t / 2, pcy, 0.045 + rim_h / 2), col, coping))
    seb.join_meshes(rim, 'TERRACE_pool_coping', col)
    seb.add_box('TERRACE_pool_basin_floor', (pw, pd, 0.03), (pcx, pcy, 0.06), col, basin_mat)
    seb.add_box('TERRACE_reflecting_water', (pw, pd, 0.014), (pcx, pcy, 0.285), col, water)

    # Subtle fountain nozzles and three stepping-stone inlays in the water
    accents = []
    for k, fx in enumerate([18.0, 19.6, 21.2]):
        accents.append(seb.add_cylinder('TERRACE_fountain_nozzle', 0.045, 0.06,
                                        (fx, pcy, 0.305), col, dark, 10))
    for k, sx in enumerate([17.4, 19.6, 21.8]):
        accents.append(seb.add_box('TERRACE_stepping_stone', (0.42, 0.42, 0.04),
                                   (sx, pcy, 0.30), col, coping))
    seb.join_meshes(accents, 'TERRACE_pool_details', col)

    # Terrace seating + planters flanking the pool (clear of café entrance/crossing)
    seats = []
    for sx in [16.15, 23.05]:
        seats.append(seb.add_box('TERRACE_bench_seat', (0.44, 1.20, 0.045),
                                 (sx, pcy, 0.45), col, MATS['MAT_SE_OAK']))
        seats.append(seb.add_box('TERRACE_bench_back', (0.04, 1.20, 0.42),
                                 (sx + (-0.19 if sx < 20 else 0.19), pcy, 0.68), col, dark))
        for ly in [-0.48, 0.48]:
            seats.append(seb.add_box('TERRACE_bench_leg', (0.40, 0.05, 0.43),
                                     (sx, pcy + ly, 0.24), col, dark))
    seb.join_meshes(seats, 'TERRACE_benches', col)

    # Two new flower planters at terrace corners
    flower_planters = []
    for i, (fx, fy) in enumerate([(16.2, -0.95), (23.0, -0.95), (16.2, -2.50), (23.0, -2.50)]):
        seb.add_box(f'TERRACE_planter_{i}', (0.46, 0.46, 0.44), (fx, fy, 0.265), col, coping)
        seb.add_box(f'TERRACE_planter_soil_{i}', (0.36, 0.36, 0.03), (fx, fy, 0.485), col,
                    MATS['MAT_SE_SOIL'])
        flower_planters.append((fx, fy, 0.50))
    return flower_planters


# ---------------------------------------------------------------------------
# 4. Flower planters with low-poly blossom clusters
# ---------------------------------------------------------------------------

def add_flower_planters(col, extra_planters):
    """Add colorful low-poly flower heads to all café, plaza and terrace planters."""
    delete_prefix('FLOWER_')
    flower_mats = [MATS['MAT_CB_FLOWER_CORAL'], MATS['MAT_CB_FLOWER_GOLD'],
                   MATS['MAT_CB_FLOWER_IVORY'], MATS['MAT_CB_FLOWER_VIOLET']]
    # Existing café troughs
    cafe_troughs = [(1.2, -0.55, 1.4), (4.8, -0.55, 1.2), (11.8, -0.45, 1.1),
                    (15.2, -0.45, 1.1), (24.2, -0.55, 1.2), (25.55, 4.2, 1.4),
                    (25.55, 12.5, 1.4)]
    heads = []
    idx = 0
    for px, py, length in cafe_troughs:
        along_x = py < 0.5
        n = max(3, int(length / 0.32))
        for k in range(n):
            off = -length / 2 + (k + 0.5) * (length / n)
            fx = px + off if along_x else px + RNG.uniform(-0.10, 0.10)
            fy = py if along_x else py + off
            h = RNG.uniform(0.56, 0.72)
            heads.append(seb.add_icosphere(f'FLOWER_head_{idx}', 0.055,
                                           (fx, fy, h), col, flower_mats[idx % 4], subdivisions=1))
            idx += 1
    # Plaza planters
    for pi, (x, y) in enumerate([(4.0, -18.2), (10.5, -18.2), (17.0, -18.2), (23.5, -18.2),
                                 (4.0, -27.5), (12.0, -27.5), (21.0, -27.5)]):
        for k in range(7):
            fx = x - 1.15 + k * 0.38
            fy = y + RNG.uniform(-0.28, 0.28)
            heads.append(seb.add_icosphere(f'FLOWER_head_{idx}', 0.065,
                                           (fx, fy, RNG.uniform(0.49, 0.62)), col,
                                           flower_mats[(pi + k) % 4], subdivisions=1))
            idx += 1
    # Terrace flower planters
    for pi, (fx, fy, fz) in enumerate(extra_planters):
        for k in range(4):
            ox = RNG.uniform(-0.11, 0.11)
            oy = RNG.uniform(-0.11, 0.11)
            heads.append(seb.add_icosphere(f'FLOWER_head_{idx}', 0.06,
                                           (fx + ox, fy + oy, fz + RNG.uniform(0.06, 0.22)),
                                           col, flower_mats[(pi + k) % 4], subdivisions=1))
            idx += 1
    # Join per material to keep draw calls low
    for mi, mat in enumerate(flower_mats):
        subset = [o for j, o in enumerate(heads) if j % 4 == mi]
        if subset:
            seb.join_meshes(subset, f'FLOWER_blossoms_{mi}', col)


# ---------------------------------------------------------------------------
# 5. L-shaped streetlamps (rebuild shared asset + re-link instances)
# ---------------------------------------------------------------------------

def upgrade_l_shaped_lamps(col, assets_col):
    """Replace the shared lamp mesh with a crisp L-shaped pole + elbow + luminaire."""
    painted = MATS['MAT_SE_METAL_PAINTED']
    iron = MATS['MAT_SE_METAL_IRON']
    glow = MATS['MAT_SE_LAMP_GLOW']
    parts = [
        seb.add_cylinder('LAMP_tmp_base', 0.16, 0.32, (0, 0, 0.16), col, iron, 12),
        seb.add_cylinder('LAMP_tmp_pole', 0.070, 4.45, (0, 0, 2.225), col, painted, 12),
        seb.add_cylinder('LAMP_tmp_elbow', 0.070, 0.50, (0, -0.25, 4.42), col, painted, 12,
                         rotation=(math.pi / 2, 0, 0)),
        seb.add_box('LAMP_tmp_arm', (0.09, 1.05, 0.09), (0, -0.75, 4.45), col, painted),
        seb.add_box('LAMP_tmp_brace', (0.05, 0.62, 0.05), (0, -0.28, 4.12), col, iron,
                    rotation=(math.radians(-42), 0, 0)),
        seb.add_box('LAMP_tmp_head', (0.30, 0.56, 0.13), (0, -1.22, 4.36), col, painted),
        seb.add_box('LAMP_tmp_lens', (0.24, 0.46, 0.025), (0, -1.22, 4.285), col, glow),
    ]
    new_src = seb.join_meshes(parts, 'ASSET_street_lamp_L', assets_col)
    # Bake world transform so the shared asset sits at origin like the old one
    # (parts were built around origin, so join already gives origin-centred geometry)

    # Re-link all existing lamp instances to the new L-shaped mesh
    relinked = 0
    for o in bpy.data.objects:
        if o.name.startswith('PROP_street_lamp_') and o.type == 'MESH':
            o.data = new_src.data
            relinked += 1
    # Two extra L-lamps at the east side street and west avenue
    for i, (x, y, rz) in enumerate([(-7.0, -2.95, 0.0), (26.55, 19.0, math.pi / 2)]):
        seb.make_linked(f'PROP_street_lamp_L_extra_{i:02d}', new_src, (x, y, 0), col,
                        rotation=(0, 0, rz))
    return relinked


def relocate_terrace_trees():
    """Move the two newly-created frontage trees that occupied the terrace bay."""
    moves = {4: (2.5, -16.5), 5: (24.5, -16.5)}
    for idx, (tx, ty) in moves.items():
        for prefix in ('TREE_trunk_', 'TREE_canopy_'):
            o = bpy.data.objects.get(f'{prefix}{idx:02d}')
            if o:
                o.location.x = tx
                o.location.y = ty


# ---------------------------------------------------------------------------
# 6. Cameras & rendering
# ---------------------------------------------------------------------------

def add_block_cameras(col):
    specs = [
        ('CB_TOP_DOWN_CITY_BLOCK', 'ORTHO', (13.0, -3.0, 98.0), (13.0, -3.0, 0.0), 84.0),
        ('CB_STREET_LEVEL_CAFE', 'PERSP', (9.5, -15.6, 1.75), (13.5, 0.5, 2.0), None),
        ('CB_45_DEGREE_ARCHITECTURAL', 'PERSP', (46.0, -34.0, 23.0), (12.0, 2.0, 3.2), None),
    ]
    out = {}
    for name, ctype, loc, target, ortho in specs:
        cd = bpy.data.cameras.new(name)
        cd.type = ctype
        cd.clip_start = 0.1
        cd.clip_end = 500.0
        if ortho is not None:
            cd.ortho_scale = ortho
        else:
            cd.lens = 32.0 if '45_DEGREE' in name else 28.0
        co = bpy.data.objects.new(name, cd)
        col.objects.link(co)
        co.location = loc
        seb.aim_object(co, target)
        out[name] = co
    return out


def render_block_views(sc, cams, render_dir):
    os.makedirs(render_dir, exist_ok=True)
    # Cycles 48 samples with denoising for clean, reviewable architectural stills
    sc.render.engine = 'CYCLES'
    sc.cycles.samples = 48
    sc.cycles.use_denoising = True
    sc.cycles.sample_clamp_direct = 20.0
    sc.cycles.sample_clamp_indirect = 8.0
    sc.cycles.max_bounces = 6
    sc.cycles.diffuse_bounces = 3
    sc.cycles.glossy_bounces = 3
    sc.cycles.transmission_bounces = 4
    sc.cycles.volume_bounces = 1
    sc.render.resolution_x = 1440
    sc.render.resolution_y = 810
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = 'PNG'
    sc.render.image_settings.color_mode = 'RGBA'

    stats = {}
    for key, cam in cams.items():
        sc.camera = cam
        out_path = os.path.join(render_dir, key + '.png')
        sc.render.filepath = out_path
        t0 = time.time()
        bpy.ops.render.render(write_still=True)
        seconds = round(time.time() - t0, 2)
        stats[key + '.png'] = {'bytes': os.path.getsize(out_path), 'seconds': seconds,
                               'resolution': '1440x810', 'engine': 'CYCLES', 'samples': 48}
        print('CB_RENDER', key, stats[key + '.png'], flush=True)
    return stats


def parse_args():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument('--out-blend', required=True)
    ap.add_argument('--render-dir', required=True)
    ap.add_argument('--summary', default=None)
    ap.add_argument('--no-render', action='store_true')
    return ap.parse_args(argv)


def main():
    t_start = time.time()
    args = parse_args()
    source_backup = bpy.data.filepath
    print('CB_START', source_backup, flush=True)
    before = snapshot_approved()
    ensure_materials()
    col_buildings = col('ENVIRONMENT_BUILDINGS')
    col_terrace = col('CB_REFLECTING_POOL_TERRACE')
    col_props = col('ENVIRONMENT_STREET_PROPS')
    col_flowers = col('ENVIRONMENT_FOLIAGE')
    col_cafe = col('CAFE_EXTERIOR')
    col_assets = col('ENVIRONMENT_ASSETS')
    col_cams = col('CAMERAS')

    print('CB_BUILDING MASSING...', flush=True)
    roof_specs = build_block_buildings(col_buildings)
    print('CB_ROOFTOP HVAC...', flush=True)
    add_rooftop_hvac_details(col_buildings, roof_specs)
    print('CB_SIGNAGE...', flush=True)
    upgrade_signage(col_cafe)
    print('CB_REFLECTING POOL TERRACE...', flush=True)
    extra_planters = build_reflecting_pool_terrace(col_terrace)
    relocate_terrace_trees()
    print('CB_FLOWER PLANTERS...', flush=True)
    add_flower_planters(col_flowers, extra_planters)
    print('CB_L-SHAPED LAMPS...', flush=True)
    relinked = upgrade_l_shaped_lamps(col_props, col_assets)
    cams = add_block_cameras(col_cams)

    errors, after = verify_approved(before)
    if errors:
        raise RuntimeError('Approved geometry changed: ' + '; '.join(errors))
    print('CB_APPROVED PRESERVED: tables=%d chairs=%d openings=%d screen=%d' %
          (len(after['tables']), len(after['chairs']), len(after['openings']), len(after['screen'])), flush=True)

    sc = bpy.context.scene
    sc.camera = cams['CB_45_DEGREE_ARCHITECTURAL']
    # Ensure daytime preset active and isolate legacy Stage 3 lights / volumes
    # (the original 'Lighting' collection has 2 extra suns + 1600-2200 W spots
    #  that overexpose Cycles when left enabled alongside the new preset).
    for cname, active in [('LIGHTING_DAY', True), ('LIGHTING_GOLDEN', False),
                          ('LIGHTING_NIGHT', False), ('CAFE_LIGHTING', False),
                          ('Lighting', False)]:
        c = bpy.data.collections.get(cname)
        if c:
            c.hide_render = not active
            c.hide_viewport = not active
    for o in bpy.data.objects:
        if o.name.startswith(('VOL_atmosphere', 'VOL_shaft_vol_')):
            o.hide_render = True
            o.hide_viewport = True
    # Avoid double sun (Nishita sun disc + DAY_sun) and clamp bright caustic spikes
    for n in sc.world.node_tree.nodes:
        if n.type == 'TEX_SKY':
            n.sun_disc = False
    sc.view_settings.exposure = 0.0
    os.makedirs(os.path.dirname(os.path.abspath(args.out_blend)), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=args.out_blend)
    print('CB_SAVED', args.out_blend, os.path.getsize(args.out_blend), flush=True)

    render_stats = {} if args.no_render else render_block_views(sc, cams, args.render_dir)
    summary = {
        'source_backup': source_backup,
        'out_blend': args.out_blend,
        'objects': len(sc.objects),
        'meshes': sum(1 for o in sc.objects if o.type == 'MESH'),
        'verts': sum(len(o.data.vertices) for o in sc.objects if o.type == 'MESH'),
        'polys': sum(len(o.data.polygons) for o in sc.objects if o.type == 'MESH'),
        'tables': len(after['tables']), 'chairs': len(after['chairs']),
        'relinked_lamps': relinked,
        'roof_specs': {k: list(v) for k, v in roof_specs.items()},
        'renders': render_stats,
        'seconds': round(time.time() - t_start, 2),
    }
    summary_path = args.summary or os.path.join(args.render_dir, 'city_block_build_summary.json')
    os.makedirs(os.path.dirname(os.path.abspath(summary_path)), exist_ok=True)
    with open(summary_path, 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2)
    print('CB_SUMMARY', json.dumps(summary), flush=True)


if __name__ == '__main__':
    main()
