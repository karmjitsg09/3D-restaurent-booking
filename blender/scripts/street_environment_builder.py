"""
Street Environment Builder — Photorealistic Urban Street Café
=============================================================

Transforms the approved Stage 3 restaurant into a complete, believable urban
street café environment while preserving every approved architectural element:
  * 25 m x 18 m footprint, 3.6 m exterior wall height, 0.20 m wall thickness
  * Entrance D-ENT-01, exits D-EXT-02 / D-EXT-03, all window openings W-01..W-08
  * D-INT-04 steel + glass screen with its central 0.92 m clear pass-through
  * table_T01..table_T12 and chair_Txx_xx names, positions, rotations, dimensions

Reproducible headless run (does NOT overwrite the original .blend):
  blender --background blender/restaurant_stage2_blockout.blend \
    --python blender/scripts/street_environment_builder.py -- \
    --out-blend blender/restaurant_street_environment.blend \
    --out-glb web/public/models/restaurant.glb \
    --render-dir renders/street_environment \
    --web-render-dir web/public/street-environment

Design notes:
  - Blender Z-up; café footprint X 0..25, Y 0..18, ground floor Z = 0.
  - South (Y = 0) is the main café frontage facing a 10.2 m two-lane avenue.
  - East (X = 25) has a 10 m side street so D-EXT-02 keeps clear exterior access.
  - Opposite the café (X 2..28, Y -30..-17.4) is a landscaped pocket plaza so
    architectural camera sightlines stay open and the café remains the focal point.
"""

import argparse
import json
import math
import os
import random
import shutil
import struct
import sys
import time
from mathutils import Vector, Euler

import bpy
import bmesh

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
RNG = random.Random(20301225)

# ---------------------------------------------------------------------------
# Coordinate / architectural constants (approved values — DO NOT CHANGE)
# ---------------------------------------------------------------------------
W, D, H, WT = 25.0, 18.0, 3.6, 0.20
SIDEWALK_Z = 0.0
ROAD_Z = -0.16
CURB_Y = -3.4
ROAD_SOUTH_Y = -13.6
SIDE_STREET_WEST_X = 27.8
SIDE_STREET_EAST_X = 37.8


# ---------------------------------------------------------------------------
# Core helpers
# ---------------------------------------------------------------------------

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)
    return path


def ensure_collection(name, parent=None):
    col = bpy.data.collections.get(name)
    if col is None:
        col = bpy.data.collections.new(name)
    target_root = parent if parent is not None else bpy.context.scene.collection
    if col.name not in target_root.children:
        target_root.children.link(col)
    return col


def link_to_collection(obj, collection):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    collection.objects.link(obj)


def assign_mat(obj, mat):
    if obj.data.materials:
        obj.data.materials[0] = mat
    else:
        obj.data.materials.append(mat)


def add_box(name, size, location, collection, material=None, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location, rotation=rotation)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    link_to_collection(obj, collection)
    if material:
        assign_mat(obj, material)
    return obj


def add_cylinder(name, radius, depth, location, collection, material=None, verts=16, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=radius, depth=depth,
                                        location=location, rotation=rotation)
    obj = bpy.context.active_object
    obj.name = name
    link_to_collection(obj, collection)
    if material:
        assign_mat(obj, material)
    return obj


def add_icosphere(name, radius, location, collection, material=None, subdivisions=1):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=subdivisions, radius=radius, location=location)
    obj = bpy.context.active_object
    obj.name = name
    link_to_collection(obj, collection)
    if material:
        assign_mat(obj, material)
    return obj


def add_subdivided_plane(name, size_x, size_y, location, collection, material=None, cuts=40):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=cuts, y_subdivisions=cuts,
                                    size=1, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = (size_x, size_y, 1)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    link_to_collection(obj, collection)
    if material:
        assign_mat(obj, material)
    return obj


def apply_noise_displacement(obj, strength=0.006, noise_scale=0.6, depth=2,
                             tex_type='CLOUDS', name='DISP_noise', direction='Z'):
    """Bake a low-strength Blender Displace modifier into geometry (glTF-safe)."""
    tex = bpy.data.textures.get('TEX_' + name)
    if tex is None:
        tex = bpy.data.textures.new('TEX_' + name, type=tex_type)
    tex.noise_scale = noise_scale
    tex.noise_depth = depth
    tex.use_fake_user = True
    mod = obj.modifiers.new(name=name, type='DISPLACE')
    mod.texture = tex
    mod.texture_coords = 'GLOBAL'
    mod.direction = direction
    mod.strength = strength
    mod.mid_level = 0.5
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier=mod.name)
    return obj


def join_meshes(objs, name, collection):
    objs = [o for o in objs if o and o.type == 'MESH']
    if not objs:
        return None
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    if len(objs) > 1:
        bpy.ops.object.join()
    obj = bpy.context.active_object
    # Bake the active object's transform so geometry is in world space with origin (0,0,0).
    # This is essential for join_meshes assets later reused as linked duplicates.
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    obj.name = name
    link_to_collection(obj, collection)
    return obj


def make_linked(name, source, location, collection, rotation=(0, 0, 0), scale=(1, 1, 1)):
    obj = source.copy()
    obj.data = source.data
    obj.name = name
    obj.location = location
    obj.rotation_euler = rotation
    obj.scale = scale
    collection.objects.link(obj)
    return obj


def aim_object(obj, target):
    direction = Vector(target) - Vector(obj.location)
    obj.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()


def set_bsdf(bsdf, name, value):
    if name in bsdf.inputs:
        bsdf.inputs[name].default_value = value


def make_text_mesh(name, text, size, location, collection, material,
                   extrude=0.015, rotation=(math.pi / 2, 0, 0), align='CENTER'):
    """Create 3D signage text as a glTF-safe mesh."""
    bpy.ops.object.text_add(location=location, rotation=rotation)
    obj = bpy.context.active_object
    obj.name = name
    obj.data.body = text
    obj.data.size = size
    obj.data.extrude = extrude
    obj.data.bevel_depth = 0.002
    obj.data.align_x = align
    obj.data.align_y = 'CENTER'
    bpy.ops.object.convert(target='MESH')
    obj = bpy.context.active_object
    link_to_collection(obj, collection)
    assign_mat(obj, material)
    return obj


# ---------------------------------------------------------------------------
# Reusable PBR material factory
# ---------------------------------------------------------------------------

MATS = {}


def pbr(name, base, roughness=0.65, metallic=0.0, noise_scale=1.2,
        color_var=0.10, bump=0.12, bump_dist=0.015, pattern='NOISE',
        transmission=0.0, ior=1.45, emission=None, emission_strength=0.0,
        coat=0.0, alpha=1.0, blend=False, scale_vec=(1.0, 1.0, 1.0)):
    """Build a reusable procedural Principled BSDF material."""
    mat = bpy.data.materials.get(name)
    if mat is None:
        mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    out.location = (700, 0)
    bsdf = nt.nodes.new('ShaderNodeBsdfPrincipled')
    bsdf.location = (400, 0)
    nt.links.new(bsdf.outputs['BSDF'], out.inputs['Surface'])

    set_bsdf(bsdf, 'Metallic', metallic)
    set_bsdf(bsdf, 'Roughness', roughness)
    set_bsdf(bsdf, 'IOR', ior)
    set_bsdf(bsdf, 'Alpha', alpha)
    set_bsdf(bsdf, 'Transmission Weight', transmission)
    set_bsdf(bsdf, 'Coat Weight', coat)
    set_bsdf(bsdf, 'Coat Roughness', 0.12)
    if emission is not None:
        set_bsdf(bsdf, 'Emission Color', (*emission, 1.0))
        set_bsdf(bsdf, 'Emission Strength', emission_strength)

    if blend:
        try:
            mat.surface_render_method = 'BLENDED'
        except Exception:
            pass
        mat.blend_method = 'BLEND'
        mat.use_transparent_shadow = True
    else:
        try:
            mat.surface_render_method = 'DITHERED'
        except Exception:
            pass
        mat.blend_method = 'OPAQUE'

    # Procedural texture network
    tc = nt.nodes.new('ShaderNodeTexCoord')
    tc.location = (-800, 0)
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.location = (-620, 0)
    mp.inputs['Scale'].default_value = scale_vec
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])

    node_type = {'NOISE': 'ShaderNodeTexNoise',
                 'VORONOI': 'ShaderNodeTexVoronoi',
                 'WAVE': 'ShaderNodeTexWave'}[pattern]
    tex = nt.nodes.new(node_type)
    tex.location = (-420, 80)
    nt.links.new(mp.outputs['Vector'], tex.inputs['Vector'])
    tex.inputs['Scale'].default_value = noise_scale
    if pattern == 'NOISE':
        tex.inputs['Detail'].default_value = 5.0
        tex.inputs['Roughness'].default_value = 0.62
    elif pattern == 'VORONOI':
        tex.inputs['Randomness'].default_value = 0.85
    elif pattern == 'WAVE':
        tex.inputs['Distortion'].default_value = 3.0
        tex.inputs['Detail'].default_value = 3.0

    # Base color variation
    c_dark = tuple(max(0.0, c * (1.0 - color_var)) for c in base[:3]) + (1.0,)
    c_light = tuple(min(1.0, c * (1.0 + color_var)) for c in base[:3]) + (1.0,)
    mix = nt.nodes.new('ShaderNodeMix')
    mix.data_type = 'RGBA'
    mix.location = (-120, 140)
    mix.inputs[6].default_value = c_dark
    mix.inputs[7].default_value = c_light
    color_out = next(o for o in mix.outputs if o.type == 'RGBA')
    fac_out = tex.outputs.get('Fac') or tex.outputs.get('Distance') or tex.outputs.get('Color')
    nt.links.new(fac_out, mix.inputs[0])
    nt.links.new(color_out, bsdf.inputs['Base Color'])

    # Roughness variation
    if bump > 0:
        rmap = nt.nodes.new('ShaderNodeMapRange')
        rmap.location = (-120, -80)
        rmap.inputs['From Min'].default_value = 0.2
        rmap.inputs['From Max'].default_value = 0.8
        rmap.inputs['To Min'].default_value = max(0.02, roughness - 0.09)
        rmap.inputs['To Max'].default_value = min(1.0, roughness + 0.09)
        nt.links.new(fac_out, rmap.inputs['Value'])
        nt.links.new(rmap.outputs['Result'], bsdf.inputs['Roughness'])

        bmp = nt.nodes.new('ShaderNodeBump')
        bmp.location = (140, -180)
        bmp.inputs['Strength'].default_value = bump
        bmp.inputs['Distance'].default_value = bump_dist
        nt.links.new(fac_out, bmp.inputs['Height'])
        nt.links.new(bmp.outputs['Normal'], bsdf.inputs['Normal'])

    MATS[name] = mat
    return mat


