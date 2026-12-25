"""
Stage 3 — Procedural PBR, Noise Displacement, Instanced Foliage, Water,
Sky Lighting, Shadow Mapping and Volumetric Light Upgrade.

Operates on the existing Stage 2 .blend (preserves every table_T01..T12 node,
its name and its world position so booking hit-testing keeps working).

Run:
  blender --background blender/restaurant_stage2_blockout.blend \
    --python blender/scripts/stage3_material_effects.py -- \
    --out-blend blender/restaurant_stage2_blockout.blend \
    --out-glb web/public/models/restaurant.glb \
    --render-dir docs/stage-3/renders \
    --manifest web/public/stage-3/scene-effects.json

Stage 3 adds:
  1. Noise displacement (baked Clouds/Distorted-noise Displace modifiers on
     subdivided procedural stonewall / soil / stone-rim geometry)
  2. Procedural modelling (lathed ceramic planters, tapered pendant lamps,
     acoustic wood slat partitions, courtyard deck, water basin, ceiling rails)
  3. Instanced foliage (Geometry Nodes Instance-on-Points from one procedural
     leaf-cluster mesh; exported via EXT_mesh_gpu_instancing when available)
  4. PBR materials (Principled BSDF with procedural Noise/Wave/Voronoi feeding
     Base Color, Metallic, Roughness, Bump, Transmission, Coat, Subsurface)
  5. Shadow mapping (shadow-casting sun + spot lights, EEVEE/Cycles shadows)
  6. Water shader (Principled transmission + wave/noise bump in Blender;
     animated GLSL ripple/fresnel water shader in the WebGL application)
  7. Volumetric light (Nishita sky + Principled Volume atmosphere + spot
     volume_factor god-rays + translucent shaft meshes; app-side additive
     volumetric cone shaders driven by the exported manifest)
  8. Sky lighting (Nishita physical sky world; drei <Sky> in the application)
"""

import argparse
import json
import math
import os
import random
import sys

import bpy
import bmesh
from mathutils import Vector, Euler

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
random.seed(2030)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


def ensure_collection(name, parent=None):
    col = bpy.data.collections.get(name)
    if col is None:
        col = bpy.data.collections.new(name)
    if parent is None:
        if col.name not in bpy.context.scene.collection.children:
            bpy.context.scene.collection.children.link(col)
    else:
        if col.name not in parent.children:
            parent.children.link(col)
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


def set_in(node, name, value):
    if name in node.inputs:
        node.inputs[name].default_value = value


def add_box(name, size, location, collection, material=None, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location, rotation=rotation)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = (size[0], size[1], size[2])
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    link_to_collection(obj, collection)
    if material:
        assign_mat(obj, material)
    return obj


def add_uv_sphere(name, radius, location, collection, material=None, segments=16, rings=8):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments, ring_count=rings, radius=radius, location=location)
    obj = bpy.context.active_object
    obj.name = name
    link_to_collection(obj, collection)
    if material:
        assign_mat(obj, material)
    return obj


def add_cone(name, r1, r2, depth, location, collection, material=None, verts=20, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2, depth=depth,
                                    location=location, rotation=rotation)
    obj = bpy.context.active_object
    obj.name = name
    link_to_collection(obj, collection)
    if material:
        assign_mat(obj, material)
    return obj


def add_cylinder(name, radius, depth, location, collection, material=None, verts=20):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=radius, depth=depth, location=location)
    obj = bpy.context.active_object
    obj.name = name
    link_to_collection(obj, collection)
    if material:
        assign_mat(obj, material)
    return obj


