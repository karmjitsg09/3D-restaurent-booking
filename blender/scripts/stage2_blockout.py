"""
Stage 2 — Architectural Structural Blockout
Industrial Urban Restaurant (25m x 18m)

Run in Blender (3.x/4.x):
  blender --background --python blender/scripts/stage2_blockout.py -- --out "E:/cafe 3d booking application/blender/restaurant_stage2_blockout.blend" --render-dir "E:/cafe 3d booking application/docs/stage-2/renders"

Authoring coordinate mapping (Blender Z-up, native):
  Spec X (West->East)    = Blender X
  Spec Y (Vertical/Up)   = Blender Z
  Spec Z (South->North)  = Blender Y
  Ground level           = Blender Z = 0
  Footprint              = X 0..25, Y 0..18

This is STAGE 2 BLOCKOUT ONLY:
- No final materials/textures/decorations/polished styling
- No detailed lighting
- No final GLB export
- No booking app/db/deployment changes
"""

import argparse
import json
import math
import os
import sys

import bpy
import bmesh
from mathutils import Vector


# -----------------------------
# CONFIG
# -----------------------------
SPEC = {
    "width_x": 25.0,
    "depth_z": 18.0,
    "wall_h": 3.6,
    "ext_wall_t": 0.20,
    "int_wall_t": 0.12,
    "slab_t": 0.20,
    "door_h": 2.10,
    "entry_h": 2.40,
    "window_sill": 0.90,
    "window_head": 2.80,
}

# Approved decisions / fixed values
APPROVED = {
    "D-INT-01_width": 3.0,
    "D-INT-04_width": 3.0,
    "D-INT-04_screen_option": "Option A: two fixed steel+glass panels with clear central pass-through bay between 8.5m and 9.5m posts (no accessibility/fire-egress compliance claimed)",
    "D-INT-06_width": 2.0,
    "zone_j": "BOH Corridor / Staff Support",
    "tables": 12,
    "seats": 48,
}


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


def clear_scene():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    # purge orphan data
    for block in bpy.data.meshes:
        if block.users == 0:
            bpy.data.meshes.remove(block)
    for block in bpy.data.materials:
        if block.users == 0:
            bpy.data.materials.remove(block)


def ensure_collection(name, parent=None):
    if name in bpy.data.collections:
        col = bpy.data.collections[name]
    else:
        col = bpy.data.collections.new(name)
    if parent is None:
        if col.name not in bpy.context.scene.collection.children:
            bpy.context.scene.collection.children.link(col)
    else:
        if col.name not in parent.children:
            parent.children.link(col)
    return col


def link_to_collection(obj, collection):
    for c in obj.users_collection:
        c.objects.unlink(obj)
    collection.objects.link(obj)


def make_material(name, rgba):
    mat = bpy.data.materials.get(name)
    if not mat:
        mat = bpy.data.materials.new(name=name)
        mat.use_nodes = True
        bsdf = mat.node_tree.nodes.get("Principled BSDF")
        if bsdf:
            bsdf.inputs["Base Color"].default_value = rgba
            # roughness if present
            if "Roughness" in bsdf.inputs:
                bsdf.inputs["Roughness"].default_value = 0.6
    return mat


def assign_mat(obj, mat):
    if obj.data.materials:
        obj.data.materials[0] = mat
    else:
        obj.data.materials.append(mat)


def add_box(name, size, location, collection, material=None):
    # size = (x,y,z), location = center
    # primitive_cube_add(size=1) creates a 1x1x1 cube, so scale == desired dimensions.
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = (size[0], size[1], size[2])
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    link_to_collection(obj, collection)
    if material:
        assign_mat(obj, material)
    return obj


def add_cylinder(name, radius, depth, location, collection, material=None, verts=24):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=radius, depth=depth, location=location)
    obj = bpy.context.active_object
    obj.name = name
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    link_to_collection(obj, collection)
    if material:
        assign_mat(obj, material)
    return obj


def boolean_diff(target, cutter, name_suffix="cut"):
    # Root-cause fix (Stage 2 correction C1/C3): the FAST solver produced broken
    # geometry when a cutter was coplanar with the wall bottom (z=0) and oversized
    # through the wall thickness; south/north walls inflated from 0.20 m to 0.40 m
    # and carried 6 non-manifold edges each. EXACT preserves exact wall dimensions
    # and produces manifold meshes without changing opening sizes/positions.
    mod = target.modifiers.new(name=f"Bool_{name_suffix}", type='BOOLEAN')
    mod.operation = 'DIFFERENCE'
    mod.object = cutter
    mod.solver = 'EXACT'
    bpy.context.view_layer.objects.active = target
    target.select_set(True)
    bpy.ops.object.modifier_apply(modifier=mod.name)
    target.select_set(False)


def mesh_quality_stats(obj):
    """Return (non_manifold_edges, loose_verts, vert_count, face_count) for a mesh object."""
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    nm = len([e for e in bm.edges if not e.is_manifold])
    lv = len([v for v in bm.verts if not v.link_edges])
    nv, nf = len(bm.verts), len(bm.faces)
    bm.free()
    return nm, lv, nv, nf