def build_materials():
    # Environment surfaces
    pbr('MAT_SE_ASPHALT', (0.105, 0.110, 0.118), 0.86, 0.0, 3.2, 0.22, 0.28, 0.014, 'VORONOI', scale_vec=(1, 1, 1))
    pbr('MAT_SE_ASPHALT_WEAR', (0.145, 0.148, 0.152), 0.92, 0.0, 1.1, 0.18, 0.18, 0.010, 'NOISE')
    pbr('MAT_SE_ROAD_PAINT', (0.78, 0.76, 0.68), 0.68, 0.0, 4.0, 0.06, 0.05, 0.003, 'NOISE')
    pbr('MAT_SE_ROAD_YELLOW', (0.76, 0.58, 0.16), 0.68, 0.0, 4.0, 0.05, 0.05, 0.003, 'NOISE')
    pbr('MAT_SE_CONCRETE', (0.47, 0.46, 0.44), 0.82, 0.0, 2.2, 0.10, 0.16, 0.010, 'NOISE')
    pbr('MAT_SE_PAVING_A', (0.55, 0.53, 0.50), 0.84, 0.0, 1.8, 0.12, 0.14, 0.008, 'NOISE')
    pbr('MAT_SE_PAVING_B', (0.49, 0.49, 0.48), 0.86, 0.0, 2.6, 0.10, 0.14, 0.008, 'NOISE')
    pbr('MAT_SE_PAVING_C', (0.59, 0.56, 0.51), 0.80, 0.0, 1.3, 0.10, 0.12, 0.008, 'NOISE')
    pbr('MAT_SE_CURB', (0.52, 0.51, 0.49), 0.82, 0.0, 2.0, 0.09, 0.16, 0.010, 'NOISE')
    pbr('MAT_SE_BRICK', (0.36, 0.20, 0.16), 0.84, 0.0, 6.5, 0.24, 0.30, 0.018, 'VORONOI')
    pbr('MAT_SE_PLASTER', (0.66, 0.63, 0.58), 0.88, 0.0, 2.5, 0.08, 0.14, 0.009, 'NOISE')
    pbr('MAT_SE_PLASTER_DARK', (0.27, 0.28, 0.30), 0.82, 0.0, 2.4, 0.10, 0.16, 0.010, 'NOISE')
    pbr('MAT_SE_STONE', (0.42, 0.40, 0.37), 0.74, 0.0, 3.5, 0.14, 0.20, 0.012, 'VORONOI')
    pbr('MAT_SE_ROOF', (0.20, 0.21, 0.22), 0.88, 0.05, 3.0, 0.12, 0.18, 0.012, 'NOISE')
    pbr('MAT_SE_METAL_DARK', (0.09, 0.10, 0.11), 0.38, 0.72, 4.0, 0.08, 0.06, 0.004, 'NOISE')
    pbr('MAT_SE_METAL_PAINTED', (0.17, 0.19, 0.21), 0.42, 0.35, 3.0, 0.07, 0.06, 0.004, 'NOISE')
    pbr('MAT_SE_METAL_BRASS', (0.58, 0.43, 0.22), 0.32, 0.82, 5.0, 0.06, 0.04, 0.002, 'NOISE')
    pbr('MAT_SE_METAL_IRON', (0.14, 0.14, 0.15), 0.55, 0.68, 6.0, 0.14, 0.14, 0.006, 'NOISE')
    pbr('MAT_SE_OAK', (0.38, 0.25, 0.15), 0.52, 0.0, 3.0, 0.20, 0.16, 0.008, 'WAVE', scale_vec=(0.4, 3.0, 0.4))
    pbr('MAT_SE_GLASS_CLEAR', (0.76, 0.86, 0.88), 0.04, 0.0, 0.4, 0.02, 0.0,
        transmission=0.92, ior=1.45, alpha=0.28, blend=True)
    pbr('MAT_SE_GLASS_TINT', (0.18, 0.26, 0.29), 0.08, 0.0, 0.5, 0.05, 0.0,
        transmission=0.62, ior=1.48, alpha=0.55, blend=True)
    pbr('MAT_SE_GLASS_DARK', (0.08, 0.12, 0.15), 0.12, 0.12, 0.6, 0.06, 0.0,
        transmission=0.30, ior=1.50, alpha=0.75, blend=True)
    pbr('MAT_SE_SIGN_BACK', (0.08, 0.09, 0.10), 0.48, 0.25, 3.0, 0.06, 0.05, 0.003, 'NOISE')
    pbr('MAT_SE_SIGN_GLOW', (0.95, 0.85, 0.62), 0.35, 0.0, 2.0, 0.02, 0.0,
        emission=(1.0, 0.80, 0.48), emission_strength=2.4)
    pbr('MAT_SE_LAMP_GLOW', (1.0, 0.88, 0.68), 0.25, 0.0, 1.0, 0.01, 0.0,
        emission=(1.0, 0.83, 0.56), emission_strength=4.0)
    pbr('MAT_SE_FOLIAGE_A', (0.13, 0.26, 0.11), 0.68, 0.0, 4.0, 0.28, 0.14, 0.008, 'NOISE')
    pbr('MAT_SE_FOLIAGE_B', (0.18, 0.32, 0.13), 0.70, 0.0, 5.0, 0.26, 0.12, 0.008, 'NOISE')
    pbr('MAT_SE_BARK', (0.20, 0.15, 0.11), 0.90, 0.0, 5.0, 0.20, 0.32, 0.020, 'WAVE', scale_vec=(2, 2, 0.5))
    pbr('MAT_SE_SOIL', (0.16, 0.12, 0.09), 0.95, 0.0, 6.0, 0.18, 0.26, 0.018, 'VORONOI')
    pbr('MAT_SE_WATER_PUDDLE', (0.10, 0.13, 0.15), 0.06, 0.0, 3.5, 0.08, 0.08, 0.003, 'WAVE',
        transmission=0.80, ior=1.333, coat=0.6, alpha=0.55, blend=True)
    pbr('MAT_SE_TACTILE', (0.72, 0.60, 0.20), 0.76, 0.0, 3.0, 0.08, 0.12, 0.006, 'NOISE')
    pbr('MAT_SE_FURNITURE', (0.22, 0.24, 0.26), 0.55, 0.12, 3.0, 0.10, 0.08, 0.005, 'NOISE')
    return MATS


# ---------------------------------------------------------------------------
# Procedural paving / curbs / road markings
# ---------------------------------------------------------------------------

def build_tiled_sidewalk(name, x0, x1, y0, y1, tile=0.8, z_top=0.0,
                         col=None, gap=0.010, jitter=0.003):
    """One efficient mesh containing individually varied concrete paving slabs."""
    bm = bmesh.new()
    nx = max(1, int(round((x1 - x0) / tile)))
    ny = max(1, int(round((y1 - y0) / tile)))
    dx = (x1 - x0) / nx
    dy = (y1 - y0) / ny
    paving_mats = [MATS['MAT_SE_PAVING_A'], MATS['MAT_SE_PAVING_B'], MATS['MAT_SE_PAVING_C']]
    for i in range(nx):
        for j in range(ny):
            xa = x0 + i * dx + gap / 2
            xb = x0 + (i + 1) * dx - gap / 2
            ya = y0 + j * dy + gap / 2
            yb = y0 + (j + 1) * dy - gap / 2
            zz = z_top + RNG.uniform(-jitter, jitter)
            v0 = bm.verts.new((xa, ya, zz))
            v1 = bm.verts.new((xb, ya, zz))
            v2 = bm.verts.new((xb, yb, zz))
            v3 = bm.verts.new((xa, yb, zz))
            f = bm.faces.new((v0, v1, v2, v3))
            f.material_index = (i * 7 + j * 13 + RNG.randint(0, 2)) % 3
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    for m in paving_mats:
        obj.data.materials.append(m)
    # Underlying bedding slab (prevents visible gaps / gives thickness at edges)
    add_box(name + '_bedding', (x1 - x0, y1 - y0, 0.16),
            ((x0 + x1) / 2, (y0 + y1) / 2, z_top - 0.085), col, MATS['MAT_SE_CONCRETE'])
    return obj


def build_curb_run(name, axis, start, end, fixed_coord, col, seg_len=1.0):
    """Curb-stone run made of individually jointed bevelled segments, one mesh."""
    parts = []
    n = max(1, int(math.ceil((end - start) / seg_len)))
    step = (end - start) / n
    for i in range(n):
        a = start + i * step + 0.006
        b = start + (i + 1) * step - 0.006
        mid = (a + b) / 2
        if axis == 'X':
            p = add_box(f'{name}_s{i}', (b - a, 0.20, 0.165),
                        (mid, fixed_coord, ROAD_Z + 0.0825), col, MATS['MAT_SE_CURB'])
        else:
            p = add_box(f'{name}_s{i}', (0.20, b - a, 0.165),
                        (fixed_coord, mid, ROAD_Z + 0.0825), col, MATS['MAT_SE_CURB'])
        parts.append(p)
    return join_meshes(parts, name, col)


def build_road_markings(col):
    parts_white, parts_yellow = [], []
    # East-west dashed centre line
    x = -20.0
    while x < 58.0:
        parts_yellow.append(add_box('SE_lane_dash', (2.8, 0.12, 0.006),
                                    (x + 1.4, -8.5, ROAD_Z + 0.004), col, MATS['MAT_SE_ROAD_YELLOW']))
        x += 6.0
    # Solid road edge lines
    parts_white.append(add_box('SE_edge_south', (82.0, 0.11, 0.006),
                               (19.0, ROAD_SOUTH_Y + 0.35, ROAD_Z + 0.004), col, MATS['MAT_SE_ROAD_PAINT']))
    parts_white.append(add_box('SE_edge_north', (82.0, 0.11, 0.006),
                               (19.0, CURB_Y - 0.35, ROAD_Z + 0.004), col, MATS['MAT_SE_ROAD_PAINT']))
    # Zebra crossing aligned with café entrance (X 7.0..10.2)
    y = CURB_Y - 0.75
    while y > ROAD_SOUTH_Y + 0.7:
        parts_white.append(add_box('SE_crossbar', (3.2, 0.48, 0.006),
                                   (8.6, y, ROAD_Z + 0.004), col, MATS['MAT_SE_ROAD_PAINT']))
        y -= 1.05
    # Stop line west of crossing
    parts_white.append(add_box('SE_stopline', (0.30, 5.8, 0.006),
                               (6.3, -6.5, ROAD_Z + 0.004), col, MATS['MAT_SE_ROAD_PAINT']))
    # Side-street centre dashes + crossing near rear exit Y 15.5
    y = -12.0
    while y < 32.0:
        parts_yellow.append(add_box('SE_side_dash', (0.12, 2.6, 0.006),
                                    (32.8, y + 1.3, ROAD_Z + 0.004), col, MATS['MAT_SE_ROAD_YELLOW']))
        y += 5.6
    x = SIDE_STREET_WEST_X + 0.7
    while x < SIDE_STREET_EAST_X - 0.6:
        parts_white.append(add_box('SE_side_crossbar', (0.45, 2.6, 0.006),
                                   (x, 15.5, ROAD_Z + 0.004), col, MATS['MAT_SE_ROAD_PAINT']))
        x += 0.95
    join_meshes(parts_white, 'ROAD_markings_white', col)
    join_meshes(parts_yellow, 'ROAD_markings_yellow', col)


