#!/usr/bin/env python3
# Open Ai Ultimate — lightweight clean-room Blender environment builder.
# SPDX-License-Identifier: Apache-2.0
"""Build one small clean-room hall in Blender, with light geometry.

Run inside Blender 3.6+ or 4.x:

    blender --background --python blender/light_environment.py -- --output light-hall.blend

Options after `--`:
    --output PATH            Save the scene as a .blend file.
    --detail none|structure|full   What to build (default: full).
    --width-royal-cubits N   Hall width in royal cubits (default: 13).
    --height-royal-cubits N  Hall height in royal cubits (default: 5).
    --keep-default           Do not start from an empty scene in background mode.

The hall uses the blueprint table with the corrected royal cubit of 0.5236 m:
m, common cubit (0.4572 m), royal cubit (0.5236 m), phi (1.61803398875),
tier_11 (0.011 m), tier_22 (0.22 m) and tier_33 (3.3 m). Depth is the width
divided by phi. Walls, beams and furniture use simple boxes. Bricks are
linked copies of one small mesh, with tier_11 gaps. No image textures and no
outside assets are used.

The planning functions work without Blender so tests can check them. The 3D
builder needs `bpy` and runs only inside Blender.
"""

import argparse
import json
import math
import os
import sys

try:
    import bpy
except ImportError:  # the pure planning functions still work
    bpy = None

PHI = 1.61803398875
UNITS = {
    "m": 1.0,
    "cubit": 0.4572,
    "royal_cubit": 0.5236,
    "phi": PHI,
    "tier_11": 0.011,
    "tier_22": 0.22,
    "tier_33": 3.3,
}
DETAIL_MODES = ("none", "structure", "full")
ROYAL_CUBIT = UNITS["royal_cubit"]
COMMON_CUBIT = UNITS["cubit"]
BEAM = UNITS["tier_22"]
GAP = UNITS["tier_11"]
WALL_T = 0.22
FLOOR_T = 0.08
BRICK_L = 0.30
BRICK_D = 0.075
BRICK_H = 0.15
TABLE_TOP = 0.08
BENCH_TOP = 0.06
LEG = 0.07