def minimal_mesh_cleanup(obj, merge_dist=1e-5):
    """Minimal, non-destructive cleanup on boolean-cut meshes only.

    Removes loose vertices/edges and merges only coincident vertices within
    merge_dist; never remeshes, decimates, or changes object dimensions.
    Returns summary of the operation.
    """
    before = mesh_quality_stats(obj)
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=merge_dist)
    loose_v = [v for v in bm.verts if not v.link_edges]
    if loose_v:
        bmesh.ops.delete(bm, geom=loose_v, context='VERTS')
    loose_e = [e for e in bm.edges if not e.link_faces]
    if loose_e:
        bmesh.ops.delete(bm, geom=loose_e, context='EDGES')
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.update()
    after = mesh_quality_stats(obj)
    return {
        "object": obj.name,
        "before": {"non_manifold_edges": before[0], "loose_verts": before[1], "verts": before[2], "faces": before[3]},
        "after": {"non_manifold_edges": after[0], "loose_verts": after[1], "verts": after[2], "faces": after[3]},
    }


def audit_and_cleanup_meshes(affected_names):
    """Audit all meshes, minimally clean boolean-affected meshes, record residuals."""
    before_all = []
    cleanup_records = []
    for obj in sorted([o for o in bpy.data.objects if o.type == 'MESH'], key=lambda o: o.name):
        nm, lv, nv, nf = mesh_quality_stats(obj)
        before_all.append({"object": obj.name, "non_manifold_edges": nm, "loose_verts": lv, "verts": nv, "faces": nf})
        if obj.name in affected_names and (nm > 0 or lv > 0):
            cleanup_records.append(minimal_mesh_cleanup(obj))
    after_all = []
    for obj in sorted([o for o in bpy.data.objects if o.type == 'MESH'], key=lambda o: o.name):
        nm, lv, nv, nf = mesh_quality_stats(obj)
        after_all.append({"object": obj.name, "non_manifold_edges": nm, "loose_verts": lv, "verts": nv, "faces": nf})
    residuals = [r for r in after_all if r["non_manifold_edges"] > 0 or r["loose_verts"] > 0]
    return {
        "boolean_affected_objects": sorted(affected_names),
        "before_cleanup": before_all,
        "cleanup_performed": cleanup_records,
        "after_cleanup": after_all,
        "remaining_artifacts": residuals,
    }


def make_wall_segment(name, x1, x2, y1, y2, z0, z1, collection, material):
    # axis-aligned wall segment in plan (x/y), vertical z
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    dz = abs(z1 - z0)
    cx = (x1 + x2) / 2
    cy = (y1 + y2) / 2
    cz = (z0 + z1) / 2
    if dx < 0.001 or dy < 0.001 or dz < 0.001:
        return None
    return add_box(name, (dx, dy, dz), (cx, cy, cz), collection, material)


def cut_opening(wall_obj, name, size, location, cutters_collection, cutter_mat):
    # size/location in same coords as wall
    cutter = add_box(name, size, location, cutters_collection, cutter_mat)
    boolean_diff(wall_obj, cutter)
    # keep cutter hidden for reference? remove to keep file clean
    bpy.data.objects.remove(cutter, do_unlink=True)
    return wall_obj


def build_collections():
    root = ensure_collection("Restaurant")
    arch = ensure_collection("Architecture", root)
    cols = {
        "root": root,
        "arch": arch,
        "ext_walls": ensure_collection("ExteriorWalls", arch),
        "int_walls": ensure_collection("InteriorWalls", arch),
        "floors": ensure_collection("Floors", arch),
        "ceilings": ensure_collection("Ceilings", arch),
        "columns": ensure_collection("Columns", arch),
        "doors_windows": ensure_collection("DoorsAndWindows", arch),
        "dining": ensure_collection("DiningAreas", root),
        "main_dining": ensure_collection("MainDining", ensure_collection("DiningAreas", root)),
        "window_dining": ensure_collection("WindowDining", ensure_collection("DiningAreas", root)),
        "private_dining": ensure_collection("PrivateDining", ensure_collection("DiningAreas", root)),
        "furniture": ensure_collection("Furniture", root),
        "tables": ensure_collection("Tables", ensure_collection("Furniture", root)),
        "chairs": ensure_collection("Chairs", ensure_collection("Furniture", root)),
        "reception": ensure_collection("Reception", ensure_collection("Furniture", root)),
        "waiting": ensure_collection("WaitingArea", ensure_collection("Furniture", root)),
        "kitchen": ensure_collection("Kitchen", root),
        "restrooms": ensure_collection("Restrooms", root),
        "lighting": ensure_collection("Lighting", root),
        "cameras": ensure_collection("Cameras", root),
        "cutters": ensure_collection("_Cutters", root),
    }
    # hide cutters
    cols["cutters"].hide_viewport = True
    cols["cutters"].hide_render = True
    return cols


def build_floor_and_ceiling(cols, mats):
    W, D, T = SPEC["width_x"], SPEC["depth_z"], SPEC["slab_t"]
    # Floor slab top at Z=0, slab goes down
    add_box("floor_slab", (W, D, T), (W/2, D/2, -T/2), cols["floors"], mats["floor"])
    # Ceiling/roof plane (blockout reference) at top of wall; placed in Ceilings collection
    # Keep as thin slab for blockout; can be hidden.
    ceil = add_box("ceiling_slab_blockout", (W, D, 0.12), (W/2, D/2, SPEC["wall_h"] + 0.06), cols["ceilings"], mats["ceiling"])
    ceil.hide_viewport = True
    ceil.hide_render = True