def build_drain_and_manholes(col):
    # Manholes
    for idx, (x, y) in enumerate([(-4.0, -6.2), (18.5, -10.4), (32.8, 4.5)]):
        add_cylinder(f'ROAD_manhole_rim_{idx}', 0.36, 0.014, (x, y, ROAD_Z + 0.008),
                     col, MATS['MAT_SE_METAL_IRON'], 20)
        add_cylinder(f'ROAD_manhole_lid_{idx}', 0.31, 0.010, (x, y, ROAD_Z + 0.016),
                     col, MATS['MAT_SE_METAL_DARK'], 20)
        for k in range(3):
            add_box(f'ROAD_manhole_bar_{idx}_{k}', (0.52, 0.018, 0.005),
                    (x, y - 0.16 + k * 0.16, ROAD_Z + 0.022), col, MATS['MAT_SE_METAL_IRON'])
    # Gutter storm drains along south curb
    for idx, x in enumerate([3.2, 13.8, 24.4, 35.0]):
        add_box(f'ROAD_gutter_frame_{idx}', (0.62, 0.34, 0.018),
                (x, CURB_Y - 0.20, ROAD_Z + 0.008), col, MATS['MAT_SE_METAL_IRON'])
        bars = []
        for k in range(6):
            bars.append(add_box(f'ROAD_gutter_bar_{idx}_{k}', (0.026, 0.30, 0.010),
                                (x - 0.24 + k * 0.096, CURB_Y - 0.20, ROAD_Z + 0.018),
                                col, MATS['MAT_SE_METAL_DARK']))
        join_meshes(bars, f'ROAD_gutter_grate_{idx}', col)


def build_road(col):
    # Base asphalt with subtle procedural displacement (controlled 5 mm)
    road = add_subdivided_plane('ROAD_asphalt_main', 82.0, 10.2,
                                (19.0, (CURB_Y + ROAD_SOUTH_Y) / 2, ROAD_Z), col,
                                MATS['MAT_SE_ASPHALT'], cuts=56)
    apply_noise_displacement(road, strength=0.005, noise_scale=0.8, depth=2,
                             name='DISP_asphalt')
    # Side street split around the main road intersection to avoid coplanar Z-fighting
    side_north = add_subdivided_plane('ROAD_asphalt_side_north', 10.0, 36.4,
                                      ((SIDE_STREET_WEST_X + SIDE_STREET_EAST_X) / 2,
                                       (-3.4 + 33.0) / 2, ROAD_Z), col,
                                      MATS['MAT_SE_ASPHALT'], cuts=42)
    apply_noise_displacement(side_north, strength=0.005, noise_scale=0.9, depth=2,
                             name='DISP_asphalt')
    side_south = add_subdivided_plane('ROAD_asphalt_side_south', 10.0, 3.8,
                                      ((SIDE_STREET_WEST_X + SIDE_STREET_EAST_X) / 2,
                                       -15.5, ROAD_Z), col,
                                      MATS['MAT_SE_ASPHALT'], cuts=12)
    apply_noise_displacement(side_south, strength=0.005, noise_scale=0.9, depth=2,
                             name='DISP_asphalt')
    # Asphalt repair patches / surface wear
    wear = []
    for i, (x, y, sx, sy) in enumerate([
        (2.0, -5.2, 4.5, 2.0), (15.0, -10.0, 6.0, 2.4),
        (29.0, -6.0, 3.2, 1.6), (32.5, 10.0, 2.2, 5.0),
        (-7.0, -11.0, 5.0, 1.8), (22.0, -4.6, 3.6, 1.5),
    ]):
        wear.append(add_box(f'ROAD_wear_{i}', (sx, sy, 0.004),
                            (x, y, ROAD_Z + 0.003), col, MATS['MAT_SE_ASPHALT_WEAR'],
                            rotation=(0, 0, RNG.uniform(-0.15, 0.15))))
    join_meshes(wear, 'ROAD_surface_wear', col)
    build_road_markings(col)
    build_drain_and_manholes(col)
    # Shallow, natural puddles using the water shader (NOT flooding the street)
    for i, (x, y, sx, sy) in enumerate([(5.2, -11.6, 1.5, 0.8), (20.5, -4.4, 1.2, 0.6),
                                        (31.4, -2.0, 0.9, 1.3)]):
        p = add_subdivided_plane(f'ROAD_puddle_{i}', sx, sy, (x, y, ROAD_Z + 0.009),
                                 col, MATS['MAT_SE_WATER_PUDDLE'], cuts=6)
        # Slightly irregular elliptical outline
        for v in p.data.vertices:
            ang = math.atan2(v.co.y, v.co.x)
            r = 1.0 + 0.18 * math.sin(3 * ang + i) + 0.10 * math.cos(5 * ang)
            v.co.x *= r
            v.co.y *= r
        p.data.update()


def build_sidewalks(col):
    # Main south sidewalk (front of café)
    build_tiled_sidewalk('SW_south_paving', -20.0, 27.8, CURB_Y, 0.0, tile=0.8, col=col)
    # East sidewalk beside café and side street
    build_tiled_sidewalk('SW_east_paving', W, SIDE_STREET_WEST_X, 0.0, 34.0, tile=0.8, col=col)
    # Opposite sidewalk + pocket plaza pavement
    build_tiled_sidewalk('SW_opposite_paving', -20.0, 27.8, -17.4, ROAD_SOUTH_Y, tile=0.8, col=col)
    build_tiled_sidewalk('SW_plaza_paving', 2.0, 27.8, -30.0, -17.4, tile=1.0, col=col)
    # Across side street
    build_tiled_sidewalk('SW_far_east_paving', SIDE_STREET_EAST_X, 56.0, -17.4, 34.0, tile=1.0, col=col)
    # West side alley sidewalk + rear service yard (keeps D-EXT-03 clear)
    add_box('SW_west_service_walk', (3.4, 22.0, 0.16), (-1.7, 11.0, -0.08), col, MATS['MAT_SE_CONCRETE'])
    add_box('SW_rear_service_yard', (31.0, 4.0, 0.16), (13.5, 20.0, -0.08), col, MATS['MAT_SE_ASPHALT_WEAR'])
    # Curbs
    build_curb_run('SW_curb_south', 'X', -20.0, CURB_Y, 0, col) if False else None
    build_curb_run('SW_curb_south', 'X', -20.0, SIDE_STREET_WEST_X, CURB_Y - 0.10, col)
    build_curb_run('SW_curb_opposite', 'X', -20.0, SIDE_STREET_WEST_X, ROAD_SOUTH_Y + 0.10, col)
    build_curb_run('SW_curb_side_west', 'Y', CURB_Y, 34.0, SIDE_STREET_WEST_X - 0.10, col)
    build_curb_run('SW_curb_side_east', 'Y', -17.4, 34.0, SIDE_STREET_EAST_X + 0.10, col)
    # Curb ramp + tactile paving at pedestrian crossing (entrance alignment)
    ramp = add_box('SW_curb_ramp', (3.4, 0.85, 0.16), (8.6, CURB_Y + 0.42, -0.08),
                   col, MATS['MAT_SE_CONCRETE'], rotation=(math.radians(10.5), 0, 0))
    tactile = []
    for i in range(6):
        for j in range(3):
            tactile.append(add_box('SW_tactile', (0.16, 0.16, 0.006),
                                   (7.1 + i * 0.60, CURB_Y + 0.85 + j * 0.32, 0.004),
                                   col, MATS['MAT_SE_TACTILE']))
    join_meshes(tactile, 'SW_tactile_strip', col)
    # Subtle pavement cracks (dark narrow inlays)
    cracks = []
    for i, (x, y, length, ang) in enumerate([
        (-5.5, -1.6, 1.2, 0.4), (13.4, -2.6, 0.9, -0.7),
        (26.1, -1.1, 1.1, 0.2), (26.5, 12.0, 1.0, 0.5),
    ]):
        cracks.append(add_box(f'SW_crack_{i}', (length, 0.014, 0.003),
                              (x, y, 0.003), col, MATS['MAT_SE_METAL_DARK'],
                              rotation=(0, 0, ang)))
    join_meshes(cracks, 'SW_pavement_cracks', col)


# ---------------------------------------------------------------------------
# Procedural neighbouring urban buildings
# ---------------------------------------------------------------------------

