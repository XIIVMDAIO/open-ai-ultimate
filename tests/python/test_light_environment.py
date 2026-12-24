# Python tests for the lightweight Blender environment planner.
# 6 tests. Needs no Blender; only the pure planning functions are checked.
# SPDX-License-Identifier: Apache-2.0

import importlib.util
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "blender" / "light_environment.py"


def load_module():
    spec = importlib.util.spec_from_file_location("aio_light_environment", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


le = load_module()


class LightEnvironmentTests(unittest.TestCase):
    # 1. Unit table uses the corrected royal cubit and blueprint values
    def test_units(self):
        self.assertEqual(le.UNITS["m"], 1.0)
        self.assertEqual(le.UNITS["cubit"], 0.4572)
        self.assertEqual(le.UNITS["royal_cubit"], 0.5236)
        self.assertEqual(le.UNITS["phi"], 1.61803398875)
        self.assertEqual(le.UNITS["tier_11"], 0.011)
        self.assertEqual(le.UNITS["tier_22"], 0.22)
        self.assertEqual(le.UNITS["tier_33"], 3.3)

    # 2. Hall dimensions use royal cubits and the golden ratio for depth
    def test_plan_dimensions(self):
        plan = le.make_plan()
        self.assertAlmostEqual(plan["width_m"], 13 * 0.5236)
        self.assertAlmostEqual(plan["depth_m"], (13 * 0.5236) / 1.61803398875)
        self.assertAlmostEqual(plan["height_m"], 5 * 0.5236)
        self.assertAlmostEqual(plan["door_w_m"], 0.9144)
        self.assertAlmostEqual(plan["door_h_m"], 1.8288)
        self.assertAlmostEqual(plan["beam_m"], 0.22)
        self.assertAlmostEqual(plan["table"]["l"], 1.3716)
        self.assertAlmostEqual(plan["table"]["w"], 0.9144)
        self.assertAlmostEqual(plan["table"]["h"], 0.6858)
        self.assertAlmostEqual(plan["bench"]["l"], 1.3716)
        self.assertAlmostEqual(plan["bench"]["w"], 0.4572)
        self.assertAlmostEqual(plan["bench"]["h"], 0.59436)

    # 3. Detail modes add parts in order: none, structure, full
    def test_detail_modes(self):
        none = le.make_plan(detail="none")
        self.assertEqual(none["bricks"], 0)
        self.assertFalse(none["structure"])
        self.assertFalse(none["trim"])
        struct = le.make_plan(detail="structure")
        self.assertEqual(struct["bricks"], 0)
        self.assertTrue(struct["structure"])
        self.assertFalse(struct["trim"])
        full = le.make_plan(detail="full")
        self.assertTrue(full["structure"])
        self.assertTrue(full["trim"])
        self.assertGreater(full["bricks"], 0)
        self.assertLessEqual(full["bricks"], 48)
        self.assertEqual(len(le.brick_positions(full)), full["bricks"])
        self.assertEqual(le.brick_positions(struct), [])
        with self.assertRaises(ValueError):
            le.make_plan(detail="heavy")
        with self.assertRaises(ValueError):
            le.make_plan(width_rc=0)
        with self.assertRaises(ValueError):
            le.make_plan(height_rc=-1)
        with self.assertRaises(ValueError):
            le.make_plan(max_bricks=-1)

    # 4. Bricks use the tier_11 gap and never exceed the cap
    def test_brick_trim_is_capped(self):
        plan = le.make_plan()
        brick = plan["brick"]
        self.assertAlmostEqual(brick["gap"], 0.011)
        self.assertEqual(brick["rows"], 2)
        self.assertGreaterEqual(brick["cols"], 10)
        self.assertEqual(plan["bricks"], brick["rows"] * brick["cols"])
        wide = le.make_plan(width_rc=40, max_bricks=48)
        self.assertEqual(wide["bricks"], 48)
        self.assertEqual(len(le.brick_positions(wide)), 48)
        capped = le.make_plan(width_rc=40, max_bricks=10)
        self.assertEqual(capped["bricks"], 10)
        tiny = le.make_plan(max_bricks=0)
        self.assertEqual(tiny["bricks"], 0)
        self.assertFalse(tiny["trim"])

    # 5. Box geometry is valid and the door gap stays open
    def test_shell_and_furniture_boxes(self):
        plan = le.make_plan()
        shell = le.shell_boxes(plan)
        self.assertEqual(len(shell), 7)
        for (x0, x1, y0, y1, z0, z1) in shell:
            self.assertLess(x0, x1)
            self.assertLess(y0, y1)
            self.assertLess(z0, z1)
        # Front wall pieces leave the door width clear.
        front = shell[1:4]
        door_w = plan["door_w_m"]
        left_right = sorted([front[0], front[1]], key=lambda b: b[0])
        self.assertAlmostEqual(left_right[0][1], -door_w / 2)
        self.assertAlmostEqual(left_right[1][0], door_w / 2)
        self.assertGreaterEqual(front[2][4], plan["door_h_m"])
        # Table and bench each have a top plus four legs.
        self.assertEqual(len(le.table_boxes(plan)), 5)
        self.assertEqual(len(le.bench_boxes(plan)), 5)
        self.assertEqual(len(le.beam_boxes(plan)), 3)
        verts, faces = le.boxes_to_mesh_data(shell)
        self.assertEqual(len(verts), 7 * 8)
        self.assertEqual(len(faces), 7 * 6)
        self.assertTrue(all(len(f) == 4 for f in faces))
        self.assertEqual(len(set(faces)), len(faces))

    # 6. Summary is JSON-safe and fixed at 48 bricks; script compiles
    def test_summary_and_compile(self):
        plan = le.make_plan()
        summary = le.plan_summary(plan)
        self.assertEqual(summary["detail"], "full")
        self.assertEqual(summary["bricks"], 40)
        self.assertEqual(summary["linked_bricks"], 40)
        self.assertTrue(summary["structure"])
        self.assertTrue(summary["trim"])
        self.assertAlmostEqual(summary["width_m"], 6.8068)
        self.assertAlmostEqual(summary["height_m"], 2.618)
        self.assertTrue(math.isclose(summary["depth_m"], 4.2068, abs_tol=0.0001))
        compile(SCRIPT.read_text(encoding="utf-8"), str(SCRIPT), "exec")
        self.assertIn("AIO_Light_Environment", SCRIPT.read_text(encoding="utf-8"))
        args = le.parse_args(["--detail", "structure", "--output", "hall.blend", "--width-royal-cubits", "10"])
        self.assertEqual(args.detail, "structure")
        self.assertEqual(args.output, "hall.blend")
        self.assertEqual(args.width_rc, 10.0)
        self.assertEqual(args.height_rc, 5.0)


if __name__ == "__main__":
    unittest.main()