def build_exterior_walls(cols, mats):
    W, D, H, T = SPEC["width_x"], SPEC["depth_z"], SPEC["wall_h"], SPEC["ext_wall_t"]
    zc = H/2
    # South wall (y=0..T)
    south = make_wall_segment("wall_ext_south", 0, W, 0, T, 0, H, cols["ext_walls"], mats["wall_ext"])
    # North wall (y=D-T..D)
    north = make_wall_segment("wall_ext_north", 0, W, D-T, D, 0, H, cols["ext_walls"], mats["wall_ext"])
    # West wall (x=0..T)
    west = make_wall_segment("wall_ext_west", 0, T, T, D-T, 0, H, cols["ext_walls"], mats["wall_ext"])
    # East wall (x=W-T..W)
    east = make_wall_segment("wall_ext_east", W-T, W, T, D-T, 0, H, cols["ext_walls"], mats["wall_ext"])

    # Openings
    # D-ENT-01 main entrance: X 7.0-9.0, Zspec 0 => south wall, width 2.0, height 2.4
    cut_opening(south, "cut_D-ENT-01", (2.0, T + 0.2, 2.4), (8.0, T/2, 1.2), cols["cutters"], mats["cutter"])
    # D-EXT-03 north delivery: X 1.0-2.0 at Zspec 18 => north wall
    cut_opening(north, "cut_D-EXT-03", (1.0, T + 0.2, 2.1), (1.5, D - T/2, 1.05), cols["cutters"], mats["cutter"])
    # D-EXT-02 east rear exit: Zspec 15.0-16.0 at X=25
    cut_opening(east, "cut_D-EXT-02", (T + 0.2, 1.0, 2.1), (W - T/2, 15.5, 1.05), cols["cutters"], mats["cutter"])

    # Windows (south/east) - sill 0.9 head 2.8 => center z 1.85, height 1.9
    win_h = SPEC["window_head"] - SPEC["window_sill"]
    win_cz = SPEC["window_sill"] + win_h/2
    # W-01..W-04 south wall
    for name, x1, x2 in [("W-01",15.8,17.6),("W-02",18.4,20.2),("W-03",21.0,22.8),("W-04",23.2,24.6)]:
        cut_opening(south, f"cut_{name}", ((x2-x1), T+0.2, win_h), ((x1+x2)/2, T/2, win_cz), cols["cutters"], mats["cutter"])
    # W-08 reception optional south
    cut_opening(south, "cut_W-08", (1.6, T+0.2, win_h), (10.0, T/2, win_cz), cols["cutters"], mats["cutter"])
    # W-05 east (window dining)
    cut_opening(east, "cut_W-05", (T+0.2, 2.0, win_h), (W-T/2, 2.0, win_cz), cols["cutters"], mats["cutter"])
    # W-06 east (private dining)
    cut_opening(east, "cut_W-06", (T+0.2, 2.0, win_h), (W-T/2, 7.5, win_cz), cols["cutters"], mats["cutter"])
    # W-07 east (private dining)
    cut_opening(east, "cut_W-07", (T+0.2, 2.0, win_h), (W-T/2, 10.5, win_cz), cols["cutters"], mats["cutter"])

    return {"south": south, "north": north, "west": west, "east": east}