def build_building(name, x0, y0, w, d, h, floors, wall_mat, trim_mat,
                   col, front='S', storefront_sign=None, balconies=False,
                   brick_pilasters=True, window_mat=None):
    """Build a complete urban commercial building with glazing, trim, roof, AC."""
    glass = window_mat or MATS['MAT_SE_GLASS_TINT']
    frame = MATS['MAT_SE_METAL_DARK']
    concrete = MATS['MAT_SE_CONCRETE']
    cx, cy = x0 + w / 2, y0 + d / 2
    parts_wall, parts_trim, parts_frame, parts_glass, parts_metal, parts_roof = [], [], [], [], [], []

    # Main mass
    parts_wall.append(add_box(f'{name}_mass', (w, d, h), (cx, cy, h / 2), col, wall_mat))
    # Ground floor plinth & cornice
    parts_trim.append(add_box(f'{name}_plinth', (w + 0.14, d + 0.14, 0.42), (cx, cy, 0.21), col, trim_mat))
    parts_trim.append(add_box(f'{name}_cornice', (w + 0.24, d + 0.24, 0.28), (cx, cy, h - 0.14), col, trim_mat))
    parts_roof.append(add_box(f'{name}_parapet_cap', (w + 0.28, d + 0.28, 0.10), (cx, cy, h + 0.05), col, MATS['MAT_SE_ROOF']))
    # Roof gravel & mechanical units
    parts_roof.append(add_box(f'{name}_roof_surface', (w - 0.3, d - 0.3, 0.04), (cx, cy, h + 0.01), col, MATS['MAT_SE_ROOF']))
    for k in range(2):
        ax = x0 + w * (0.28 + 0.42 * k)
        ay = y0 + d * (0.35 + 0.25 * k)
        parts_metal.append(add_box(f'{name}_ac_{k}', (1.3, 0.9, 0.7), (ax, ay, h + 0.38), col, MATS['MAT_SE_METAL_PAINTED']))
        parts_frame.append(add_cylinder(f'{name}_ac_fan_{k}', 0.28, 0.04,
                                        (ax, ay, h + 0.74), col, frame, 12))

    # Facade windows on front face
    floor_h = (h - 0.6) / floors
    bay = 2.6
    n_bays = max(2, int(w / bay))
    dx = w / n_bays
    for f in range(1, floors):
        zc = 0.45 + (f - 0.5) * floor_h
        for i in range(n_bays):
            xc = x0 + (i + 0.5) * dx
            wy = y0 - 0.03 if front == 'S' else y0 + d + 0.03
            # recessed dark frame + glass + mullion + sill
            parts_frame.append(add_box(f'{name}_wf', (1.35, 0.08, 1.45), (xc, wy, zc), col, frame))
            parts_glass.append(add_box(f'{name}_wg', (1.24, 0.04, 1.34), (xc, wy + (-0.05 if front == 'S' else 0.05), zc), col, glass))
            parts_trim.append(add_box(f'{name}_wsill', (1.50, 0.18, 0.08), (xc, wy, zc - 0.76), col, trim_mat))
            parts_frame.append(add_box(f'{name}_wmul', (0.04, 0.06, 1.34), (xc, wy + (-0.07 if front == 'S' else 0.07), zc), col, frame))
            if balconies and f >= 1 and i % 2 == 0:
                by = wy + (-0.55 if front == 'S' else 0.55)
                parts_trim.append(add_box(f'{name}_balc', (1.7, 1.0, 0.12), (xc, by, zc - 0.80), col, trim_mat))
                parts_metal.append(add_box(f'{name}_balcrail', (1.7, 0.05, 0.95),
                                           (xc, by + (-0.48 if front == 'S' else 0.48), zc - 0.28), col, frame))
    # Ground floor storefront (glazed band + awning)
    sy = y0 - 0.04 if front == 'S' else y0 + d + 0.04
    parts_frame.append(add_box(f'{name}_storeframe', (w - 0.8, 0.10, 2.45), (cx, sy, 1.65), col, frame))
    parts_glass.append(add_box(f'{name}_storeglass', (w - 1.0, 0.04, 2.28),
                               (cx, sy + (-0.06 if front == 'S' else 0.06), 1.65), col, glass))
    for i in range(1, n_bays):
        parts_frame.append(add_box(f'{name}_storemul', (0.08, 0.12, 2.35),
                                   (x0 + i * dx, sy + (-0.08 if front == 'S' else 0.08), 1.65), col, frame))
    ay = sy + (-0.55 if front == 'S' else 0.55)
    parts_metal.append(add_box(f'{name}_awning', (w - 0.6, 1.0, 0.10), (cx, ay, 3.02), col, MATS['MAT_SE_METAL_PAINTED'],
                               rotation=(math.radians(-8 if front == 'S' else 8), 0, 0)))
    if storefront_sign:
        parts_trim.append(add_box(f'{name}_signboard', (min(w - 2.0, 6.0), 0.10, 0.48),
                                  (cx, sy + (-0.12 if front == 'S' else 0.12), 3.32), col, MATS['MAT_SE_SIGN_BACK']))
        rot = (math.pi / 2, 0, 0) if front == 'S' else (math.pi / 2, 0, math.pi)
        make_text_mesh(f'{name}_sign_text', storefront_sign, 0.30,
                       (cx, sy + (-0.20 if front == 'S' else 0.20), 3.32),
                       col, MATS['MAT_SE_SIGN_GLOW'], rotation=rot)
    # Vertical pilasters / architectural rhythm
    if brick_pilasters:
        for i in range(n_bays + 1):
            px = x0 + i * dx
            parts_trim.append(add_box(f'{name}_pilaster', (0.16, 0.12, h - 0.6),
                                      (px, sy, (h - 0.6) / 2), col, trim_mat))
    # Downspout
    parts_metal.append(add_cylinder(f'{name}_downspout', 0.045, h - 0.4,
                                    (x0 + w - 0.15, sy, (h - 0.4) / 2), col, MATS['MAT_SE_METAL_IRON'], 8))
    join_meshes(parts_wall, f'{name}_walls', col)
    join_meshes(parts_trim, f'{name}_architectural_trim', col)
    join_meshes(parts_frame, f'{name}_window_frames', col)
    join_meshes(parts_glass, f'{name}_glazing', col)
    join_meshes(parts_metal, f'{name}_metalwork', col)
    join_meshes(parts_roof, f'{name}_roof', col)


def build_neighbourhood(col):
    # West neighbouring commercial building (brick, framed café sightline)
    build_building('BLD west_mercer', -15.0, 0.0, 14.6, 20.0, 11.4, 3,
                   MATS['MAT_SE_BRICK'], MATS['MAT_SE_STONE'], col,
                   front='S', storefront_sign='MERCER GOODS', balconies=True)
    # North backing building (clear of rear service yard Y 18..22)
    build_building('BLD north_foundry', -2.0, 22.0, 30.0, 12.0, 13.2, 4,
                   MATS['MAT_SE_PLASTER_DARK'], MATS['MAT_SE_CONCRETE'], col,
                   front='S', storefront_sign=None, balconies=False)
    # East building across the side street
    build_building('BLD east_offices', 38.0, -16.0, 14.0, 42.0, 12.6, 3,
                   MATS['MAT_SE_PLASTER'], MATS['MAT_SE_STONE'], col,
                   front='S', storefront_sign='CITY OFFICES', balconies=True)
    # Opposite side of avenue: west block
    build_building('BLD south_west', -18.0, -30.0, 20.0, 12.6, 10.2, 3,
                   MATS['MAT_SE_BRICK'], MATS['MAT_SE_STONE'], col,
                   front='N', storefront_sign='MARKET HALL', balconies=False)
    # Opposite side of avenue: east block (leaves pocket plaza X 2..28)
    build_building('BLD south_east', 28.0, -30.0, 26.0, 12.6, 12.0, 3,
                   MATS['MAT_SE_PLASTER'], MATS['MAT_SE_CONCRETE'], col,
                   front='N', storefront_sign='STUDIO 28', balconies=True)


# ---------------------------------------------------------------------------
# Café exterior upgrades (strictly preserving approved openings)
# ---------------------------------------------------------------------------