def make_plan(width_rc=13.0, height_rc=5.0, detail="full", max_bricks=48):
    """Return a pure plan (meters and counts) for the hall. No bpy needed."""
    if detail not in DETAIL_MODES:
        raise ValueError("detail must be none, structure or full")
    if not isinstance(width_rc, (int, float)) or not math.isfinite(width_rc) or width_rc <= 0:
        raise ValueError("width_rc must be a positive finite number")
    if not isinstance(height_rc, (int, float)) or not math.isfinite(height_rc) or height_rc <= 0:
        raise ValueError("height_rc must be a positive finite number")
    if not isinstance(max_bricks, int) or max_bricks < 0:
        raise ValueError("max_bricks must be a non-negative whole number")
    width = width_rc * ROYAL_CUBIT
    height = height_rc * ROYAL_CUBIT
    depth = width / PHI
    door_w = 2.0 * COMMON_CUBIT
    door_h = 4.0 * COMMON_CUBIT
    table_l = 3.0 * COMMON_CUBIT
    table_w = 2.0 * COMMON_CUBIT
    table_h = 1.5 * COMMON_CUBIT
    bench_l = 3.0 * COMMON_CUBIT
    bench_w = 1.0 * COMMON_CUBIT
    bench_h = 1.3 * COMMON_CUBIT
    inner_w = width - 2.0 * WALL_T
    if detail == "full" and max_bricks > 0:
        rows = min(2, max_bricks)
        cols = min(int((inner_w + GAP) // (BRICK_L + GAP)), max_bricks // rows)
    else:
        rows = 0
        cols = 0
    bricks = rows * cols
    structure = detail in ("structure", "full")
    trim = detail == "full" and bricks > 0
    return {
        "width_m": width,
        "depth_m": depth,
        "height_m": height,
        "wall_t_m": WALL_T,
        "floor_t_m": FLOOR_T,
        "door_w_m": door_w,
        "door_h_m": door_h,
        "beam_m": BEAM,
        "table": {"l": table_l, "w": table_w, "h": table_h},
        "bench": {"l": bench_l, "w": bench_w, "h": bench_h},
        "brick": {"l": BRICK_L, "d": BRICK_D, "h": BRICK_H, "gap": GAP, "rows": rows, "cols": cols},
        "bricks": bricks,
        "structure": structure,
        "trim": trim,
        "detail": detail,
    }


def _box(x0, x1, y0, y1, z0, z1):
    return (min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1), min(z0, z1), max(z0, z1))


def shell_boxes(plan):
    """Floor and five wall pieces; the front wall leaves a door opening."""
    w = plan["width_m"]
    d = plan["depth_m"]
    h = plan["height_m"]
    t = plan["wall_t_m"]
    ft = plan["floor_t_m"]
    dw = plan["door_w_m"]
    dh = plan["door_h_m"]
    hw = w / 2.0
    return [
        _box(-hw, hw, 0.0, d, -ft, 0.0),  # floor
        _box(-hw, -dw / 2.0, 0.0, t, 0.0, h),  # front wall, left of door
        _box(dw / 2.0, hw, 0.0, t, 0.0, h),  # front wall, right of door
        _box(-dw / 2.0, dw / 2.0, 0.0, t, dh, h),  # lintel above door
        _box(-hw, hw, d - t, d, 0.0, h),  # back wall
        _box(-hw, -hw + t, t, d - t, 0.0, h),  # left wall
        _box(hw - t, hw, t, d - t, 0.0, h),  # right wall
    ]


def beam_boxes(plan):
    """Three ceiling beams across the width, 0.22 m square (tier_22)."""
    w = plan["width_m"]
    d = plan["depth_m"]
    h = plan["height_m"]
    t = plan["wall_t_m"]
    b = plan["beam_m"]
    x0 = -w / 2.0 + t
    x1 = w / 2.0 - t
    out = []
    for frac in (0.25, 0.5, 0.75):
        yc = d * frac
        out.append(_box(x0, x1, yc - b / 2.0, yc + b / 2.0, h - b, h))
    return out


def table_boxes(plan):
    """One table: top plus four legs, placed left of center."""
    w = plan["width_m"]
    d = plan["depth_m"]
    table = plan["table"]
    tl, tw, th = table["l"], table["w"], table["h"]
    cx = -w * 0.18
    cy = d * 0.55
    ztop = th - TABLE_TOP
    out = [_box(cx - tl / 2.0, cx + tl / 2.0, cy - tw / 2.0, cy + tw / 2.0, ztop, th)]
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            lx = cx + sx * (tl / 2.0 - LEG)
            ly = cy + sy * (tw / 2.0 - LEG)
            out.append(_box(lx, lx + LEG, ly, ly + LEG, 0.0, ztop))
    return out


def bench_boxes(plan):
    """One bench behind the table."""
    w = plan["width_m"]
    d = plan["depth_m"]
    table = plan["table"]
    bench = plan["bench"]
    bl, bw, bh = bench["l"], bench["w"], bench["h"]
    cx = -w * 0.18
    cy = d * 0.55 + table["w"] / 2.0 + bw / 2.0 + 0.25
    ztop = bh - BENCH_TOP
    out = [_box(cx - bl / 2.0, cx + bl / 2.0, cy - bw / 2.0, cy + bw / 2.0, ztop, bh)]
    for sx in (-1.0, 1.0):
        for sy in (-1.0, 1.0):
            lx = cx + sx * (bl / 2.0 - LEG)
            ly = cy + sy * (bw / 2.0 - LEG)
            out.append(_box(lx, lx + LEG, ly, ly + LEG, 0.0, ztop))
    return out


def brick_positions(plan):
    """Centers of the instanced bricks on the inner back wall."""
    if not plan["trim"]:
        return []
    w = plan["width_m"]
    d = plan["depth_m"]
    t = plan["wall_t_m"]
    brick = plan["brick"]
    bl, bd, bh, gap = brick["l"], brick["d"], brick["h"], brick["gap"]
    cols, rows = brick["cols"], brick["rows"]
    span = cols * (bl + gap) - gap
    x0 = -span / 2.0 + bl / 2.0
    y = d - t - bd / 2.0
    z0 = 0.55 + bh / 2.0
    out = []
    for r in range(rows):
        for c in range(cols):
            out.append((round(x0 + c * (bl + gap), 6), round(y, 6), round(z0 + r * (bh + gap), 6)))
    return out


def boxes_to_mesh_data(boxes):
    """Turn boxes into one low-poly mesh: 8 vertices and 6 faces per box."""
    verts = []
    faces = []
    for (x0, x1, y0, y1, z0, z1) in boxes:
        base = len(verts)
        verts.extend(
            [
                (x0, y0, z0),
                (x1, y0, z0),
                (x1, y1, z0),
                (x0, y1, z0),
                (x0, y0, z1),
                (x1, y0, z1),
                (x1, y1, z1),
                (x0, y1, z1),
            ]
        )
        faces.extend(
            [
                (base + 0, base + 3, base + 2, base + 1),
                (base + 4, base + 5, base + 6, base + 7),
                (base + 0, base + 1, base + 5, base + 4),
                (base + 1, base + 2, base + 6, base + 5),
                (base + 2, base + 3, base + 7, base + 6),
                (base + 3, base + 0, base + 4, base + 7),
            ]
        )
    return verts, faces


def plan_summary(plan):
    """A small JSON-safe summary of what the plan builds."""
    return {
        "detail": plan["detail"],
        "width_m": round(plan["width_m"], 4),
        "depth_m": round(plan["depth_m"], 4),
        "height_m": round(plan["height_m"], 4),
        "door_w_m": round(plan["door_w_m"], 4),
        "door_h_m": round(plan["door_h_m"], 4),
        "bricks": plan["bricks"],
        "structure": plan["structure"],
        "trim": plan["trim"],
        "linked_bricks": len(brick_positions(plan)),
    }


def _material(name, color, roughness):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf is not None:
        bsdf.inputs["Base Color"].default_value = (color[0], color[1], color[2], 1.0)
        bsdf.inputs["Roughness"].default_value = roughness
    mat.diffuse_color = (color[0], color[1], color[2], 1.0)
    return mat


def _add_mesh_object(name, boxes, material, collection):
    verts, faces = boxes_to_mesh_data(boxes)
    mesh = bpy.data.meshes.new(name + "_Mesh")
    mesh.from_pydata(verts, [], faces)
    mesh.validate()
    mesh.update()
    mesh.materials.append(material)
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    return obj


def build_scene(plan, keep_default=False):
    """Build the hall in Blender. Needs bpy. Returns the collection name."""
    if bpy is None:
        raise RuntimeError("build_scene needs Blender (bpy). Plan functions work without it.")
    if bpy.app.background and not keep_default:
        bpy.ops.wm.read_factory_settings(use_empty=True)
    collection = bpy.data.collections.new("AIO_Light_Environment")
    bpy.context.scene.collection.children.link(collection)
    plaster = _material("AIO_Plaster", (0.78, 0.74, 0.66), 0.9)
    wood = _material("AIO_Wood", (0.35, 0.22, 0.12), 0.8)
    brick_mat = _material("AIO_Brick", (0.55, 0.27, 0.18), 0.9)
    _add_mesh_object("AIO_Hall", shell_boxes(plan), plaster, collection)
    if plan["structure"]:
        _add_mesh_object("AIO_Beams", beam_boxes(plan), wood, collection)
        _add_mesh_object("AIO_Table", table_boxes(plan), wood, collection)
        _add_mesh_object("AIO_Bench", bench_boxes(plan), wood, collection)
    if plan["trim"]:
        brick = plan["brick"]
        base_box = [
            _box(-brick["l"] / 2.0, brick["l"] / 2.0, -brick["d"] / 2.0, brick["d"] / 2.0, -brick["h"] / 2.0, brick["h"] / 2.0)
        ]
        verts, faces = boxes_to_mesh_data(base_box)
        mesh = bpy.data.meshes.new("AIO_Brick_Mesh")
        mesh.from_pydata(verts, [], faces)
        mesh.validate()
        mesh.update()
        mesh.materials.append(brick_mat)
        for i, pos in enumerate(brick_positions(plan), start=1):
            obj = bpy.data.objects.new("AIO_Brick_%02d" % i, mesh)
            obj.location = pos
            collection.objects.link(obj)
    return collection.name


def parse_args(argv):
    parser = argparse.ArgumentParser(description="Build a lightweight clean-room hall in Blender.")
    parser.add_argument("--output", default=None, help="Save the scene as a .blend file.")
    parser.add_argument("--detail", choices=DETAIL_MODES, default="full")
    parser.add_argument("--width-royal-cubits", dest="width_rc", type=float, default=13.0)
    parser.add_argument("--height-royal-cubits", dest="height_rc", type=float, default=5.0)
    parser.add_argument("--max-bricks", dest="max_bricks", type=int, default=48)
    parser.add_argument("--keep-default", action="store_true")
    return parser.parse_args(argv)


def main(argv=None):
    if argv is None:
        if bpy is not None:
            # When Blender runs the script, pass arguments after `--`.
            argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
        else:
            argv = sys.argv[1:]
    args = parse_args(list(argv))
    plan = make_plan(
        width_rc=args.width_rc,
        height_rc=args.height_rc,
        detail=args.detail,
        max_bricks=args.max_bricks,
    )
    summary = plan_summary(plan)
    if bpy is None:
        raise SystemExit(
            "This script needs Blender for 3D output. Run it with: "
            "blender --background --python blender/light_environment.py -- --output light-hall.blend"
        )
    collection = build_scene(plan, keep_default=args.keep_default)
    summary["collection"] = collection
    if args.output:
        folder = os.path.dirname(os.path.abspath(args.output))
        os.makedirs(folder, exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(args.output))
        summary["saved"] = args.output
    print("AIO_LIGHT_ENVIRONMENT " + json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