def build_interior_walls(cols, mats):
    W, D, H = SPEC["width_x"], SPEC["depth_z"], SPEC["wall_h"]
    T = SPEC["int_wall_t"]
    ext = SPEC["ext_wall_t"]
    z = 0

    walls = {}

    # Main horizontal partition at Zspec=5 (front band / dining band), y = 5
    # Segments left to right with openings: D-INT-10/11 in restroom zone, D-INT-01 in reception, D-INT-03 in waiting
    y = 5.0
    y1, y2 = y - T/2, y + T/2
    # Restroom/west segment: X 0.2 (inside ext) to 1.2
    walls['int_z5_west'] = make_wall_segment('int_z5_west', ext, 1.2, y1, y2, 0, H, cols['int_walls'], mats['wall_int'])
    # between D-INT-10 and D-INT-11: 2.1 to 2.9
    walls['int_z5_rest_mid'] = make_wall_segment('int_z5_rest_mid', 2.1, 2.9, y1, y2, 0, H, cols['int_walls'], mats['wall_int'])
    # between D-INT-11 and D-INT-01: 3.8 to 6.5
    walls['int_z5_rec_left'] = make_wall_segment('int_z5_rec_left', 3.8, 6.5, y1, y2, 0, H, cols['int_walls'], mats['wall_int'])
    # between D-INT-01 and D-INT-03: 9.5 to 11.8
    walls['int_z5_mid'] = make_wall_segment('int_z5_mid', 9.5, 11.8, y1, y2, 0, H, cols['int_walls'], mats['wall_int'])
    # east of D-INT-03 to private dining boundary: 14.2 to 17.0
    walls['int_z5_right'] = make_wall_segment('int_z5_right', 14.2, 17.0, y1, y2, 0, H, cols['int_walls'], mats['wall_int'])
    # Note: D-INT-01 opening 6.5-9.5, D-INT-03 11.8-14.2, D-INT-10 1.2-2.1, D-INT-11 2.9-3.8

    # Horizontal partition at Zspec=13 (back of house / dining split), y=13
    y = 13.0
    y1, y2 = y - T/2, y + T/2
    # west of D-INT-06: 0.2 to 3.0
    walls['int_z13_west'] = make_wall_segment('int_z13_west', ext, 3.0, y1, y2, 0, H, cols['int_walls'], mats['wall_int'])
    # between D-INT-06 and D-INT-05: 5.0 to 8.5
    walls['int_z13_mid'] = make_wall_segment('int_z13_mid', 5.0, 8.5, y1, y2, 0, H, cols['int_walls'], mats['wall_int'])
    # east of D-INT-05 to service partition: 9.5 to 10.0
    walls['int_z13_east'] = make_wall_segment('int_z13_east', 9.5, 10.0 - T/2, y1, y2, 0, H, cols['int_walls'], mats['wall_int'])
    # Note: D-INT-06 pass 3.0-5.0, D-INT-05 door 8.5-9.5

    # Vertical partition at X=5 (restroom/reception boundary), x=5
    x = 5.0
    x1, x2 = x - T/2, x + T/2
    walls['int_x5_front'] = make_wall_segment('int_x5_front', x1, x2, ext, 5.0 - T/2, 0, H, cols['int_walls'], mats['wall_int'])

    # Vertical partition at X=10 (kitchen/service), x=10
    x = 10.0
    x1, x2 = x - T/2, x + T/2
    walls['int_x10_south'] = make_wall_segment('int_x10_south', x1, x2, 13.0 + T/2, 15.0, 0, H, cols['int_walls'], mats['wall_int'])
    walls['int_x10_north'] = make_wall_segment('int_x10_north', x1, x2, 15.9, D - ext, 0, H, cols['int_walls'], mats['wall_int'])
    # D-INT-07 opening 15.0-15.9

    # Vertical partition at X=11 (reception/waiting), x=11
    x = 11.0
    x1, x2 = x - T/2, x + T/2
    walls['int_x11_front'] = make_wall_segment('int_x11_front', x1, x2, ext, 5.0 - T/2, 0, H, cols['int_walls'], mats['wall_int'])

    # Vertical partition at X=14 (service/storage), x=14
    x = 14.0
    x1, x2 = x - T/2, x + T/2
    walls['int_x14_south'] = make_wall_segment('int_x14_south', x1, x2, 13.0 + T/2, 15.0, 0, H, cols['int_walls'], mats['wall_int'])
    walls['int_x14_north'] = make_wall_segment('int_x14_north', x1, x2, 15.9, D - ext, 0, H, cols['int_walls'], mats['wall_int'])
    # D-INT-08 opening 15.0-15.9

    # Vertical partition at X=15 (waiting/window dining), x=15
    x = 15.0
    x1, x2 = x - T/2, x + T/2
    # D-INT-02 opening Zspec 1.2-4.0
    walls['int_x15_south'] = make_wall_segment('int_x15_south', x1, x2, ext, 1.2, 0, H, cols['int_walls'], mats['wall_int'])
    walls['int_x15_north'] = make_wall_segment('int_x15_north', x1, x2, 4.0, 5.0 - T/2, 0, H, cols['int_walls'], mats['wall_int'])

    # Vertical partition at X=17 (main/private and storage/BOH), x=17
    x = 17.0
    x1, x2 = x - T/2, x + T/2
    # Dining band: D-INT-04 opening Zspec 7.5-10.5
    walls['int_x17_dining_south'] = make_wall_segment('int_x17_dining_south', x1, x2, 5.0 + T/2, 7.5, 0, H, cols['int_walls'], mats['wall_int'])
    walls['int_x17_dining_north'] = make_wall_segment('int_x17_dining_north', x1, x2, 10.5, 13.0 - T/2, 0, H, cols['int_walls'], mats['wall_int'])
    # BOH band: D-INT-09 opening Zspec 15.0-15.9
    walls['int_x17_boh_south'] = make_wall_segment('int_x17_boh_south', x1, x2, 13.0 + T/2, 15.0, 0, H, cols['int_walls'], mats['wall_int'])
    walls['int_x17_boh_north'] = make_wall_segment('int_x17_boh_north', x1, x2, 15.9, D - ext, 0, H, cols['int_walls'], mats['wall_int'])

    # Restroom internal partitions (planning layout)
    # Main restroom partition at Zspec=3.9 (separates vestibule from WC compartments)
    y = 3.9
    y1, y2 = y - 0.05, y + 0.05
    # left of D-INT-12
    walls['rest_z39_left'] = make_wall_segment('rest_partition_z39_left', ext, 1.2, y1, y2, 0, H, cols['restrooms'], mats['wall_int'])
    # between D-INT-12 and D-INT-13
    walls['rest_z39_mid'] = make_wall_segment('rest_partition_z39_mid', 2.1, 2.9, y1, y2, 0, H, cols['restrooms'], mats['wall_int'])
    # right of D-INT-13
    walls['rest_z39_right'] = make_wall_segment('rest_partition_z39_right', 3.8, 5.0 - T/2, y1, y2, 0, H, cols['restrooms'], mats['wall_int'])
    # Divider between WC-1 and WC-2 at X=2.5
    x = 2.5
    x1, x2 = x - 0.05, x + 0.05
    walls['rest_x25_div'] = make_wall_segment('rest_partition_x25', x1, x2, ext, 3.9 - 0.05, 0, H, cols['restrooms'], mats['wall_int'])

    # D-INT-05 service door at X 8.5-9.5, Z=13 is represented as a physical gap between
    # int_z13_mid (ends at x=8.5) and int_z13_east (starts at x=9.5). No boolean cut needed.
    # D-INT-06 food pass (2.0w x 1.2h) at X 3.0-5.0, Z=13, sill 1.05 => center z 1.65
    pass_wall = make_wall_segment('int_z13_pass_segment', 3.0, 5.0, 13.0 - T/2, 13.0 + T/2, 0, H, cols['int_walls'], mats['wall_int'])
    if pass_wall:
        cut_opening(pass_wall, 'cut_D-INT-06', (2.0, T+0.2, 1.2), (4.0, 13.0, 1.65), cols['cutters'], mats['cutter'])
        walls['int_z13_pass'] = pass_wall

    # D-INT-07/08/09 staff doors are represented as physical gaps between split wall segments:
    # D-INT-07 at X=10, Z 15.0-15.9 (0.9m)
    # D-INT-08 at X=14, Z 15.0-15.9 (0.9m)
    # D-INT-09 at X=17, Z 15.0-15.9 (0.9m)

    # Restroom door cuts in z5 segments and z39 segments
    # D-INT-10 at X 1.2-2.1 Z=5 is already an opening gap (no wall segment there) - OK
    # D-INT-11 at X 2.9-3.8 Z=5 gap - OK
    # D-INT-12 at X 1.2-2.1 Z=3.9 gap - OK
    # D-INT-13 at X 2.9-3.8 Z=3.9 gap - OK

    return walls