def build_cafe_exterior(col):
    glass = MATS['MAT_SE_GLASS_CLEAR']
    dark = MATS['MAT_SE_METAL_DARK']
    brass = MATS['MAT_SE_METAL_BRASS']
    stone = MATS['MAT_SE_STONE']
    plaster = MATS['MAT_SE_PLASTER']

    # Upgrade existing window marker materials to real transparent glass
    # (names, transforms, dimensions remain untouched)
    for o in bpy.data.objects:
        if o.name.startswith('W-') and o.name.endswith('_frame'):
            assign_mat(o, glass)
            o['se_glass_upgrade'] = True

    south_windows = [
        ('W-08_frame', 10.0, 1.6), ('W-01_frame', 16.7, 1.8),
        ('W-02_frame', 19.3, 1.8), ('W-03_frame', 21.9, 1.8),
        ('W-04_frame', 23.9, 1.4),
    ]
    east_windows = [('W-05_frame', 2.0, 2.0), ('W-06_frame', 7.5, 2.0), ('W-07_frame', 10.5, 2.0)]
    trim_parts, metal_parts = [], []
    for name, xc, ww in south_windows:
        y = -0.12
        zc, wh = 1.85, 1.90
        trim_parts.append(add_box('CF_win_sill_' + name, (ww + 0.24, 0.24, 0.09), (xc, y - 0.04, zc - wh / 2 - 0.04), col, stone))
        trim_parts.append(add_box('CF_win_head_' + name, (ww + 0.20, 0.12, 0.10), (xc, y, zc + wh / 2 + 0.05), col, stone))
        metal_parts.append(add_box('CF_win_jambL_' + name, (0.06, 0.10, wh + 0.06), (xc - ww / 2 - 0.03, y, zc), col, dark))
        metal_parts.append(add_box('CF_win_jambR_' + name, (0.06, 0.10, wh + 0.06), (xc + ww / 2 + 0.03, y, zc), col, dark))
        metal_parts.append(add_box('CF_win_mullion_' + name, (0.042, 0.08, wh), (xc, y - 0.03, zc), col, dark))
        metal_parts.append(add_box('CF_win_transom_' + name, (ww, 0.08, 0.042), (xc, y - 0.03, zc + 0.42), col, dark))
    for name, yc, ww in east_windows:
        x = W + 0.12
        zc, wh = 1.85, 1.90
        trim_parts.append(add_box('CF_win_sill_' + name, (0.24, ww + 0.24, 0.09), (x + 0.04, yc, zc - wh / 2 - 0.04), col, stone))
        trim_parts.append(add_box('CF_win_head_' + name, (0.12, ww + 0.20, 0.10), (x, yc, zc + wh / 2 + 0.05), col, stone))
        metal_parts.append(add_box('CF_win_jambS_' + name, (0.10, 0.06, wh + 0.06), (x, yc - ww / 2 - 0.03, zc), col, dark))
        metal_parts.append(add_box('CF_win_jambN_' + name, (0.10, 0.06, wh + 0.06), (x, yc + ww / 2 + 0.03, zc), col, dark))
        metal_parts.append(add_box('CF_win_mullion_' + name, (0.08, 0.042, wh), (x + 0.03, yc, zc), col, dark))

    # Exterior plaster pilasters & stone plinth, segmented to keep D-ENT-01 (X 7..9) clear
    for i, (xa, xb) in enumerate([(0.02, 6.85), (9.15, 24.98)]):
        trim_parts.append(add_box(f'CF_plinth_south_{i}', (xb - xa, 0.07, 0.42),
                                  ((xa + xb) / 2, -0.035, 0.21), col, stone))
    for px in [0.18, 5.9, 11.4, 15.5, 24.82]:
        trim_parts.append(add_box('CF_pilaster_south', (0.28, 0.08, H - 0.5),
                                  (px, -0.04, (H - 0.5) / 2), col, plaster))
    trim_parts.append(add_box('CF_cornice_south', (W + 0.22, 0.26, 0.22),
                              (W / 2, -0.11, H - 0.11), col, stone))
    trim_parts.append(add_box('CF_cornice_east', (0.26, D + 0.22, 0.22),
                              (W + 0.11, D / 2, H - 0.11), col, stone))
    trim_parts.append(add_box('CF_plinth_east', (0.07, D - 0.4, 0.42),
                              (W + 0.035, D / 2, 0.21), col, stone))
    join_meshes(trim_parts, 'CF_exterior_stone_trim', col)
    join_meshes(metal_parts, 'CF_exterior_window_metalwork', col)

    # Refined entrance at D-ENT-01 (X 7..9, Y 0.10, Z 0..2.40)
    entry = []
    entry.append(add_box('CF_entry_threshold', (2.05, 0.36, 0.018), (8.0, -0.06, 0.009), col, stone))
    for side, sx in [('L', 7.50), ('R', 8.50)]:
        entry.append(add_box(f'CF_entry_door_frame_{side}', (0.96, 0.07, 2.32),
                             (sx, -0.02, 1.16), col, glass))
        entry.append(add_box(f'CF_entry_stile_{side}', (0.07, 0.10, 2.34),
                             (sx + (-0.46 if side == 'L' else 0.46), -0.04, 1.17), col, dark))
        entry.append(add_cylinder(f'CF_entry_handle_{side}', 0.014, 0.44,
                                  (8.0 + (-0.10 if side == 'L' else 0.10), -0.09, 1.06), col, brass, 10))
    entry.append(add_box('CF_entry_mullion_center', (0.05, 0.10, 2.34), (8.0, -0.05, 1.17), col, dark))
    entry.append(add_box('CF_entry_transom', (2.0, 0.10, 0.06), (8.0, -0.04, 2.36), col, dark))
    # Entrance canopy with slim steel brackets
    entry.append(add_box('CF_entry_canopy', (3.0, 1.45, 0.09), (8.0, -0.72, 2.62), col, MATS['MAT_SE_METAL_PAINTED']))
    entry.append(add_box('CF_entry_canopy_trim', (3.06, 0.06, 0.14), (8.0, -1.43, 2.58), col, brass))
    for bx in [6.75, 9.25]:
        entry.append(add_box('CF_entry_bracket', (0.06, 1.2, 0.06), (bx, -0.65, 2.46), col, dark,
                             rotation=(math.radians(-12), 0, 0)))
    entry.append(add_box('CF_entry_doormat', (1.9, 0.7, 0.012), (8.0, -0.55, 0.008), col, MATS['MAT_SE_METAL_IRON']))
    join_meshes(entry, 'CF_entrance_assembly', col)

    # Restaurant identity signboard (approved project name)
    sign = []
    sign.append(add_box('CF_sign_backing', (9.4, 0.12, 0.62), (9.5, -0.17, 3.16), col, MATS['MAT_SE_SIGN_BACK']))
    sign.append(add_box('CF_sign_border_top', (9.5, 0.14, 0.035), (9.5, -0.19, 3.48), col, brass))
    sign.append(add_box('CF_sign_border_bottom', (9.5, 0.14, 0.035), (9.5, -0.19, 2.84), col, brass))
    join_meshes(sign, 'CF_signboard_structure', col)
    make_text_mesh('CF_sign_text_main', 'INDUSTRIAL URBAN', 0.34, (9.5, -0.245, 3.20),
                   col, MATS['MAT_SE_SIGN_GLOW'], extrude=0.018, rotation=(math.pi / 2, 0, 0))
    make_text_mesh('CF_sign_text_sub', 'RESTAURANT  &  CAFE', 0.12, (9.5, -0.245, 2.95),
                   col, MATS['MAT_SE_SIGN_GLOW'], extrude=0.008, rotation=(math.pi / 2, 0, 0))
    # Gooseneck sign lights
    for lx in [6.2, 12.8]:
        add_cylinder(f'CF_sign_light_arm_{lx}', 0.015, 0.34, (lx, -0.34, 3.55), col, dark, 8,
                     rotation=(math.pi / 2, 0, 0))
        add_cylinder(f'CF_sign_light_head_{lx}', 0.07, 0.10, (lx, -0.50, 3.48), col, dark, 12,
                     rotation=(math.radians(-35), 0, 0))
        add_cylinder(f'CF_sign_light_bulb_{lx}', 0.055, 0.02, (lx, -0.53, 3.44), col,
                     MATS['MAT_SE_LAMP_GLOW'], 12)

    # Exterior wall sconces (warm glow)
    sconces = []
    for sx in [2.4, 11.5, 15.5, 22.6]:
        sconces.append(add_box('CF_sconce_body', (0.14, 0.12, 0.30), (sx, -0.09, 2.86), col, dark))
        sconces.append(add_box('CF_sconce_glow', (0.10, 0.04, 0.22), (sx, -0.16, 2.86), col, MATS['MAT_SE_LAMP_GLOW']))
    join_meshes(sconces, 'CF_wall_sconces', col)

    # Outdoor bistro seating in the clear bay X 11.2..15.6 (entrance & crosswalk clear)
    bistro = []
    for ti, tx in enumerate([12.4, 14.3]):
        ty = -1.15
        bistro.append(add_cylinder(f'CF_bistro_table_top_{ti}', 0.32, 0.035, (tx, ty, 0.73), col, MATS['MAT_SE_OAK'], 20))
        bistro.append(add_cylinder(f'CF_bistro_table_post_{ti}', 0.035, 0.71, (tx, ty, 0.355), col, dark, 10))
        bistro.append(add_cylinder(f'CF_bistro_table_base_{ti}', 0.22, 0.025, (tx, ty, 0.013), col, dark, 16))
        for ci, cx in enumerate([tx - 0.52, tx + 0.52]):
            bistro.append(add_box(f'CF_bistro_seat_{ti}_{ci}', (0.38, 0.38, 0.04), (cx, ty, 0.45), col, MATS['MAT_SE_OAK']))
            bistro.append(add_box(f'CF_bistro_back_{ti}_{ci}', (0.38, 0.04, 0.42),
                                  (cx, ty + (0.17 if ci == 0 else -0.17), 0.68), col, dark))
            for lx in [-0.15, 0.15]:
                for ly in [-0.15, 0.15]:
                    bistro.append(add_box(f'CF_bistro_leg_{ti}_{ci}', (0.03, 0.03, 0.44),
                                          (cx + lx, ty + ly, 0.22), col, dark))
    join_meshes(bistro, 'CF_outdoor_bistro_seating', col)

    # A-frame menu board (left of entrance, clear of approach)
    menu = []
    menu.append(add_box('CF_menu_a', (0.52, 0.04, 0.90), (6.15, -1.42, 0.45), col, MATS['MAT_SE_OAK'],
                        rotation=(math.radians(12), 0, 0)))
    menu.append(add_box('CF_menu_b', (0.52, 0.04, 0.90), (6.15, -1.24, 0.45), col, MATS['MAT_SE_OAK'],
                        rotation=(math.radians(-12), 0, 0)))
    menu.append(add_box('CF_menu_panel', (0.42, 0.02, 0.68), (6.15, -1.47, 0.52), col, MATS['MAT_SE_SIGN_BACK'],
                        rotation=(math.radians(12), 0, 0)))
    join_meshes(menu, 'CF_menu_board', col)

    # Exterior planters (stone troughs with soil; foliage added later)
    planter_positions = [(1.2, -0.55, 1.4), (4.8, -0.55, 1.2), (11.8, -0.45, 1.1),
                         (15.2, -0.45, 1.1), (24.2, -0.55, 1.2), (25.55, 4.2, 1.4),
                         (25.55, 12.5, 1.4)]
    for i, (px, py, length) in enumerate(planter_positions):
        along_x = py < 0.5
        sx, sy = (length, 0.55) if along_x else (0.55, length)
        add_box(f'CF_planter_{i}', (sx, sy, 0.46), (px, py, 0.23), col, stone)
        add_box(f'CF_planter_soil_{i}', (sx - 0.10, sy - 0.10, 0.04), (px, py, 0.44), col, MATS['MAT_SE_SOIL'])
    return planter_positions


# ---------------------------------------------------------------------------
# Instanced foliage & street landscaping
# ---------------------------------------------------------------------------

def build_foliage_assets(col_hidden):
    """Create reusable procedural vegetation meshes (hidden source assets)."""
    # Leaf / shrub rosette (shared by linked duplicates)
    parts = []
    for k in range(7):
        ang = k * (2 * math.pi / 7)
        r = 0.13
        leaf = add_icosphere('ASSET_tmp_leaf', 0.11,
                             (math.cos(ang) * r, math.sin(ang) * r, RNG.uniform(-0.03, 0.06)),
                             col_hidden, MATS['MAT_SE_FOLIAGE_A'], 1)
        leaf.scale = (1.3, 0.75, 0.55)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        parts.append(leaf)
    shrub = join_meshes(parts, 'ASSET_shrub_rosette', col_hidden)
    apply_noise_displacement(shrub, strength=0.025, noise_scale=0.35, depth=2, name='DISP_foliage')

    # Ornamental tree canopy cluster
    cparts = []
    for k in range(9):
        px = RNG.uniform(-0.55, 0.55)
        py = RNG.uniform(-0.55, 0.55)
        pz = RNG.uniform(-0.35, 0.40)
        s = add_icosphere('ASSET_tmp_canopy', RNG.uniform(0.42, 0.62), (px, py, pz),
                          col_hidden, MATS['MAT_SE_FOLIAGE_B'], 1)
        cparts.append(s)
    canopy = join_meshes(cparts, 'ASSET_tree_canopy', col_hidden)
    apply_noise_displacement(canopy, strength=0.08, noise_scale=0.65, depth=2, name='DISP_canopy')

    # Tree trunk + primary branches
    tparts = [add_cylinder('ASSET_tmp_trunk', 0.16, 2.35, (0, 0, 1.175), col_hidden, MATS['MAT_SE_BARK'], 10)]
    for k in range(3):
        ang = k * (2 * math.pi / 3) + 0.4
        br = add_cylinder('ASSET_tmp_branch', 0.065, 0.95,
                          (math.cos(ang) * 0.26, math.sin(ang) * 0.26, 2.35), col_hidden, MATS['MAT_SE_BARK'], 8)
        br.rotation_euler = (math.sin(ang) * 0.55, -math.cos(ang) * 0.55, 0)
        tparts.append(br)
    trunk = join_meshes(tparts, 'ASSET_tree_trunk', col_hidden)

    # Ornamental grass tuft
    gparts = []
    for k in range(6):
        ang = k * (2 * math.pi / 6)
        blade = add_box('ASSET_tmp_blade', (0.035, 0.035, 0.42),
                        (math.cos(ang) * 0.06, math.sin(ang) * 0.06, 0.20), col_hidden,
                        MATS['MAT_SE_FOLIAGE_A'], rotation=(math.cos(ang) * 0.35, math.sin(ang) * 0.35, 0))
        gparts.append(blade)
    grass = join_meshes(gparts, 'ASSET_grass_tuft', col_hidden)
    return shrub, canopy, trunk, grass