def add_subdivided_panel(name, size, location, collection, material, cuts=14):
    """Create a subdivided box with enough topology for real mesh displacement."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    link_to_collection(obj, collection)
    if material:
        assign_mat(obj, material)
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True)
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.update()
    return obj


def apply_noise_displacement(obj, strength=0.02, noise_scale=0.4, depth=3,
                             tex_type='CLOUDS', name='NoiseDisplace'):
    """Bake a real Blender Displace modifier into mesh geometry (glTF-safe)."""
    tex = bpy.data.textures.get(f'TEX_{name}')
    if tex is None:
        tex = bpy.data.textures.new(f'TEX_{name}', type=tex_type)
    tex.noise_scale = noise_scale
    tex.noise_depth = depth
    mod = obj.modifiers.new(name=name, type='DISPLACE')
    mod.texture = tex
    mod.texture_coords = 'LOCAL'
    mod.direction = 'NORMAL'
    mod.strength = strength
    mod.mid_level = 0.5
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.modifier_apply(modifier=mod.name)
    obj.select_set(False)
    return obj


def add_lathe(name, profile, location, collection, material, segments=24):
    """Procedural surface of revolution from (radius, z) profile pairs."""
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    rings = []
    for r, z in profile:
        ring = []
        for i in range(segments):
            a = 2 * math.pi * i / segments
            ring.append(bm.verts.new((r * math.cos(a), r * math.sin(a), z)))
        rings.append(ring)
    for j in range(len(rings) - 1):
        for i in range(segments):
            ni = (i + 1) % segments
            bm.faces.new((rings[j][i], rings[j][ni], rings[j + 1][ni], rings[j + 1][i]))
    bm.normal_update()
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    obj.location = location
    link_to_collection(obj, collection)
    assign_mat(obj, material)
    return obj


# ---------------------------------------------------------------------------
# 4. PBR materials (procedural shader node networks)
# ---------------------------------------------------------------------------

def pbr_material(name, base, roughness=0.5, metallic=0.0, *,
                 noise_scale=8.0, noise_detail=5.0, bump=0.05,
                 color_var=0.12, coat=0.0, transmission=0.0, ior=1.45,
                 alpha=1.0, emission=None, emission_strength=0.0,
                 subsurface=0.0, wave=False, voronoi=False):
    """Build a full Principled BSDF PBR material with procedural variation."""
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    out.location = (700, 0)
    bsdf = nt.nodes.new('ShaderNodeBsdfPrincipled')
    bsdf.location = (380, 0)
    nt.links.new(bsdf.outputs['BSDF'], out.inputs['Surface'])

    tex_coord = nt.nodes.new('ShaderNodeTexCoord')
    tex_coord.location = (-900, 0)

    noise = nt.nodes.new('ShaderNodeTexNoise')
    noise.location = (-650, 120)
    noise.inputs['Scale'].default_value = noise_scale
    noise.inputs['Detail'].default_value = noise_detail
    noise.inputs['Roughness'].default_value = 0.62
    nt.links.new(tex_coord.outputs['Object'], noise.inputs['Vector'])

    src = noise.outputs['Fac']
    if wave:
        w = nt.nodes.new('ShaderNodeTexWave')
        w.location = (-650, -140)
        w.wave_type = 'BANDS'
        w.bands_direction = 'X'
        w.inputs['Scale'].default_value = 5.0
        w.inputs['Distortion'].default_value = 7.5
        w.inputs['Detail'].default_value = 4.0
        nt.links.new(tex_coord.outputs['Object'], w.inputs['Vector'])
        mix = nt.nodes.new('ShaderNodeMix')
        mix.data_type = 'FLOAT'
        mix.location = (-420, 40)
        mix.inputs['Factor'].default_value = 0.65
        nt.links.new(noise.outputs['Fac'], mix.inputs['A'])
        nt.links.new(w.outputs['Fac'], mix.inputs['B'])
        src = mix.outputs['Result']
    elif voronoi:
        v = nt.nodes.new('ShaderNodeTexVoronoi')
        v.location = (-650, -140)
        v.inputs['Scale'].default_value = noise_scale * 1.5
        nt.links.new(tex_coord.outputs['Object'], v.inputs['Vector'])
        mix = nt.nodes.new('ShaderNodeMix')
        mix.data_type = 'FLOAT'
        mix.location = (-420, 40)
        mix.inputs['Factor'].default_value = 0.35
        nt.links.new(noise.outputs['Fac'], mix.inputs['A'])
        nt.links.new(v.outputs['Distance'], mix.inputs['B'])
        src = mix.outputs['Result']

    # Base color variation via ColorRamp
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.location = (-160, 220)
    lo = tuple(max(0.0, c * (1.0 - color_var)) for c in base[:3]) + (1.0,)
    hi = tuple(min(1.0, c * (1.0 + color_var)) for c in base[:3]) + (1.0,)
    ramp.color_ramp.elements[0].position = 0.18
    ramp.color_ramp.elements[0].color = lo
    ramp.color_ramp.elements[1].position = 0.82
    ramp.color_ramp.elements[1].color = hi
    nt.links.new(src, ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], bsdf.inputs['Base Color'])

    # Roughness variation
    rramp = nt.nodes.new('ShaderNodeMapRange')
    rramp.location = (-160, -40)
    rramp.inputs['From Min'].default_value = 0.0
    rramp.inputs['From Max'].default_value = 1.0
    rramp.inputs['To Min'].default_value = max(0.02, roughness - 0.12)
    rramp.inputs['To Max'].default_value = min(1.0, roughness + 0.12)
    nt.links.new(src, rramp.inputs['Value'])
    nt.links.new(rramp.outputs['Result'], bsdf.inputs['Roughness'])

    # Bump / normal
    if bump > 0:
        bnode = nt.nodes.new('ShaderNodeBump')
        bnode.location = (120, -220)
        bnode.inputs['Strength'].default_value = bump
        bnode.inputs['Distance'].default_value = 0.04
        nt.links.new(src, bnode.inputs['Height'])
        nt.links.new(bnode.outputs['Normal'], bsdf.inputs['Normal'])

    set_in(bsdf, 'Metallic', metallic)
    set_in(bsdf, 'IOR', ior)
    set_in(bsdf, 'Alpha', alpha)
    set_in(bsdf, 'Coat Weight', coat)
    set_in(bsdf, 'Coat Roughness', 0.14)
    set_in(bsdf, 'Transmission Weight', transmission)
    set_in(bsdf, 'Subsurface Weight', subsurface)
    if emission:
        set_in(bsdf, 'Emission Color', tuple(emission) + (1.0,))
        set_in(bsdf, 'Emission Strength', emission_strength)
    if alpha < 0.999 and hasattr(mat, 'surface_render_method'):
        mat.surface_render_method = 'BLENDED'
    return mat


def upgrade_materials():
    """Replace blockout shaders with full PBR materials, keyed by existing names."""
    specs = {
        'MAT_floor_blockout': dict(base=(0.28, 0.29, 0.31), roughness=0.30, metallic=0.04,
                                   noise_scale=4.0, bump=0.09, color_var=0.18, coat=0.18, voronoi=True),
        'MAT_ceiling_blockout': dict(base=(0.10, 0.11, 0.13), roughness=0.82, metallic=0.15,
                                     noise_scale=6.0, bump=0.04),
        'MAT_wall_ext_blockout': dict(base=(0.36, 0.34, 0.32), roughness=0.72, metallic=0.02,
                                      noise_scale=9.0, bump=0.18, color_var=0.22, voronoi=True),
        'MAT_wall_int_blockout': dict(base=(0.62, 0.57, 0.51), roughness=0.66, metallic=0.0,
                                      noise_scale=12.0, bump=0.06, color_var=0.10),
        'MAT_frame_blockout': dict(base=(0.09, 0.10, 0.11), roughness=0.26, metallic=0.92,
                                   noise_scale=24.0, bump=0.02, color_var=0.10),
        'MAT_frame_glass_blockout': dict(base=(0.42, 0.62, 0.72), roughness=0.05, metallic=0.0,
                                         noise_scale=3.0, bump=0.0, transmission=0.80,
                                         alpha=0.34, ior=1.45, coat=0.35),
        'MAT_screen_blockout': dict(base=(0.35, 0.52, 0.60), roughness=0.08, metallic=0.0,
                                    noise_scale=2.0, bump=0.0, transmission=0.72,
                                    alpha=0.28, ior=1.45),
        'MAT_table_top_blockout': dict(base=(0.32, 0.18, 0.10), roughness=0.30, metallic=0.0,
                                       noise_scale=6.0, bump=0.05, color_var=0.24, coat=0.28, wave=True),
        'MAT_table_base_blockout': dict(base=(0.12, 0.12, 0.13), roughness=0.25, metallic=0.88,
                                        noise_scale=18.0, bump=0.02),
        'MAT_chair_blockout': dict(base=(0.24, 0.15, 0.11), roughness=0.54, metallic=0.0,
                                   noise_scale=30.0, bump=0.08, color_var=0.14, coat=0.08),
        'MAT_clearance_blockout': dict(base=(0.85, 0.35, 0.18), roughness=0.5, metallic=0.0,
                                       noise_scale=2.0, bump=0.0, alpha=0.12),
        'MAT_counter_blockout': dict(base=(0.42, 0.43, 0.44), roughness=0.22, metallic=0.18,
                                     noise_scale=7.0, bump=0.04, coat=0.30, voronoi=True),
        'MAT_accent_blockout': dict(base=(0.34, 0.16, 0.13), roughness=0.58, metallic=0.05,
                                    noise_scale=10.0, bump=0.12, color_var=0.20),
        'MAT_sofa_blockout': dict(base=(0.16, 0.18, 0.21), roughness=0.72, metallic=0.0,
                                  noise_scale=26.0, bump=0.10),
        'MAT_shelf_blockout': dict(base=(0.26, 0.20, 0.14), roughness=0.46, metallic=0.0,
                                   noise_scale=10.0, bump=0.05, wave=True),
        'MAT_fixture_blockout': dict(base=(0.78, 0.80, 0.82), roughness=0.14, metallic=0.10,
                                     noise_scale=4.0, bump=0.01, coat=0.50),
        'MAT_cutter': dict(base=(1.0, 0.0, 1.0), roughness=0.5, metallic=0.0, bump=0.0),
    }
    for name, kw in specs.items():
        if name in bpy.data.materials:
            pbr_material(name, **kw)

    new = {
        'stone': pbr_material('MAT_pbr_stone', (0.30, 0.30, 0.31), roughness=0.62,
                              noise_scale=7.0, bump=0.22, color_var=0.24, voronoi=True),
        'oak': pbr_material('MAT_pbr_oak', (0.40, 0.25, 0.14), roughness=0.36,
                            noise_scale=8.0, bump=0.06, color_var=0.22, coat=0.20, wave=True),
        'soil': pbr_material('MAT_pbr_soil', (0.07, 0.055, 0.04), roughness=0.95,
                             noise_scale=18.0, bump=0.28, color_var=0.25),
        'foliage': pbr_material('MAT_pbr_foliage', (0.10, 0.28, 0.11), roughness=0.48,
                                noise_scale=12.0, bump=0.04, color_var=0.35,
                                subsurface=0.22, coat=0.10),
        'water': pbr_material('MAT_pbr_water', (0.05, 0.24, 0.30), roughness=0.04,
                              metallic=0.0, noise_scale=5.0, bump=0.16, color_var=0.20,
                              transmission=0.78, ior=1.333, coat=0.60, wave=True),
        'bulb': pbr_material('MAT_pbr_bulb', (1.0, 0.78, 0.50), roughness=0.15,
                             noise_scale=2.0, bump=0.0, emission=(1.0, 0.72, 0.38),
                             emission_strength=5.0),
        'vol_shaft': pbr_material('MAT_pbr_vol_shaft', (1.0, 0.88, 0.68), roughness=0.9,
                                  noise_scale=2.0, bump=0.0, alpha=0.06,
                                  emission=(1.0, 0.86, 0.62), emission_strength=1.4),
    }
    all_mats = {name: bpy.data.materials[name] for name in specs if name in bpy.data.materials}
    all_mats.update(new)
    all_mats['floor'] = all_mats['MAT_floor_blockout']
    all_mats['frame'] = all_mats['MAT_frame_blockout']
    return all_mats


def build_volume_material(name='MAT_vol_atmosphere', density=0.018):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    vol = nt.nodes.new('ShaderNodeVolumePrincipled')
    set_in(vol, 'Color', (0.95, 0.90, 0.82, 1.0))
    set_in(vol, 'Density', density)
    set_in(vol, 'Anisotropy', 0.68)
    nt.links.new(vol.outputs['Volume'], out.inputs['Volume'])
    return mat


# ---------------------------------------------------------------------------
# 1 + 2. Procedural modelling + noise displacement
# ---------------------------------------------------------------------------

def build_procedural_modelling(cols, mats):
    # Courtyard deck outside south facade (visible from app overview camera)
    add_box('courtyard_deck', (13.0, 5.4, 0.14), (17.0, -2.7, -0.07), cols['proc'], mats['floor'])
    # Stone curb around courtyard
    add_box('courtyard_curb_s', (13.0, 0.18, 0.14), (17.0, -5.35, 0.0), cols['proc'], mats['stone'])
    add_box('courtyard_curb_w', (0.18, 5.4, 0.14), (10.55, -2.7, 0.0), cols['proc'], mats['stone'])
    add_box('courtyard_curb_e', (0.18, 5.4, 0.14), (23.45, -2.7, 0.0), cols['proc'], mats['stone'])

    # Procedural noise-displaced stone feature wall on west interior wall
    feat = add_subdivided_panel('proc_noise_stone_feature_wall', (0.14, 6.4, 3.1),
                                (0.30, 9.0, 1.55), cols['proc'], mats['stone'], cuts=18)
    apply_noise_displacement(feat, strength=0.022, noise_scale=0.42, depth=3,
                             name='NoiseDisplaceStoneFeature')

    # Acoustic oak slat partition between main and private dining (x=14.6, y=6.2..12.6)
    for i in range(30):
        y = 6.25 + i * 0.215
        h = 2.15 + 0.45 * math.sin(i * 0.7)
        slat = add_box(f'proc_oak_slat_{i:02d}', (0.055, 0.085, h),
                       (14.55, y, h / 2 + 0.05), cols['proc'], mats['oak'])
        slat.rotation_euler.z = math.radians(3.0 * math.sin(i * 0.5))
    add_box('proc_slat_top_rail', (0.09, 6.8, 0.07), (14.55, 9.4, 2.62), cols['proc'], mats['frame'])
    add_box('proc_slat_base_rail', (0.12, 6.8, 0.08), (14.55, 9.4, 0.04), cols['proc'], mats['frame'])

    # Pendant lamps: procedural lathed shade + cord + emissive bulb above each table
    table_objs = [o for o in bpy.data.objects if o.type == 'MESH' and
                  o.name.startswith('table_T') and not o.name.endswith(('_base', '_clearance'))]
    for t in sorted(table_objs, key=lambda o: o.name):
        x, y, _ = t.location
        cord = add_cylinder(f'proc_pendant_cord_{t.name}', 0.008, 1.05,
                            (x, y, 3.02), cols['pendants'], mats['frame'], verts=8)
        shade_profile = [(0.018, 0.16), (0.055, 0.12), (0.13, 0.04),
                         (0.20, -0.10), (0.21, -0.12), (0.195, -0.125),
                         (0.125, 0.02), (0.045, 0.10)]
        add_lathe(f'proc_pendant_shade_{t.name}', shade_profile,
                  (x, y, 2.36), cols['pendants'], mats['frame'], segments=20)
        add_uv_sphere(f'proc_pendant_bulb_{t.name}', 0.055,
                      (x, y, 2.30), cols['pendants'], mats['bulb'], segments=12, rings=6)

    # Exposed industrial ceiling track rails along perimeter (minimal top-down occlusion)
    add_box('proc_track_rail_north', (23.0, 0.07, 0.07), (12.5, 16.8, 3.44), cols['proc'], mats['frame'])
    add_box('proc_track_rail_south', (23.0, 0.07, 0.07), (12.5, 0.9, 3.44), cols['proc'], mats['frame'])

    # Procedural lathed ceramic planters + noise-displaced soil
    planter_spots = [
        (6.2, 1.2, 0.34), (10.3, 3.6, 0.30), (24.1, 1.2, 0.34),
        (24.1, 4.6, 0.30), (24.1, 13.6, 0.34), (5.0, 3.9, 0.28),
        (11.6, -4.2, 0.40), (22.4, -4.2, 0.40), (16.8, -4.4, 0.34),
    ]
    anchors = []
    pot_profile = [(0.20, 0.0), (0.23, 0.06), (0.30, 0.28), (0.33, 0.52),
                   (0.315, 0.56), (0.285, 0.56), (0.27, 0.48), (0.20, 0.08)]
    for idx, (x, y, scale) in enumerate(planter_spots):
        prof = [(r * scale / 0.33, z * scale / 0.52) for r, z in pot_profile]
        add_lathe(f'proc_planter_{idx:02d}', prof, (x, y, 0.0),
                  cols['planters'], mats['stone'], segments=22)
        soil = add_cylinder(f'proc_planter_soil_{idx:02d}', 0.27 * scale / 0.33,
                            0.04, (x, y, 0.50 * scale / 0.52), cols['planters'], mats['soil'], verts=18)
        apply_noise_displacement(soil, strength=0.012, noise_scale=0.18, depth=2,
                                 name='NoiseDisplaceSoil')
        anchors.append((x, y, 0.52 * scale / 0.52))
    return anchors


# ---------------------------------------------------------------------------
# 3. Instanced foliage (Geometry Nodes Instance on Points)
# ---------------------------------------------------------------------------

def build_leaf_cluster_mesh(name='GEO_leaf_cluster'):
    """One procedural curved leaf rosette mesh, reused by every foliage instance."""
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    for blade in range(7):
        ang = 2 * math.pi * blade / 7 + 0.22 * (blade % 2)
        length = 0.30 + 0.06 * math.sin(blade * 1.7)
        width = 0.075
        ca, sa = math.cos(ang), math.sin(ang)
        rows = []
        for k in range(4):
            t = k / 3.0
            rad = 0.02 + length * t
            z = 0.02 + 0.34 * math.sin(t * math.pi * 0.72) - 0.05 * t * t
            w = width * math.sin(math.pi * (0.15 + 0.85 * t))
            cx, cy = rad * ca, rad * sa
            px, py = -sa * w, ca * w
            rows.append((bm.verts.new((cx + px, cy + py, z)),
                         bm.verts.new((cx - px, cy - py, z))))
        for k in range(3):
            bm.faces.new((rows[k][0], rows[k][1], rows[k + 1][1], rows[k + 1][0]))
    bm.normal_update()
    bm.to_mesh(mesh)
    bm.free()
    return mesh


def build_instanced_foliage(cols, mats, anchors):
    leaf_mesh = build_leaf_cluster_mesh()
    source = bpy.data.objects.new('FOLIAGE_source_leaf_cluster', leaf_mesh)
    link_to_collection(source, cols['foliage_source'])
    assign_mat(source, mats['foliage'])
    cols['foliage_source'].hide_render = True
    cols['foliage_source'].hide_viewport = True

    # Point cloud: multiple foliage instances per planter
    pts = []
    for (ax, ay, az) in anchors:
        for k in range(11):
            a = 2 * math.pi * k / 11 + random.uniform(-0.25, 0.25)
            r = random.uniform(0.03, 0.20)
            pts.append((ax + r * math.cos(a), ay + r * math.sin(a),
                        az + random.uniform(0.0, 0.14)))
    point_mesh = bpy.data.meshes.new('FOLIAGE_instance_points')
    point_mesh.from_pydata(pts, [], [])
    point_mesh.update()
    instancer = bpy.data.objects.new('FOLIAGE_GN_Instancer', point_mesh)
    link_to_collection(instancer, cols['foliage'])

    ng = bpy.data.node_groups.new('GN_InstancedFoliage', 'GeometryNodeTree')
    ng.interface.new_socket(name='Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    ng.interface.new_socket(name='Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
    nodes, links = ng.nodes, ng.links
    nin = nodes.new('NodeGroupInput')
    nin.location = (-600, 0)
    nout = nodes.new('NodeGroupOutput')
    nout.location = (400, 0)
    nobj = nodes.new('GeometryNodeObjectInfo')
    nobj.location = (-400, -160)
    nobj.inputs['Object'].default_value = source
    nobj.transform_space = 'ORIGINAL'
    ninst = nodes.new('GeometryNodeInstanceOnPoints')
    ninst.location = (0, 0)
    nrot = nodes.new('FunctionNodeRandomValue')
    nrot.location = (-300, 120)
    nrot.data_type = 'FLOAT_VECTOR'
    nrot.inputs['Min'].default_value = (-0.25, -0.25, 0.0)
    nrot.inputs['Max'].default_value = (0.25, 0.25, 6.2832)
    nscale = nodes.new('FunctionNodeRandomValue')
    nscale.location = (-300, -60)
    nscale.data_type = 'FLOAT'
    nscale.inputs['Min'].default_value = 0.85
    nscale.inputs['Max'].default_value = 1.45
    links.new(nin.outputs['Geometry'], ninst.inputs['Points'])
    links.new(nobj.outputs['Geometry'], ninst.inputs['Instance'])
    links.new(nrot.outputs['Value'], ninst.inputs['Rotation'])
    links.new(nscale.outputs['Value'], ninst.inputs['Scale'])
    links.new(ninst.outputs['Instances'], nout.inputs['Geometry'])

    mod = instancer.modifiers.new('InstancedFoliage', 'NODES')
    mod.node_group = ng
    instancer['instanced_foliage_count'] = len(pts)

    # glTF-safe instancing: linked duplicates sharing the ONE leaf mesh datablock.
    # Hidden in Blender (where Geometry Nodes shows the instances), included in GLB.
    for k, (px, py, pz) in enumerate(pts):
        dup = bpy.data.objects.new(f'foliage_inst_{k:03d}', leaf_mesh)
        dup.location = (px, py, pz)
        dup.rotation_euler = (random.uniform(-0.25, 0.25),
                              random.uniform(-0.25, 0.25),
                              random.uniform(0.0, 6.2832))
        s = random.uniform(0.85, 1.45)
        dup.scale = (s, s, s)
        dup['export_only'] = True
        link_to_collection(dup, cols['foliage_export'])
    cols['foliage_export'].hide_viewport = True
    cols['foliage_export'].hide_render = True
    return instancer, len(pts)


# ---------------------------------------------------------------------------
# 6. Water feature
# ---------------------------------------------------------------------------

def build_water_feature(cols, mats):
    surfaces = []
    # Outdoor reflecting pool in the courtyard (foreground of app overview camera)
    add_box('water_basin_outer', (8.0, 2.8, 0.18), (17.0, -2.7, 0.02), cols['water'], mats['stone'])
    add_box('water_basin_inner', (7.4, 2.2, 0.16), (17.0, -2.7, 0.07), cols['water'], mats['frame'])
    surf = add_subdivided_panel('water_surface', (7.30, 2.10, 0.02),
                                (17.0, -2.7, 0.155), cols['water'], mats['water'], cuts=12)
    apply_noise_displacement(surf, strength=0.006, noise_scale=0.65, depth=2,
                             name='NoiseDisplaceWaterRipples')
    surfaces.append('water_surface')

    # Narrow indoor water ribbon between reception and waiting bench
    add_box('water_indoor_basin', (1.0, 3.2, 0.14), (10.9, 2.1, 0.07), cols['water'], mats['stone'])
    surf2 = add_subdivided_panel('water_surface_indoor', (0.84, 3.0, 0.02),
                                 (10.9, 2.1, 0.145), cols['water'], mats['water'], cuts=10)
    apply_noise_displacement(surf2, strength=0.005, noise_scale=0.55, depth=2,
                             name='NoiseDisplaceIndoorWater')
    surfaces.append('water_surface_indoor')
    return surfaces


# ---------------------------------------------------------------------------
# 5 + 7 + 8. Sky lighting, shadow mapping, volumetric light
# ---------------------------------------------------------------------------

def build_sky_lighting_and_volumetrics(cols, mats):
    scene = bpy.context.scene
    bpy.ops.preferences.addon_enable(module='cycles')

    # --- 8. Physical Nishita sky lighting (world) ---
    world = bpy.data.worlds.get('World') or bpy.data.worlds.new('World')
    scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputWorld')
    bg = nt.nodes.new('ShaderNodeBackground')
    bg.inputs['Strength'].default_value = 0.85
    sky = nt.nodes.new('ShaderNodeTexSky')
    sky.sky_type = 'NISHITA'
    for prop, val in [('sun_elevation', math.radians(32)), ('sun_rotation', math.radians(155)),
                      ('air_density', 1.1), ('dust_density', 1.6), ('ozone_density', 1.2)]:
        if hasattr(sky, prop):
            setattr(sky, prop, val)
    nt.links.new(sky.outputs['Color'], bg.inputs['Color'])
    nt.links.new(bg.outputs['Background'], out.inputs['Surface'])

    # --- 5. Shadow-casting sun light ---
    sun_data = bpy.data.lights.new('LIGHT_sun_shadow', type='SUN')
    sun_data.energy = 3.2
    sun_data.angle = math.radians(1.4)
    sun_data.use_shadow = True
    sun = bpy.data.objects.new('LIGHT_sun_shadow', sun_data)
    sun.location = (18.0, -14.0, 22.0)
    sun.rotation_euler = (math.radians(52), math.radians(8), math.radians(25))
    link_to_collection(sun, cols['lighting'])

    # Replace old non-shadow blockout fills with shadow-enabled area lights
    for o in list(cols['lighting'].objects):
        if o.name.startswith('LIGHT_fill_'):
            bpy.data.objects.remove(o, do_unlink=True)
    for name, loc, energy, size in [
        ('LIGHT_fill_main_shadow', (8.5, 9.0, 3.1), 220, 3.0),
        ('LIGHT_fill_private_shadow', (20.6, 9.0, 3.1), 190, 3.0),
        ('LIGHT_fill_window_shadow', (19.6, 2.6, 3.1), 150, 2.5),
    ]:
        ld = bpy.data.lights.new(name, type='AREA')
        ld.energy = energy
        ld.size = size
        ld.use_shadow = True
        lo = bpy.data.objects.new(name, ld)
        lo.location = loc
        lo.rotation_euler = (0, 0, 0)
        link_to_collection(lo, cols['lighting'])

    # --- 7. Volumetric light: spot beams through south/east windows ---
    shafts = []
    spot_specs = [
        ('LIGHT_vol_south_1', (16.7, 0.35, 1.85), (16.7, 8.5, 0.35), 2200),
        ('LIGHT_vol_south_2', (21.9, 0.35, 1.85), (21.3, 8.0, 0.35), 1800),
        ('LIGHT_vol_east_1', (24.8, 7.5, 1.85), (17.0, 8.5, 0.40), 1600),
    ]
    for name, loc, aim, energy in spot_specs:
        ld = bpy.data.lights.new(name, type='SPOT')
        ld.energy = energy
        ld.spot_size = math.radians(36)
        ld.spot_blend = 0.55
        ld.shadow_soft_size = 0.25
        ld.use_shadow = True
        if hasattr(ld, 'volume_factor'):
            ld.volume_factor = 2.2
        lo = bpy.data.objects.new(name, ld)
        lo.location = loc
        direction = Vector(aim) - Vector(loc)
        lo.rotation_euler = direction.normalized().to_track_quat('-Z', 'Y').to_euler()
        link_to_collection(lo, cols['lighting'])

        # Visible translucent shaft cone (Blender viewport + app additive shader)
        length = direction.length
        mid = (Vector(loc) + Vector(aim)) * 0.5
        cone = add_cone(name.replace('LIGHT_', 'VOL_shaft_'), 1.15, 0.14, length,
                        mid, cols['volumetrics'], mats['vol_shaft'], verts=24)
        cone.rotation_euler = direction.normalized().to_track_quat('-Z', 'Y').to_euler()
        shafts.append({
            'name': cone.name,
            'start': [round(v, 3) for v in loc],
            'end': [round(v, 3) for v in aim],
            'radiusStart': 0.14,
            'radiusEnd': 1.15,
        })

    # Principled Volume atmosphere box covering the interior dining volume
    vol_mat = build_volume_material()
    add_box('VOL_atmosphere', (24.6, 17.6, 3.4), (12.5, 9.0, 1.7),
            cols['volumetrics'], vol_mat)

    # --- Render / shadow-map settings ---
    if hasattr(scene, 'eevee'):
        scene.eevee.use_shadows = True
        scene.eevee.shadow_resolution_scale = 2.0
        if hasattr(scene.eevee, 'use_volumetric_shadows'):
            scene.eevee.use_volumetric_shadows = True
        if hasattr(scene.eevee, 'volumetric_samples'):
            scene.eevee.volumetric_samples = 64
        if hasattr(scene.eevee, 'use_raytracing'):
            scene.eevee.use_raytracing = True
    if hasattr(scene, 'cycles'):
        scene.cycles.samples = 48
        scene.cycles.use_denoising = True
        scene.cycles.max_bounces = 6
        scene.cycles.volume_bounces = 2
        scene.cycles.use_light_tree = True

    return shafts


def add_showcase_camera(cols):
    """Camera matching the application's WebGL camera [12.5, 16, 18] (glTF Y-up)."""
    name = 'CAM_stage3_app_view'
    cam = bpy.data.objects.get(name)
    if cam:
        bpy.data.objects.remove(cam, do_unlink=True)
    data = bpy.data.cameras.new(name)
    data.lens = 26.0
    data.clip_end = 200
    cam = bpy.data.objects.new(name, data)
    loc = Vector((12.5, -18.0, 16.0))
    aim = Vector((12.5, 8.0, 0.8))
    cam.location = loc
    cam.rotation_euler = (aim - loc).normalized().to_track_quat('-Z', 'Y').to_euler()
    link_to_collection(cam, cols['cameras'])
    bpy.context.scene.camera = cam

    # Close-up of courtyard water feature, foliage and volumetric shafts
    name2 = 'CAM_stage3_water_volume'
    cam2 = bpy.data.objects.get(name2)
    if cam2:
        bpy.data.objects.remove(cam2, do_unlink=True)
    d2 = bpy.data.cameras.new(name2)
    d2.lens = 28.0
    d2.clip_end = 200
    cam2 = bpy.data.objects.new(name2, d2)
    loc2 = Vector((10.0, -8.5, 4.6))
    aim2 = Vector((18.0, 1.5, 1.1))
    cam2.location = loc2
    cam2.rotation_euler = (aim2 - loc2).normalized().to_track_quat('-Z', 'Y').to_euler()
    link_to_collection(cam2, cols['cameras'])
    return cam, cam2