def build_opening_markers(cols, mats):
    """Visible door/window frame placeholders for blockout readability."""
    # Door frames (simple jambs) - blockout only
    door_specs = [
        ("D-ENT-01_frame", 2.0, 0.24, 2.4, (8.0, 0.10, 1.2), cols["doors_windows"]),
        ("D-EXT-02_frame", 0.24, 1.0, 2.1, (24.9, 15.5, 1.05), cols["doors_windows"]),
        ("D-EXT-03_frame", 1.0, 0.24, 2.1, (1.5, 17.9, 1.05), cols["doors_windows"]),
        ("D-INT-05_frame", 1.0, 0.16, 2.1, (9.0, 13.0, 1.05), cols["doors_windows"]),
        ("D-INT-07_frame", 0.16, 0.9, 2.1, (10.0, 15.45, 1.05), cols["doors_windows"]),
        ("D-INT-08_frame", 0.16, 0.9, 2.1, (14.0, 15.45, 1.05), cols["doors_windows"]),
        ("D-INT-09_frame", 0.16, 0.9, 2.1, (17.0, 15.45, 1.05), cols["doors_windows"]),
        ("D-INT-10_frame", 0.9, 0.16, 2.1, (1.65, 5.0, 1.05), cols["doors_windows"]),
        ("D-INT-11_frame", 0.9, 0.16, 2.1, (3.35, 5.0, 1.05), cols["doors_windows"]),
        ("D-INT-12_frame", 0.9, 0.14, 2.1, (1.65, 3.9, 1.05), cols["doors_windows"]),
        ("D-INT-13_frame", 0.9, 0.14, 2.1, (3.35, 3.9, 1.05), cols["doors_windows"]),
    ]
    for name, sx, sy, sz, loc, col in door_specs:
        add_box(name, (sx, sy, sz), loc, col, mats["frame"])

    # Window frame markers
    win_h = SPEC["window_head"] - SPEC["window_sill"]
    win_cz = SPEC["window_sill"] + win_h/2
    win_specs = [
        ("W-01_frame", 1.8, 0.24, win_h, (16.7, 0.10, win_cz)),
        ("W-02_frame", 1.8, 0.24, win_h, (19.3, 0.10, win_cz)),
        ("W-03_frame", 1.8, 0.24, win_h, (21.9, 0.10, win_cz)),
        ("W-04_frame", 1.4, 0.24, win_h, (23.9, 0.10, win_cz)),
        ("W-08_frame", 1.6, 0.24, win_h, (10.0, 0.10, win_cz)),
        ("W-05_frame", 0.24, 2.0, win_h, (24.9, 2.0, win_cz)),
        ("W-06_frame", 0.24, 2.0, win_h, (24.9, 7.5, win_cz)),
        ("W-07_frame", 0.24, 2.0, win_h, (24.9, 10.5, win_cz)),
    ]
    for name, sx, sy, sz, loc in win_specs:
        add_box(name, (sx, sy, sz), loc, cols["doors_windows"], mats["frame_glass"])

    # D-INT-06 food pass frame
    add_box("D-INT-06_frame", (2.0, 0.16, 1.2), (4.0, 13.0, 1.65), cols["doors_windows"], mats["frame"])

    # D-INT-04 privacy screen (steel + glass) - Option A passable blockout:
    # 3.0 m opening at X=17, Z 7.5-10.5 retained; posts at 7.5/8.5/9.5/10.5.
    # Two fixed steel+glass panels occupy the south bay (7.5-8.5) and north bay
    # (9.5-10.5). The central bay between the 8.5 m and 9.5 m posts is a clear
    # pass-through (no panel). No accessibility or fire-egress compliance claimed.
    panel_w = 0.96
    for label, ycenter in [("1", 8.0), ("3", 10.0)]:
        add_box(f"D-INT-04_screen_panel_{label}", (0.04, panel_w, 2.2), (17.0, ycenter, 1.1), cols["doors_windows"], mats["screen"])
    # posts
    for ypost in [7.5, 8.5, 9.5, 10.5]:
        add_box(f"D-INT-04_post_{ypost}", (0.08, 0.08, 2.3), (17.0, ypost, 1.15), cols["doors_windows"], mats["frame"])