def build_street_foliage(col, col_hidden, planter_positions):
    shrub, canopy, trunk, grass = build_foliage_assets(col_hidden)
    # Street trees with trunk pits; keep entrance X 7..10.2 and sign X 4.5..14.5 unobstructed
    trees = [(-11.0, -2.65), (-2.5, -2.65), (4.0, -2.65), (17.2, -2.65), (23.6, -2.65),
             (7.0, -19.5), (19.5, -20.0), (26.4, 6.0), (26.4, 15.5),
             (36.5, 3.5), (36.5, 13.0), (-9.0, -20.0)]
    pits = []
    for i, (tx, ty) in enumerate(trees):
        s = RNG.uniform(0.88, 1.20)
        make_linked(f'TREE_trunk_{i:02d}', trunk, (tx, ty, 0.0), col,
                    rotation=(0, 0, RNG.uniform(0, 6.28)), scale=(s, s, s))
        make_linked(f'TREE_canopy_{i:02d}', canopy, (tx, ty, 2.85 * s), col,
                    rotation=(0, 0, RNG.uniform(0, 6.28)), scale=(s * 1.25, s * 1.25, s))
        # Tree pit grate flush in sidewalk (joined into one mesh for efficiency)
        pits.append(add_box(f'TREE_pit_tmp_{i:02d}', (0.95, 0.95, 0.015),
                            (tx, ty, 0.006), col, MATS['MAT_SE_METAL_IRON']))
    join_meshes(pits, 'TREE_pits_grates', col)

    # Planter vegetation (instanced linked duplicates, varied scale/rotation)
    count = 0
    for i, (px, py, length) in enumerate(planter_positions):
        along_x = py < 0.5
        n = max(2, int(length / 0.38))
        for k in range(n):
            off = -length / 2 + (k + 0.5) * (length / n)
            sx = px + off if along_x else px
            sy = py if along_x else py + off
            sc = RNG.uniform(0.75, 1.25)
            make_linked(f'FOL_planter_shrub_{count:03d}', shrub, (sx, sy, 0.46 + 0.08 * sc), col,
                        rotation=(0, 0, RNG.uniform(0, 6.28)), scale=(sc, sc, sc))
            if k % 2 == 0:
                make_linked(f'FOL_planter_grass_{count:03d}', grass, (sx + 0.06, sy - 0.04, 0.46), col,
                            rotation=(0, 0, RNG.uniform(0, 6.28)), scale=(sc, sc, sc))
            count += 1

    # Pocket plaza landscaping (low shrubs, grasses, planter walls)
    for i, (x, y) in enumerate([(4.0, -18.2), (10.5, -18.2), (17.0, -18.2), (23.5, -18.2),
                                (4.0, -27.5), (12.0, -27.5), (21.0, -27.5)]):
        add_box(f'PLAZA_planter_{i}', (3.0, 1.1, 0.42), (x, y, 0.21), col, MATS['MAT_SE_STONE'])
        add_box(f'PLAZA_soil_{i}', (2.8, 0.9, 0.04), (x, y, 0.41), col, MATS['MAT_SE_SOIL'])
        for k in range(5):
            make_linked(f'FOL_plaza_{i}_{k}', shrub, (x - 1.0 + k * 0.5, y, 0.45), col,
                        rotation=(0, 0, RNG.uniform(0, 6.28)),
                        scale=(RNG.uniform(0.8, 1.3),) * 3)
    # Geometry Nodes instancing controller (Blender-side procedural instancing)
    gn_mod = create_geometry_nodes_foliage(col, col_hidden, shrub)
    return len(trees), count, gn_mod