# ---------------------------------------------------------------------------
# GLB export + manifest
# ---------------------------------------------------------------------------

def collect_export_objects(exclude_cols):
    excluded = set()
    for cname in exclude_cols:
        c = bpy.data.collections.get(cname)
        if c:
            excluded.add(c)
            for child in c.children_recursive:
                excluded.add(child)
    objs = []
    for o in bpy.data.objects:
        if any(c in excluded for c in o.users_collection):
            continue
        if o.type in {'MESH', 'EMPTY'} and (not o.hide_render or o.get('export_only')):
            objs.append(o)
    return objs


def glb_extension_check(path):
    with open(path, 'rb') as f:
        data = f.read()
    magic, version, length = __import__('struct').unpack_from('<4sII', data, 0)
    assert magic == b'glTF', 'not a GLB'
    n, ctype = __import__('struct').unpack_from('<I4s', data, 12)
    j = json.loads(data[20:20 + n].decode('utf-8'))
    return j


def export_glb(path, exclude_cols, gpu_instances=True):
    ensure_dir(os.path.dirname(path))
    # Temporarily reveal export-only linked-duplicate foliage so it is selectable
    revealed = []
    c = bpy.data.collections.get('Stage3_FoliageExport')
    if c is not None:
        revealed = [(c, c.hide_viewport, c.hide_render)]
        c.hide_viewport = False
        c.hide_render = False
    objs = collect_export_objects(exclude_cols)
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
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
        export_gpu_instances=gpu_instances,
        export_shared_accessors=True,
        export_extras=True,
    )
    bpy.ops.object.select_all(action='DESELECT')
    for c, hv, hr in revealed:
        c.hide_viewport = hv
        c.hide_render = hr
    return glb_extension_check(path)