def build_tables_and_chairs(cols, mats):
    """Blockout furniture: 12 identifiable tables + chairs. Simple geometry only."""
    tables = [
        # id, zone, seats, size(x,y), center(x,y), height
        ("T01","main",2,(0.80,0.80),(2.00,7.20),0.75),
        ("T02","main",2,(0.80,0.80),(2.00,10.80),0.75),
        ("T03","main",4,(1.20,0.80),(4.60,7.20),0.75),
        ("T04","main",4,(1.20,0.80),(7.20,7.20),0.75),
        ("T05","main",4,(1.20,0.80),(9.80,7.20),0.75),
        ("T06","main",4,(1.20,0.80),(4.60,10.80),0.75),
        ("T07","main",4,(1.20,0.80),(7.20,10.80),0.75),
        ("T08","main",4,(1.20,0.80),(9.80,10.80),0.75),
        ("T09","window",4,(1.20,0.80),(17.80,2.60),0.75),
        ("T10","window",4,(1.20,0.80),(21.40,2.60),0.75),
        ("T11","private",6,(1.80,0.90),(20.60,7.60),0.75),
        ("T12","private",6,(1.80,0.90),(20.60,10.80),0.75),
    ]

    chair_size = (0.45, 0.45, 0.90)  # blockout chair
    chair_seat_h = 0.45

    def chair_positions(tid, seats, size, center):
        cx, cy = center
        sx, sy = size
        out = []
        # 2-person: chairs on north/south
        if seats == 2:
            out = [(cx, cy - sy/2 - 0.35), (cx, cy + sy/2 + 0.35)]
        elif seats == 4:
            # 2 on long sides, 2 on ends
            out = [
                (cx - sx/4, cy - sy/2 - 0.35),
                (cx + sx/4, cy - sy/2 - 0.35),
                (cx - sx/4, cy + sy/2 + 0.35),
                (cx + sx/4, cy + sy/2 + 0.35),
            ]
        elif seats == 6:
            # 2 ends + 2 per long side
            out = [
                (cx - sx/3, cy - sy/2 - 0.35),
                (cx + sx/3, cy - sy/2 - 0.35),
                (cx - sx/3, cy + sy/2 + 0.35),
                (cx + sx/3, cy + sy/2 + 0.35),
                (cx - sx/2 - 0.35, cy),
                (cx + sx/2 + 0.35, cy),
            ]
        return out

    meta = []
    for tid, zone, seats, size, center, th in tables:
        col = cols["main_dining"] if zone == "main" else cols["window_dining"] if zone == "window" else cols["private_dining"]
        tname = f"table_{tid}"
        top = add_box(tname, (size[0], size[1], 0.05), (center[0], center[1], th - 0.025), col, mats["table_top"])
        bpy.context.view_layer.update()

        def parent_keep_transform(child):
            # Preserve world transform when parenting (prevents doubled child coordinates).
            child.parent = top
            child.matrix_parent_inverse = top.matrix_world.inverted()

        # base/pedestal block
        base = add_box(f"{tname}_base", (size[0]*0.25, size[1]*0.25, th - 0.05), (center[0], center[1], (th-0.05)/2), col, mats["table_base"])
        parent_keep_transform(base)

        # chairs
        positions = chair_positions(tid, seats, size, center)
        for i, (cx, cy) in enumerate(positions, start=1):
            cname = f"chair_{tid}_{i:02d}"
            chair = add_box(cname, chair_size, (cx, cy, chair_size[2]/2), cols["chairs"], mats["chair"])
            parent_keep_transform(chair)

        # simple clearance marker (non-rendered) as empty-sized thin box
        clearance = 0.90
        marker = add_box(f"{tname}_clearance", (size[0] + clearance*2, size[1] + clearance*2, 0.02), (center[0], center[1], 0.01), col, mats["clearance"])
        marker.hide_render = True
        marker.display_type = 'WIRE'
        parent_keep_transform(marker)

        meta.append({
            "table_id": tid,
            "object_name": tname,
            "seating_capacity": seats,
            "zone": zone,
            "position": {"x": center[0], "y": 0.0, "z": center[1]},
            "rotation_deg": {"x": 0, "y": 0, "z": 0},
            "dimensions_m": {"width": size[0], "depth": size[1], "height": th},
        })
    return meta


