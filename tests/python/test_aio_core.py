# Python tests for the opt-in AIO reference core (blueprint v5 actions).
# 7 tests. Uses an in-memory SQLite database only.
# SPDX-License-Identifier: Apache-2.0

import sqlite3
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "python"))

from purewhole import aio_core  # noqa: E402


def make_db():
    conn = sqlite3.connect(":memory:")
    aio_core.init_db(conn)
    return conn


def add_seed(conn, npc_id, name, x, y, **extra):
    fields = {
        "id": npc_id,
        "name": name,
        "meaning": extra.get("meaning", "test"),
        "zone": extra.get("zone", "town"),
        "x": x,
        "y": y,
        "activity": extra.get("activity", "wiping mugs"),
        "schedule_anchor": extra.get("schedule_anchor", "morning"),
        "childhood_memory": extra.get("childhood_memory", ""),
    }
    for trait in ("passions", "dreams", "hopes", "fears", "loves", "lovers", "hatred", "deceit"):
        fields[trait] = extra.get(trait, "")
    cols = ", ".join(fields)
    marks = ", ".join("?" for _ in fields)
    conn.execute(f"INSERT INTO seeds ({cols}) VALUES ({marks})", tuple(fields.values()))
    conn.commit()


class AioCoreTests(unittest.TestCase):
    # 1. Conversion uses the blueprint table with the corrected royal cubit
    def test_convert_units(self):
        conv = aio_core.aio_convert
        self.assertEqual(conv(10, "royal_cubit", "m"), {"state": 1, "status": "ok", "value": 5.236, "unit": "m"})
        self.assertEqual(conv(10, "cubit", "m")["value"], 4.572)
        self.assertEqual(conv(10, "common_cubit", "m")["value"], 4.572)
        self.assertEqual(conv(1, "phi", "m")["value"], 1.618034)
        self.assertEqual(conv(1, "tier_11", "m")["value"], 0.011)
        self.assertEqual(conv(1, "tier_22", "m")["value"], 0.22)
        self.assertEqual(conv(1, "tier_33", "m")["value"], 3.3)
        self.assertEqual(conv(1, "m", "royal_cubit")["value"], 1.909855)
        self.assertEqual(
            conv(1, "parsec", "m"),
            {"state": 1, "status": "return_to_source", "reason": "unsupported_unit_or_value"},
        )
        self.assertEqual(conv(float("inf"), "m", "m")["status"], "return_to_source")
        self.assertEqual(conv(True, "m", "m")["status"], "return_to_source")

    # 2. Stream tick wakes only actors inside the radius, with detail tiers
    def test_stream_tick_near_and_far(self):
        conn = make_db()
        add_seed(conn, "a", "Ari", 0, 0, activity="wiping mugs")
        add_seed(conn, "b", "Bram", 5, 0, activity="tuning a cedar guitar")
        add_seed(conn, "c", "Cora", 60, 0, activity="watching stars")
        near = aio_core.aio_stream_tick(conn, 0, 0, 10, 7)
        self.assertEqual((near["state"], near["active_count"], near["dormant_count"]), (1, 2, 1))
        self.assertEqual([a["id"] for a in near["active"]], ["a", "b"])
        self.assertEqual([a["detail_tier"] for a in near["active"]], [11, 11])
        states = dict(conn.execute("SELECT id, state FROM seeds").fetchall())
        self.assertEqual(states, {"a": 1, "b": 1, "c": 0})
        far = aio_core.aio_stream_tick(conn, 500, 500, 10, 8)
        self.assertEqual((far["active_count"], far["dormant_count"]), (0, 3))
        states = dict(conn.execute("SELECT id, state FROM seeds").fetchall())
        self.assertEqual(states, {"a": 0, "b": 0, "c": 0})
        tiers = aio_core.aio_stream_tick(conn, 0, 0, 70, 9)
        self.assertEqual(tiers["active_count"], 3)
        self.assertEqual([a["detail_tier"] for a in tiers["active"]], [11, 11, 33])
        add_seed(conn, "d", "Dax", 20, 0)
        mid = aio_core.aio_stream_tick(conn, 0, 0, 22, 10)
        self.assertEqual({a["id"]: a["detail_tier"] for a in mid["active"]}, {"a": 11, "b": 11, "d": 22})
        self.assertEqual({a["id"]: a["distance_m"] for a in mid["active"]}["d"], 20.0)

    # 3. Asset spec is clean-room, validates target and tier, writes nothing
    def test_asset_spec(self):
        spec = aio_core.aio_asset_spec("blender", 11)
        self.assertEqual(spec["status"], "clean_room_spec")
        self.assertTrue(spec["original_geometry"])
        self.assertEqual(spec["materials"], ["brick", "mortar", "wood", "cloth"])
        self.assertEqual(aio_core.aio_asset_spec("ue5", 22)["tier"], 22)
        self.assertEqual(aio_core.aio_asset_spec("2d", 33)["materials"], ["tower", "plaza", "horizon_ridge"])
        vtuber = aio_core.aio_asset_spec("vtuber", 11)
        self.assertEqual(vtuber["status"], "clean_room_spec")
        self.assertEqual(vtuber["materials"], ["avatar", "expressions", "lip_sync"])
        self.assertEqual(aio_core.aio_asset_spec("vtuber", 22)["materials"], ["outfit", "rig", "props"])
        self.assertEqual(aio_core.aio_asset_spec("vtuber", 33)["materials"], ["stage", "backdrop", "landmark"])
        self.assertEqual(aio_core.aio_asset_spec("maya", 11)["status"], "return_to_source")
        self.assertEqual(aio_core.aio_asset_spec("blender", 44)["reason"], "unsupported_target_or_tier")

    # 4. Media bridge needs explicit consent and a known mode
    def test_media_bridge_consent(self):
        self.assertEqual(
            aio_core.aio_media_bridge("voice", False),
            {"state": 1, "status": "return_to_source", "reason": "ankh_key_consent_required"},
        )
        self.assertEqual(aio_core.aio_media_bridge("voice", "yes")["reason"], "ankh_key_consent_required")
        for mode in ("voice", "video", "vtuber", "music", "hangout", "coop"):
            self.assertEqual(aio_core.aio_media_bridge(mode, True)["status"], "ready")
        self.assertEqual(aio_core.aio_media_bridge("telepathy", True)["reason"], "unsupported_mode")

    # 5. Emergency returns a URI only on explicit confirmation
    def test_emergency_requires_confirmation(self):
        self.assertEqual(
            aio_core.aio_emergency(False),
            {"state": 1, "status": "return_to_source", "reason": "explicit_user_trigger_required"},
        )
        self.assertEqual(aio_core.aio_emergency("yes", "1 Main St")["reason"], "explicit_user_trigger_required")
        self.assertEqual(aio_core.aio_emergency(True)["location"], "not_shared")
        ans = aio_core.aio_emergency(True, "10 Main St")
        self.assertEqual(ans["dial"], "tel:911")
        self.assertEqual(ans["location"], "10 Main St")
        self.assertEqual(ans["state"], 1)

    # 6. Nomad archive keeps one compact row and replaces the older one
    def test_nomad_archive_single_row(self):
        conn = make_db()
        first = aio_core.aio_nomad_archive(conn, "4.0", "reference core", 10)
        self.assertEqual(first["status"], "stored")
        second = aio_core.aio_nomad_archive(conn, "5.0", "unified blueprint", 20)
        self.assertEqual(second["row"], {"version": "5.0", "milestone": "unified blueprint", "updated_tick": 20})
        rows = conn.execute("SELECT slot, version, milestone, updated_tick FROM archive").fetchall()
        self.assertEqual(rows, [(1, "5.0", "unified blueprint", 20)])
        self.assertEqual(aio_core.aio_nomad_archive(conn, "", "x")["reason"], "missing_version")
        self.assertEqual(aio_core.aio_nomad_archive(conn, "5.0", "")["reason"], "missing_milestone")

    # 7. Schema keeps the full biographical seed fields at rest (state 0)
    def test_schema_and_dormant_default(self):
        conn = make_db()
        add_seed(conn, "e", "Elin", 12, 34, childhood_memory="warm kitchen", passions="music")
        row = conn.execute(
            "SELECT name, childhood_memory, passions, state, updated_tick FROM seeds WHERE id = 'e'"
        ).fetchone()
        self.assertEqual(row, ("Elin", "warm kitchen", "music", 0, 0))
        tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        self.assertTrue({"seeds", "archive"}.issubset(tables))


if __name__ == "__main__":
    unittest.main()