def render_showcase(render_dir, cams):
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.view_settings.view_transform = 'AgX'
    ensure_dir(render_dir)
    out = []
    for cam in cams:
        scene.camera = cam
        path = os.path.join(render_dir, f'{cam.name}.png')
        scene.render.filepath = path
        bpy.ops.render.render(write_still=True)
        out.append(path)
    return out


def main():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument('--out-blend', required=True)
    p.add_argument('--out-glb', required=True)
    p.add_argument('--render-dir', default=None)
    p.add_argument('--manifest', default=None)
    p.add_argument('--no-render', action='store_true')
    args = p.parse_args(argv)

    # Backup existing .blend before overwriting
    if os.path.abspath(args.out_blend) == os.path.abspath(bpy.data.filepath) and os.path.exists(args.out_blend):
        import shutil
        import datetime
        stamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
        backup = os.path.join(ROOT, 'blender', 'backups',
                              f'restaurant_stage2_blockout.pre-stage3.{stamp}.blend')
        ensure_dir(os.path.dirname(backup))
        shutil.copy2(args.out_blend, backup)
        print('BACKUP=', backup)

    root_col = bpy.data.collections.get('Restaurant')
    cols = {
        'root': root_col,
        'proc': ensure_collection('Stage3_Procedural', root_col),
        'pendants': ensure_collection('Stage3_Pendants', root_col),
        'planters': ensure_collection('Stage3_Planters', root_col),
        'foliage': ensure_collection('Stage3_InstancedFoliage', root_col),
        'foliage_export': ensure_collection('Stage3_FoliageExport', root_col),
        'foliage_source': ensure_collection('_FoliageSource', root_col),
        'water': ensure_collection('Stage3_Water', root_col),
        'volumetrics': ensure_collection('_BlenderOnly_Volumetrics', root_col),
        'lighting': ensure_collection('Lighting', root_col),
        'cameras': ensure_collection('Cameras', root_col),
    }
    cols['foliage_source'].hide_viewport = True
    cols['foliage_source'].hide_render = True

    mats = upgrade_materials()
    anchors = build_procedural_modelling(cols, mats)
    instancer, foliage_count = build_instanced_foliage(cols, mats, anchors)
    water_surfaces = build_water_feature(cols, mats)
    shafts = build_sky_lighting_and_volumetrics(cols, mats)
    cams = add_showcase_camera(cols)

    # Save updated .blend
    ensure_dir(os.path.dirname(args.out_blend))
    bpy.ops.wm.save_as_mainfile(filepath=args.out_blend)
    print('SAVED_BLEND=', args.out_blend)

    # Export GLB; exclude Blender-only volumetric boxes / GN instancer / source / cutters
    exclude = ['_BlenderOnly_Volumetrics', '_FoliageSource', '_Cutters', 'Stage3_InstancedFoliage']
    j = export_glb(args.out_glb, exclude, gpu_instances=True)
    exts = j.get('extensionsUsed', [])
    has_gpu_instancing = 'EXT_mesh_gpu_instancing' in exts
    print('GLB_EXTENSIONS=', exts)
    print('GLB_MESHES=', len(j.get('meshes', [])), 'GLB_NODES=', len(j.get('nodes', [])),
          'GLB_MATERIALS=', len(j.get('materials', [])))
    print('GLB_FOLIAGE_INSTANCES=', foliage_count, 'SHARED_LEAF_MESH=GEO_leaf_cluster')

    manifest = {
        'stage': 'stage-3-pbr-effects',
        'sky': {'sunElevationDeg': 32, 'sunRotationDeg': 155, 'turbidity': 5.0,
                'rayleigh': 1.4, 'mieCoefficient': 0.008, 'mieDirectionalG': 0.84,
                'sunPosition': [18, 22, 14]},
        'waterSurfaces': water_surfaces,
        'volumetricShafts': shafts,
        'instancedFoliageCount': foliage_count,
        'gpuInstancing': has_gpu_instancing,
        'shadowMap': {'enabled': True, 'size': 2048},
        'features': ['noise_displacement', 'procedural_modelling', 'instanced_foliage',
                     'pbr_material', 'shadow_mapping', 'water_shader',
                     'volumetric_light', 'sky_lighting'],
    }
    if args.manifest:
        ensure_dir(os.path.dirname(args.manifest))
        with open(args.manifest, 'w', encoding='utf-8') as f:
            json.dump(manifest, f, indent=2)
        print('MANIFEST=', args.manifest)

    if not args.no_render and args.render_dir:
        rendered = render_showcase(args.render_dir, cams)
        for r in rendered:
            print('RENDER=', r)

    print('STAGE3_COMPLETE')


if __name__ == '__main__':
    main()