def build_basic_reception_waiting_kitchen(cols, mats):
    # Reception counter (simple blockout)
    add_box("reception_counter", (2.8, 0.7, 1.1), (8.0, 1.2, 0.55), cols["reception"], mats["counter"])
    add_box("reception_back_wall_panel", (3.2, 0.1, 1.4), (8.0, 0.35, 1.8), cols["reception"], mats["accent"])

    # Waiting bench (simple)
    add_box("waiting_bench", (1.8, 0.7, 0.8), (13.0, 1.2, 0.4), cols["waiting"], mats["sofa"])
    add_box("waiting_table", (0.6, 0.6, 0.45), (13.0, 2.2, 0.225), cols["waiting"], mats["table_base"])

    # Kitchen counters (blockout)
    add_box("kitchen_counter_north", (6.0, 0.8, 0.9), (5.0, 17.2, 0.45), cols["kitchen"], mats["counter"])
    add_box("kitchen_counter_island", (2.4, 1.0, 0.9), (5.0, 15.0, 0.45), cols["kitchen"], mats["counter"])
    add_box("kitchen_service_counter", (3.0, 0.6, 1.05), (4.0, 13.5, 0.525), cols["kitchen"], mats["counter"])
    # Storage/office basic blocks
    add_box("storage_shelving", (2.2, 0.5, 2.0), (15.5, 17.2, 1.0), cols["kitchen"], mats["shelf"])
    add_box("office_desk", (1.4, 0.7, 0.75), (15.5, 14.2, 0.375), cols["kitchen"], mats["table_base"])

    # Restroom fixtures (blockout only)
    # WC-1
    add_box("wc1_toilet", (0.40, 0.70, 0.45), (1.0, 1.0, 0.225), cols["restrooms"], mats["fixture"])
    add_box("wc1_basin", (0.50, 0.35, 0.85), (1.65, 3.5, 0.425), cols["restrooms"], mats["fixture"])
    # WC-2
    add_box("wc2_toilet", (0.40, 0.70, 0.45), (3.6, 1.0, 0.225), cols["restrooms"], mats["fixture"])
    add_box("wc2_basin", (0.50, 0.35, 0.85), (3.0, 3.5, 0.425), cols["restrooms"], mats["fixture"])


def add_cameras(cols):
    cams = []

    # target empty at building center
    target = bpy.data.objects.new("CAM_target_center", None)
    target.location = (12.5, 9.0, 1.6)
    target.empty_display_type = 'PLAIN_AXES'
    link_to_collection(target, cols["cameras"])

    def make_cam(name, loc, lens=35, ortho=False, ortho_scale=30, track=True, aim=None):
        cam_data = bpy.data.cameras.new(name)
        cam_data.lens = lens
        cam_data.clip_end = 200
        if ortho:
            cam_data.type = 'ORTHO'
            cam_data.ortho_scale = ortho_scale
        cam_obj = bpy.data.objects.new(name, cam_data)
        cam_obj.location = loc
        link_to_collection(cam_obj, cols["cameras"])
        if aim is not None:
            cam_obj.rotation_euler = (Vector(aim) - Vector(loc)).normalized().to_track_quat('-Z', 'Y').to_euler()
        elif track:
            con = cam_obj.constraints.new(type='TRACK_TO')
            con.target = target
            con.track_axis = 'TRACK_NEGATIVE_Z'
            con.up_axis = 'UP_Y'
        cams.append(cam_obj)
        return cam_obj

    # Required evidence views
    top = make_cam("CAM_top_down", (12.5, 9.0, 35.0), ortho=True, ortho_scale=36, track=False)
    top.rotation_euler = (0, 0, 0)

    front = make_cam("CAM_front_south", (12.5, -20.0, 3.0), ortho=True, ortho_scale=30, track=False)
    front.rotation_euler = (math.radians(90), 0, 0)

    side = make_cam("CAM_side_east", (45.0, 9.0, 3.0), ortho=True, ortho_scale=22, track=False)
    side.rotation_euler = (math.radians(90), 0, math.radians(90))

    make_cam("CAM_perspective", (-10.0, -12.0, 26.0), lens=35, ortho=False, track=True)

    # Supplementary views (Stage 2C camera-only corrections; Stage 2D approved 2D-C1/C2/C3-ALT)
    make_cam("CAM_iso_overview", (-8, -8, 26), lens=35, ortho=False, track=True)
    make_cam("CAM_entrance", (8.0, 4.5, 2.4), lens=20, ortho=False, aim=(8.0, 10.5, 1.0))
    make_cam("CAM_main_dining", (2.5, 6.2, 2.8), lens=20, ortho=False, aim=(7.2, 9.0, 0.9))
    make_cam("CAM_private_dining", (23.8, 9.0, 2.6), lens=22, ortho=False, aim=(17.0, 9.0, 1.5))
    make_cam("CAM_window_dining", (19.6, 5.0, 2.2), lens=20, ortho=False, aim=(19.6, 2.6, 0.9))

    bpy.context.scene.camera = bpy.data.objects.get("CAM_perspective")
    return cams


def add_lights_blockout(cols):
    # Minimal functional lights for screenshots only (not final lighting design)
    def sun(name, loc, energy):
        data = bpy.data.lights.new(name=name, type='SUN')
        data.energy = energy
        obj = bpy.data.objects.new(name, data)
        obj.location = loc
        obj.rotation_euler = (math.radians(55), math.radians(10), math.radians(35))
        link_to_collection(obj, cols["lighting"])
        return obj
    def area(name, loc, energy, size):
        data = bpy.data.lights.new(name=name, type='AREA')
        data.energy = energy
        data.size = size
        obj = bpy.data.objects.new(name, data)
        obj.location = loc
        obj.rotation_euler = (0, 0, 0)
        link_to_collection(obj, cols["lighting"])
        return obj
    sun("LIGHT_sun_blockout", (10, -10, 20), 2.5)
    area("LIGHT_fill_main", (8.5, 9.0, 5.5), 250, 6)
    area("LIGHT_fill_private", (21.0, 9.0, 5.5), 180, 4)
    area("LIGHT_fill_window_dining", (19.6, 2.6, 5.5), 160, 5)