def create_geometry_nodes_foliage(col, col_hidden, shrub):
    """Geometry Nodes 'Instance on Points' scatter for Blender-side instancing."""
    ng = bpy.data.node_groups.get('GN_StreetFoliage')
    if ng is None:
        ng = bpy.data.node_groups.new('GN_StreetFoliage', 'GeometryNodeTree')
    ng.nodes.clear()
    ng.interface.new_socket(name='Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    ng.interface.new_socket(name='Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    n_in = ng.nodes.new('NodeGroupInput')
    n_out = ng.nodes.new('NodeGroupOutput')
    n_grid = ng.nodes.new('GeometryNodeMeshGrid')
    n_grid.inputs['Size X'].default_value = 22.0
    n_grid.inputs['Size Y'].default_value = 3.0
    n_grid.inputs['Vertices X'].default_value = 26
    n_grid.inputs['Vertices Y'].default_value = 4
    n_rand = ng.nodes.new('FunctionNodeRandomValue')
    n_rand.data_type = 'FLOAT'
    n_rand.inputs['Min'].default_value = 0.65
    n_rand.inputs['Max'].default_value = 1.15
    n_obj = ng.nodes.new('GeometryNodeObjectInfo')
    n_obj.inputs['Object'].default_value = shrub
    n_inst = ng.nodes.new('GeometryNodeInstanceOnPoints')
    ng.links.new(n_grid.outputs['Mesh'], n_inst.inputs['Points'])
    ng.links.new(n_obj.outputs['Geometry'], n_inst.inputs['Instance'])
    ng.links.new(n_rand.outputs['Value'], n_inst.inputs['Scale'])
    ng.links.new(n_inst.outputs['Instances'], n_out.inputs['Geometry'])

    host = bpy.data.objects.new('GN_street_grass_scatter', bpy.data.meshes.new('GN_street_grass_host'))
    col.objects.link(host)
    host.location = (13.0, -27.5, 0.44)
    mod = host.modifiers.new('GN_StreetFoliage', 'NODES')
    mod.node_group = ng
    return mod


# ---------------------------------------------------------------------------
# Street furniture & lighting fixtures
# ---------------------------------------------------------------------------

def build_street_props(col, assets_col, light_col_night):
    dark = MATS['MAT_SE_METAL_DARK']
    painted = MATS['MAT_SE_METAL_PAINTED']
    iron = MATS['MAT_SE_METAL_IRON']
    glow = MATS['MAT_SE_LAMP_GLOW']
    oak = MATS['MAT_SE_OAK']

    # Street lamps (shared geometry via linked duplicates)
    pole_parts = [add_cylinder('ASSET_tmp_pole', 0.075, 4.65, (0, 0, 2.325), col, painted, 12),
                  add_cylinder('ASSET_tmp_base', 0.15, 0.30, (0, 0, 0.15), col, iron, 12)]
    arm = add_box('ASSET_tmp_arm', (0.07, 1.05, 0.07), (0, -0.50, 4.55), col, painted)
    arm.rotation_euler = (math.radians(10), 0, 0)
    pole_parts.append(arm)
    pole_parts.append(add_box('ASSET_tmp_head', (0.34, 0.62, 0.13), (0, -1.02, 4.48), col, painted))
    pole_parts.append(add_box('ASSET_tmp_lens', (0.26, 0.50, 0.025), (0, -1.02, 4.41), col, glow))
    lamp_src = join_meshes(pole_parts, 'ASSET_street_lamp', assets_col)
    lamp_positions = [(-12.0, -2.95, 0), (-1.0, -2.95, 0), (12.0, -2.95, 0),
                      (22.5, -2.95, 0), (26.55, 4.0, math.pi / 2), (26.55, 14.0, math.pi / 2),
                      (12.0, -14.2, math.pi)]
    for i, (x, y, rz) in enumerate(lamp_positions):
        make_linked(f'PROP_street_lamp_{i:02d}', lamp_src, (x, y, 0), col, rotation=(0, 0, rz))
        # Night-time light (off in day/golden)
        ld = bpy.data.lights.new(f'NIGHT_street_lamp_{i:02d}', type='POINT')
        ld.energy = 260.0
        ld.color = (1.0, 0.78, 0.50)
        ld.shadow_soft_size = 0.35
        lo = bpy.data.objects.new(f'NIGHT_street_lamp_{i:02d}', ld)
        lo.location = (x + (-0.9 if rz == math.pi / 2 else 0),
                       y + (1.02 if rz == 0 else (-1.02 if rz == math.pi else -0.9)), 4.35)
        light_col_night.objects.link(lo)

    # Bollards near pedestrian crossing (curb edges, clear of ramp)
    bollards = []
    for bx, by in [(6.35, -3.05), (10.85, -3.05), (6.35, -13.95), (10.85, -13.95)]:
        bollards.append(add_cylinder('PROP_bollard', 0.065, 0.85, (bx, by, 0.425), col, iron, 12))
        bollards.append(add_cylinder('PROP_bollard_band', 0.068, 0.06, (bx, by, 0.70), col,
                                     MATS['MAT_SE_SIGN_GLOW'], 12))
    join_meshes(bollards, 'PROP_crosswalk_bollards', col)

    # Benches (opposite plaza + east sidewalk)
    bench_src = None
    bparts = []
    for k in range(3):
        bparts.append(add_box('ASSET_tmp_bench_slat', (1.65, 0.12, 0.035), (0, -0.18 + k * 0.18, 0.44), col, oak))
    for k in range(2):
        bparts.append(add_box('ASSET_tmp_bench_back', (1.65, 0.035, 0.10), (0, 0.24, 0.62 + k * 0.14), col, oak))
    for lx in [-0.68, 0.68]:
        bparts.append(add_box('ASSET_tmp_bench_leg', (0.06, 0.52, 0.44), (lx, 0, 0.22), col, iron))
    bench_src = join_meshes(bparts, 'ASSET_street_bench', assets_col)
    for i, (bx, by, rz) in enumerate([(6.0, -19.2, 0), (14.0, -19.2, 0), (22.0, -19.2, 0),
                                      (26.55, 9.5, math.pi / 2)]):
        make_linked(f'PROP_bench_{i:02d}', bench_src, (bx, by, 0), col, rotation=(0, 0, rz))

    # Trash bins
    for i, (tx, ty) in enumerate([(5.4, -2.55), (24.4, -2.55), (26.55, 17.0)]):
        add_cylinder(f'PROP_bin_{i}', 0.21, 0.82, (tx, ty, 0.41), col, iron, 14)
        add_cylinder(f'PROP_bin_rim_{i}', 0.23, 0.05, (tx, ty, 0.83), col, dark, 14)

    # Bicycle rack (left sidewalk zone, clear of entry)
    rack = []
    for k in range(4):
        rack.append(add_cylinder('PROP_bike_hoop', 0.022, 0.75,
                                 (2.2 + k * 0.45, -1.35, 0.375), col, iron, 8))
        rack.append(add_cylinder('PROP_bike_arc', 0.022, 0.40,
                                 (2.2 + k * 0.45, -1.15, 0.72), col, iron, 8,
                                 rotation=(math.pi / 2, 0, 0)))
    join_meshes(rack, 'PROP_bicycle_rack', col)

    # Fire hydrant + pedestrian signal pole
    add_cylinder('PROP_hydrant_body', 0.12, 0.62, (4.4, -2.85, 0.31), col,
                 MATS['MAT_SE_METAL_PAINTED'], 12)
    add_cylinder('PROP_hydrant_cap', 0.14, 0.08, (4.4, -2.85, 0.65), col, iron, 12)
    add_cylinder('PROP_signal_pole', 0.06, 3.2, (10.9, -2.95, 1.6), col, dark, 10)
    add_box('PROP_signal_box', (0.24, 0.18, 0.52), (10.9, -2.95, 3.0), col, dark)
    add_box('PROP_signal_light', (0.14, 0.02, 0.14), (10.9, -3.05, 3.10), col, MATS['MAT_SE_SIGN_GLOW'])


# ---------------------------------------------------------------------------
# Lighting presets, sky & volumetric atmosphere
# ---------------------------------------------------------------------------

def build_lighting(col_day, col_golden, col_night, col_cafe, col_vol):
    sc = bpy.context.scene
    world = sc.world or bpy.data.worlds.new('WORLD_street')
    sc.world = world
    world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()
    w_out = nt.nodes.new('ShaderNodeOutputWorld')
    w_bg = nt.nodes.new('ShaderNodeBackground')
    w_sky = nt.nodes.new('ShaderNodeTexSky')
    w_sky.sky_type = 'NISHITA'
    w_sky.sun_disc = True
    w_sky.altitude = 120.0
    w_sky.air_density = 1.1
    w_sky.dust_density = 1.4
    w_sky.ozone_density = 1.0
    nt.links.new(w_sky.outputs['Color'], w_bg.inputs['Color'])
    nt.links.new(w_bg.outputs['Background'], w_out.inputs['Surface'])

    def light(name, ltype, location, energy, color, col, size=1.0, angle=None, shadow=True):
        ld = bpy.data.lights.new(name, type=ltype)
        ld.energy = energy
        ld.color = color
        ld.use_shadow = shadow
        if ltype == 'AREA':
            ld.size = size
        if ltype == 'SUN' and angle is not None:
            ld.angle = angle
        if ltype == 'POINT':
            ld.shadow_soft_size = size
        lo = bpy.data.objects.new(name, ld)
        lo.location = location
        col.objects.link(lo)
        return lo

    # DAYTIME (default)
    sun_day = light('DAY_sun', 'SUN', (28, -18, 30), 2.8, (1.0, 0.96, 0.90), col_day, angle=math.radians(0.8))
    aim_object(sun_day, (12.5, 9.0, 0.0))
    light('DAY_sky_fill', 'AREA', (12.5, -8.0, 14.0), 320.0, (0.82, 0.90, 1.0), col_day, size=16.0, shadow=False)
    # GOLDEN HOUR
    sun_gold = light('GOLDEN_sun', 'SUN', (42, -14, 10), 3.4, (1.0, 0.66, 0.36), col_golden, angle=math.radians(1.2))
    aim_object(sun_gold, (12.5, 9.0, 0.0))
    light('GOLDEN_fill', 'AREA', (10.0, -10.0, 9.0), 160.0, (0.72, 0.72, 0.95), col_golden, size=14.0, shadow=False)
    # NIGHTTIME
    light('NIGHT_moon_fill', 'SUN', (-20, 25, 30), 0.18, (0.55, 0.68, 1.0), col_night, angle=math.radians(3.0))
    # CAFE shared warm lighting (active in golden / night)
    for i, (x, y) in enumerate([(2.4, -0.5), (11.5, -0.5), (15.5, -0.5), (22.6, -0.5)]):
        light('CAFE_sconce_light_' + str(i), 'POINT', (x, y, 2.86), 55.0, (1.0, 0.74, 0.44),
              col_cafe, size=0.22, shadow=False)
    for i, x in enumerate([6.2, 12.8]):
        light('CAFE_sign_light_' + str(i), 'SPOT', (x, -0.55, 3.45), 140.0,
              (1.0, 0.82, 0.52), col_cafe, shadow=False)
        aim_object(bpy.data.objects['CAFE_sign_light_' + str(i)], (x, -0.15, 3.10))
    light('CAFE_entrance_light', 'POINT', (8.0, -0.8, 2.45), 120.0, (1.0, 0.80, 0.52), col_cafe, size=0.30)
    # Warm interior glow through windows
    for i, (x, y) in enumerate([(4.0, 3.0), (12.5, 7.0), (19.5, 3.0), (21.0, 9.0)]):
        light('CAFE_interior_glow_' + str(i), 'AREA', (x, y, 3.0), 180.0,
              (1.0, 0.78, 0.48), col_cafe, size=3.0, shadow=False)

    # Subtle atmospheric volume (never thick fog)
    vol_box = add_box('VOL_street_atmosphere', (110.0, 90.0, 26.0), (16.0, -2.0, 12.0), col_vol)
    vmat = bpy.data.materials.get('MAT_SE_VOLUME_AIR')
    if vmat is None:
        vmat = bpy.data.materials.new('MAT_SE_VOLUME_AIR')
    vmat.use_nodes = True
    vnt = vmat.node_tree
    vnt.nodes.clear()
    vo = vnt.nodes.new('ShaderNodeOutputMaterial')
    vp = vnt.nodes.new('ShaderNodeVolumePrincipled')
    vp.inputs['Color'].default_value = (0.86, 0.90, 0.96, 1.0)
    vp.inputs['Density'].default_value = 0.0012
    vp.inputs['Anisotropy'].default_value = 0.35
    vnt.links.new(vp.outputs['Volume'], vo.inputs['Volume'])
    assign_mat(vol_box, vmat)
    vol_box.display_type = 'WIRE'

    presets = {
        'DAYTIME': dict(sun_elevation=math.radians(32), sun_rotation=math.radians(155),
                        bg_strength=0.55, day=True, golden=False, night=False, cafe=False),
        'GOLDEN': dict(sun_elevation=math.radians(9), sun_rotation=math.radians(245),
                       bg_strength=0.42, day=False, golden=True, night=False, cafe=True),
        'NIGHT': dict(sun_elevation=math.radians(-7), sun_rotation=math.radians(180),
                      bg_strength=0.06, day=False, golden=False, night=True, cafe=True),
    }
    return nt, w_bg, w_sky, presets


def apply_lighting_preset(name, world_nodes, presets, cols):
    cfg = presets[name]
    w_bg, w_sky = world_nodes
    w_sky.sun_elevation = cfg['sun_elevation']
    w_sky.sun_rotation = cfg['sun_rotation']
    w_bg.inputs['Strength'].default_value = cfg['bg_strength']
    for key, col in cols.items():
        active = cfg[key]
        col.hide_viewport = not active
        col.hide_render = not active
    bpy.context.scene['presentation_lighting'] = name
    return cfg


# ---------------------------------------------------------------------------
# Camera system
# ---------------------------------------------------------------------------

def build_cameras(col):
    specs = [
        ('STREET_ESTABLISHING_CAMERA', (29.0, -16.5, 11.5), (12.0, 6.0, 2.0), 26),
        ('CAFE_FRONT_CAMERA', (12.5, -15.5, 3.2), (12.5, 2.0, 1.8), 28),
        ('CAFE_45_DEGREE_CAMERA', (31.0, -9.5, 7.5), (13.0, 5.0, 1.8), 30),
        ('CAFE_ENTRANCE_CAMERA', (8.0, -5.8, 2.0), (8.0, 1.2, 1.5), 32),
        ('STREET_LEVEL_CAMERA', (4.0, -12.0, 1.65), (14.0, 3.0, 1.8), 35),
        ('CAFE_INTERIOR_CAMERA', (5.0, 4.0, 2.3), (12.0, 9.0, 1.2), 24),
        ('AERIAL_CAMERA', (12.5, -6.0, 42.0), (12.5, 6.0, 0.0), 30),
        ('NIGHT_STREET_CAMERA', (22.0, -15.5, 4.5), (12.5, 1.5, 2.2), 30),
    ]
    out = {}
    for name, loc, target, lens in specs:
        cd = bpy.data.cameras.get(name) or bpy.data.cameras.new(name)
        cd.lens = lens
        cd.clip_start = 0.1
        cd.clip_end = 500.0
        obj = bpy.data.objects.get(name)
        if obj is None:
            obj = bpy.data.objects.new(name, cd)
            col.objects.link(obj)
        else:
            obj.data = cd
            link_to_collection(obj, col)
        obj.location = loc
        aim_object(obj, target)
        out[name] = obj
    bpy.context.scene.camera = out['STREET_ESTABLISHING_CAMERA']
    return out


# ---------------------------------------------------------------------------
# Render configuration & execution
# ---------------------------------------------------------------------------

def configure_render(sc, engine='BLENDER_EEVEE_NEXT', cycles_samples=48):
    sc.render.resolution_x = 1280
    sc.render.resolution_y = 720
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = 'PNG'
    sc.render.film_transparent = False
    sc.view_settings.view_transform = 'AgX'
    for look in ['AgX - Medium High Contrast', 'AgX - Punchy', 'Medium High Contrast']:
        try:
            sc.view_settings.look = look
            break
        except Exception:
            pass
    sc.view_settings.exposure = 0.10
    sc.view_settings.gamma = 1.0
    if engine == 'BLENDER_EEVEE_NEXT':
        sc.render.engine = 'BLENDER_EEVEE_NEXT'
        sc.eevee.taa_render_samples = 64
        sc.eevee.use_shadows = True
        sc.eevee.use_gtao = True
        sc.eevee.shadow_ray_count = 2
        sc.eevee.volumetric_samples = 32
        sc.eevee.use_volumetric_shadows = True
        try:
            sc.eevee.shadow_resolution_scale = 1.0
        except Exception:
            pass
        try:
            sc.eevee.shadow_pool_size = '1024'
        except Exception:
            pass
    else:
        sc.render.engine = 'CYCLES'
        sc.cycles.samples = cycles_samples
        sc.cycles.use_denoising = True
        sc.cycles.max_bounces = 6
        sc.cycles.diffuse_bounces = 3
        sc.cycles.glossy_bounces = 3
        sc.cycles.transmission_bounces = 4
        sc.cycles.volume_bounces = 1
        try:
            sc.cycles.device = 'GPU'
            prefs = bpy.context.preferences.addons.get('cycles')
            if prefs:
                cp = prefs.preferences
                cp.compute_device_type = 'OPTIX'
                cp.get_devices()
                for d in cp.devices:
                    d.use = (d.type == 'OPTIX')
        except Exception:
            sc.cycles.device = 'CPU'


def render_views(sc, cams, render_dir, web_render_dir, world_nodes, presets, cols):
    ensure_dir(render_dir)
    ensure_dir(web_render_dir)
    results = {}
    view_plan = [
        ('STREET_ESTABLISHING_CAMERA', 'DAYTIME'),
        ('CAFE_FRONT_CAMERA', 'DAYTIME'),
        ('CAFE_45_DEGREE_CAMERA', 'DAYTIME'),
        ('CAFE_ENTRANCE_CAMERA', 'DAYTIME'),
        ('STREET_LEVEL_CAMERA', 'DAYTIME'),
        ('CAFE_INTERIOR_CAMERA', 'DAYTIME'),
        ('AERIAL_CAMERA', 'DAYTIME'),
        ('NIGHT_STREET_CAMERA', 'NIGHT'),
    ]
    configure_render(sc, 'BLENDER_EEVEE_NEXT')
    for cam_name, preset in view_plan:
        apply_lighting_preset(preset, world_nodes, presets, cols)
        sc.camera = cams[cam_name]
        out = os.path.join(render_dir, cam_name + '.png')
        sc.render.filepath = out
        t0 = time.time()
        bpy.ops.render.render(write_still=True)
        shutil.copy2(out, os.path.join(web_render_dir, cam_name + '.png'))
        results[cam_name] = dict(preset=preset, bytes=os.path.getsize(out), seconds=round(time.time() - t0, 2))
        print('RENDER', cam_name, preset, results[cam_name], flush=True)
    # Two Cycles hero renders for higher quality
    configure_render(sc, 'CYCLES', cycles_samples=48)
    for cam_name, preset, fname in [
        ('STREET_ESTABLISHING_CAMERA', 'DAYTIME', 'HERO_DAY_cycles.png'),
        ('NIGHT_STREET_CAMERA', 'NIGHT', 'HERO_NIGHT_cycles.png'),
    ]:
        apply_lighting_preset(preset, world_nodes, presets, cols)
        sc.camera = cams[cam_name]
        out = os.path.join(render_dir, fname)
        sc.render.filepath = out
        t0 = time.time()
        bpy.ops.render.render(write_still=True)
        shutil.copy2(out, os.path.join(web_render_dir, fname))
        results[fname] = dict(preset=preset, bytes=os.path.getsize(out), seconds=round(time.time() - t0, 2))
        print('RENDER', fname, preset, results[fname], flush=True)
    # Restore default presentation state
    apply_lighting_preset('DAYTIME', world_nodes, presets, cols)
    sc.camera = cams['STREET_ESTABLISHING_CAMERA']
    configure_render(sc, 'BLENDER_EEVEE_NEXT')
    return results


# ---------------------------------------------------------------------------
# GLB export (preserving table identifiers / transforms, optimized for web)
# ---------------------------------------------------------------------------

def export_glb(path, exclude_cols):
    excluded = set()
    for cname in exclude_cols:
        c = bpy.data.collections.get(cname)
        if c:
            excluded.add(c)
            excluded.update(c.children_recursive)
    objs = []
    for o in bpy.data.objects:
        if any(c in excluded for c in o.users_collection):
            continue
        if o.type in {'MESH', 'EMPTY'} and not o.hide_render:
            objs.append(o)
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    if objs:
        bpy.context.view_layer.objects.active = objs[0]
    ensure_dir(os.path.dirname(path))
    bpy.ops.export_scene.gltf(
        filepath=path,
        export_format='GLB',
        use_selection=True,
        use_visible=False,
        use_renderable=False,
        export_apply=False,
        export_yup=True,
        export_materials='EXPORT',
        export_normals=True,
        export_texcoords=True,
        export_cameras=False,
        export_lights=False,
        export_animations=False,
        export_gpu_instances=False,
        export_shared_accessors=True,
        export_extras=True,
    )
    bpy.ops.object.select_all(action='DESELECT')
    with open(path, 'rb') as f:
        data = f.read()
    magic, version, length = struct.unpack_from('<4sII', data, 0)
    assert magic == b'glTF'
    n, _ = struct.unpack_from('<I4s', data, 12)
    j = json.loads(data[20:20 + n].decode('utf-8'))
    return dict(bytes=len(data), nodes=len(j.get('nodes', [])), meshes=len(j.get('meshes', [])),
                materials=len(j.get('materials', [])),
                extensions=j.get('extensionsUsed', []))


# ---------------------------------------------------------------------------
# Main pipeline
# ---------------------------------------------------------------------------

def parse_args():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument('--out-blend', default=os.path.join(ROOT, 'blender', 'restaurant_street_environment.blend'))
    ap.add_argument('--out-glb', default=os.path.join(ROOT, 'web', 'public', 'models', 'restaurant.glb'))
    ap.add_argument('--render-dir', default=os.path.join(ROOT, 'renders', 'street_environment'))
    ap.add_argument('--web-render-dir', default=os.path.join(ROOT, 'web', 'public', 'street-environment'))
    ap.add_argument('--no-render', action='store_true')
    return ap.parse_args(argv)


def snapshot_original_inventory():
    sc = bpy.context.scene
    meshes = [o for o in sc.objects if o.type == 'MESH']
    inv = {
        'objects': len(sc.objects),
        'meshes': len(meshes),
        'verts': sum(len(o.data.vertices) for o in meshes),
        'polys': sum(len(o.data.polygons) for o in meshes),
        'materials': len(bpy.data.materials),
        'tables': {f'table_T{i:02d}': [round(v, 4) for v in bpy.data.objects[f'table_T{i:02d}'].location]
                   for i in range(1, 13)},
        'chairs': sorted(o.name for o in sc.objects if o.name.startswith('chair_T')),
        'dint04': sorted(o.name for o in sc.objects if o.name.startswith('D-INT-04')),
        'openings': sorted(o.name for o in sc.objects if o.name.startswith(('D-ENT', 'D-EXT', 'W-'))),
    }
    return inv


def main():
    t_start = time.time()
    args = parse_args()
    sc = bpy.context.scene
    orig = snapshot_original_inventory()
    print('ORIGINAL INVENTORY', json.dumps({k: v for k, v in orig.items() if k != 'chairs'}), flush=True)
    print('ORIGINAL CHAIRS', len(orig['chairs']), flush=True)

    # Create timestamped backup of the original source file (never overwrite it)
    src_blend = bpy.data.filepath
    stamp = time.strftime('%Y%m%d_%H%M%S')
    backup_dir = ensure_dir(os.path.join(ROOT, 'blender', 'backups'))
    existing = [os.path.join(backup_dir, f) for f in os.listdir(backup_dir)
                if f.startswith('restaurant_stage2_blockout.pre-street-env.') and f.endswith('.blend')]
    backup = existing[0] if (existing and src_blend and
                             os.path.getsize(existing[0]) == os.path.getsize(src_blend)) else \
        os.path.join(backup_dir, f'restaurant_stage2_blockout.pre-street-env.{stamp}.blend')
    if src_blend and os.path.abspath(src_blend) != os.path.abspath(args.out_blend):
        if not os.path.exists(backup):
            shutil.copy2(src_blend, backup)
        print('BACKUP', backup, os.path.getsize(backup), flush=True)

    # Backup current web GLB before replacing
    glb_backup = os.path.join(ROOT, 'web', 'public', 'models', 'restaurant.pre-street-env.glb')
    if os.path.exists(args.out_glb) and not os.path.exists(glb_backup):
        shutil.copy2(args.out_glb, glb_backup)
        print('GLB BACKUP', glb_backup, os.path.getsize(glb_backup), flush=True)

    build_materials()

    cols = {
        'road': ensure_collection('ENVIRONMENT_ROAD'),
        'sidewalk': ensure_collection('ENVIRONMENT_SIDEWALK'),
        'buildings': ensure_collection('ENVIRONMENT_BUILDINGS'),
        'foliage': ensure_collection('ENVIRONMENT_FOLIAGE'),
        'assets': ensure_collection('ENVIRONMENT_ASSETS'),
        'props': ensure_collection('ENVIRONMENT_STREET_PROPS'),
        'cafe_ext': ensure_collection('CAFE_EXTERIOR'),
        'cameras': ensure_collection('CAMERAS'),
        'day': ensure_collection('LIGHTING_DAY'),
        'golden': ensure_collection('LIGHTING_GOLDEN'),
        'night': ensure_collection('LIGHTING_NIGHT'),
        'cafe_light': ensure_collection('CAFE_LIGHTING'),
        'vol': ensure_collection('VOLUMETRICS_STREET'),
    }
    # Assets are built visible (so bpy.ops.object.join works), then hidden before save/export
    cols['assets'].hide_viewport = False
    cols['assets'].hide_render = False

    print('BUILD ROAD...', flush=True)
    build_road(cols['road'])
    print('BUILD SIDEWALKS...', flush=True)
    build_sidewalks(cols['sidewalk'])
    print('BUILD NEIGHBOURING BUILDINGS...', flush=True)
    build_neighbourhood(cols['buildings'])
    print('BUILD CAFE EXTERIOR...', flush=True)
    planter_positions = build_cafe_exterior(cols['cafe_ext'])
    print('BUILD FOLIAGE...', flush=True)
    trees_n, planter_fol_n, gn_mod = build_street_foliage(cols['foliage'], cols['assets'], planter_positions)
    print('BUILD STREET PROPS...', flush=True)
    build_street_props(cols['props'], cols['assets'], cols['night'])
    print('BUILD LIGHTING & SKY...', flush=True)
    world_nt, w_bg, w_sky, presets = build_lighting(
        cols['day'], cols['golden'], cols['night'], cols['cafe_light'], cols['vol'])
    light_cols = {'day': cols['day'], 'golden': cols['golden'], 'night': cols['night'], 'cafe': cols['cafe_light']}
    apply_lighting_preset('DAYTIME', (w_bg, w_sky), presets, light_cols)
    print('BUILD CAMERAS...', flush=True)
    cams = build_cameras(cols['cameras'])

    # Shadow-casting configuration on all new visible meshes
    # (Blender 4.5 EEVEE has object-level shadow flags via visibility in Cycles)
    for col_key in ['road', 'sidewalk', 'buildings', 'foliage', 'props', 'cafe_ext']:
        for o in cols[col_key].objects:
            if o.type == 'MESH':
                if hasattr(o, 'visible_shadow'):
                    o.visible_shadow = True
                if hasattr(o, 'cast_shadow'):
                    o.cast_shadow = True
                if hasattr(o, 'receive_shadow'):
                    o.receive_shadow = True

    configure_render(sc, 'BLENDER_EEVEE_NEXT')
    cols['assets'].hide_viewport = True
    cols['assets'].hide_render = True

    # Save editable source .blend (excluding hidden original Stage3 collection noise)
    ensure_dir(os.path.dirname(args.out_blend))
    bpy.ops.wm.save_as_mainfile(filepath=args.out_blend)
    print('SAVED BLEND', args.out_blend, os.path.getsize(args.out_blend), flush=True)

    if not args.no_render:
        print('RENDERING VIEWS...', flush=True)
        render_stats = render_views(sc, cams, args.render_dir, args.web_render_dir,
                                    (w_bg, w_sky), presets, light_cols)
    else:
        render_stats = {}

    print('EXPORT GLB...', flush=True)
    exclude = ['CAMERAS', 'LIGHTING_DAY', 'LIGHTING_GOLDEN', 'LIGHTING_NIGHT',
               'CAFE_LIGHTING', 'VOLUMETRICS_STREET', 'ENVIRONMENT_ASSETS',
               '_BlenderOnly_Volumetrics', '_Cutters', '_FoliageSource',
               'Stage3_FoliageExport']
    glb_stats = export_glb(args.out_glb, exclude)
    print('GLB', json.dumps(glb_stats), flush=True)

    # Final scene stats + invariant check
    meshes = [o for o in sc.objects if o.type == 'MESH']
    summary = {
        'objects': len(sc.objects),
        'meshes': len(meshes),
        'verts': sum(len(o.data.vertices) for o in meshes),
        'polys': sum(len(o.data.polygons) for o in meshes),
        'materials': len(bpy.data.materials),
        'tables_preserved': all(f'table_T{i:02d}' in bpy.data.objects and
                                [round(v, 4) for v in bpy.data.objects[f'table_T{i:02d}'].location] ==
                                orig['tables'][f'table_T{i:02d}'] for i in range(1, 13)),
        'chairs_preserved': len(orig['chairs']) == sum(1 for o in sc.objects if o.name.startswith('chair_T')),
        'trees': trees_n,
        'planter_foliage': planter_fol_n,
        'gn_modifier': gn_mod.name if gn_mod else None,
        'render_stats': render_stats,
        'glb': glb_stats,
        'backup_blend': backup,
        'seconds': round(time.time() - t_start, 1),
    }
    print('SUMMARY', json.dumps(summary, indent=2), flush=True)
    ensure_dir(args.render_dir)
    with open(os.path.join(args.render_dir, 'build_summary.json'), 'w') as f:
        json.dump(summary, f, indent=2)


if __name__ == '__main__':
    main()