def setup_render_settings(render_dir):
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items.keys() else 'BLENDER_EEVEE'
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    ensure_dir(render_dir)
    return scene


def render_cameras(render_dir):
    scene = setup_render_settings(render_dir)
    outputs = []
    for cam_name in ["CAM_top_down","CAM_front_south","CAM_side_east","CAM_perspective","CAM_iso_overview","CAM_entrance","CAM_main_dining","CAM_private_dining","CAM_window_dining"]:
        cam = bpy.data.objects.get(cam_name)
        if not cam:
            continue
        scene.camera = cam
        path = os.path.join(render_dir, f"{cam_name}.png")
        scene.render.filepath = path
        bpy.ops.render.render(write_still=True)
        outputs.append(path)
    return outputs


def export_glance_summary(path, table_meta):
    summary = {
        "stage": "stage-2-blockout",
        "footprint_m": {"x": SPEC["width_x"], "z": SPEC["depth_z"]},
        "wall_height_m": SPEC["wall_h"],
        "wall_thickness_m": {"exterior": SPEC["ext_wall_t"], "interior": SPEC["int_wall_t"]},
        "approved": APPROVED,
        "table_count": len(table_meta),
        "seat_total": sum(t["seating_capacity"] for t in table_meta),
    }
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2)


def main():
    # Parse args after --
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    else:
        argv = []
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', required=True)
    parser.add_argument('--render-dir', required=True)
    parser.add_argument('--evidence-dir', default=None,
                        help='Optional separate directory for metadata/summary/mesh-quality JSON so original evidence is preserved')
    parser.add_argument('--no-render', action='store_true')
    args = parser.parse_args(argv)

    clear_scene()
    cols = build_collections()

    mats = {
        "floor": make_material("MAT_floor_blockout", (0.45, 0.45, 0.46, 1)),
        "ceiling": make_material("MAT_ceiling_blockout", (0.75, 0.75, 0.75, 1)),
        "wall_ext": make_material("MAT_wall_ext_blockout", (0.62, 0.58, 0.55, 1)),
        "wall_int": make_material("MAT_wall_int_blockout", (0.78, 0.75, 0.72, 1)),
        "frame": make_material("MAT_frame_blockout", (0.12, 0.12, 0.13, 1)),
        "frame_glass": make_material("MAT_frame_glass_blockout", (0.35, 0.50, 0.58, 1)),
        "screen": make_material("MAT_screen_blockout", (0.50, 0.60, 0.65, 0.5)),
        "table_top": make_material("MAT_table_top_blockout", (0.42, 0.28, 0.18, 1)),
        "table_base": make_material("MAT_table_base_blockout", (0.15, 0.15, 0.16, 1)),
        "chair": make_material("MAT_chair_blockout", (0.25, 0.22, 0.20, 1)),
        "clearance": make_material("MAT_clearance_blockout", (0.9, 0.3, 0.2, 0.2)),
        "counter": make_material("MAT_counter_blockout", (0.55, 0.55, 0.56, 1)),
        "accent": make_material("MAT_accent_blockout", (0.35, 0.20, 0.18, 1)),
        "sofa": make_material("MAT_sofa_blockout", (0.30, 0.30, 0.32, 1)),
        "shelf": make_material("MAT_shelf_blockout", (0.35, 0.30, 0.25, 1)),
        "fixture": make_material("MAT_fixture_blockout", (0.85, 0.85, 0.86, 1)),
        "cutter": make_material("MAT_cutter", (1, 0, 1, 1)),
    }

    build_floor_and_ceiling(cols, mats)
    build_exterior_walls(cols, mats)
    build_interior_walls(cols, mats)
    build_opening_markers(cols, mats)
    table_meta = build_tables_and_chairs(cols, mats)
    build_basic_reception_waiting_kitchen(cols, mats)
    add_cameras(cols)
    add_lights_blockout(cols)

    # Mesh quality audit + minimal cleanup of boolean-cut geometry (C3)
    mesh_report = audit_and_cleanup_meshes({
        "wall_ext_south", "wall_ext_north", "wall_ext_east", "int_z13_pass_segment",
    })

    # Save blend
    ensure_dir(os.path.dirname(args.out))
    bpy.ops.wm.save_as_mainfile(filepath=args.out)

    # Save table metadata draft (blockout) and mesh quality evidence
    evidence_dir = args.evidence_dir or os.path.join(os.path.dirname(os.path.dirname(args.out)), "docs", "stage-2")
    ensure_dir(evidence_dir)
    meta_path = os.path.join(evidence_dir, "restaurant-tables.blockout.json")
    with open(meta_path, 'w', encoding='utf-8') as f:
        json.dump({"stage": "stage-2-blockout-corrected", "tables": table_meta}, f, indent=2)

    export_glance_summary(os.path.join(evidence_dir, "blockout-summary.json"), table_meta)
    mesh_report_path = os.path.join(evidence_dir, "mesh-quality.json")
    with open(mesh_report_path, 'w', encoding='utf-8') as f:
        json.dump(mesh_report, f, indent=2)

    if not args.no_render:
        render_cameras(args.render_dir)

    print("STAGE2_BLOCKOUT_COMPLETE")
    print(f"BLEND={args.out}")
    print(f"TABLES={len(table_meta)}")


if __name__ == "__main__":
    main()
