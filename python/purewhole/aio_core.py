# Open Ai Ultimate — AIO reference core (blueprint v5 actions).
# Standard library only. This module is opt-in: pass your own SQLite
# connection. The seven-gate engine itself stores nothing and writes no log.
# SPDX-License-Identifier: Apache-2.0
"""Reference actions from the AIO Mastered Blueprint v5.0.

The functions here are a small local reference, not a live world or a host
bridge. They open no outside program, start no media session, dial no number
and read no location. `aio_emergency` returns a URI only.

Units for aio_convert follow the blueprint names: m, cubit (0.4572 m common
cubit), royal_cubit, phi, tier_11, tier_22, tier_33. The royal cubit is kept
at the modern standard 0.5236 m (523.6 mm), the same value as the length and
measure tools; the blueprint's 0.5240 m is that value rounded to four
decimals. common_cubit is accepted as an alias for cubit.
"""

import math

PHI = 1.61803398875
TO_METERS = {
    "m": 1.0,
    "cubit": 0.4572,
    "common_cubit": 0.4572,
    "royal_cubit": 0.5236,
    "phi": PHI,
    "tier_11": 0.011,
    "tier_22": 0.22,
    "tier_33": 3.3,
}
ASSET_TARGETS = ("blender", "ue5", "2d", "vtuber")
ASSET_TIERS = (11, 22, 33)
MEDIA_MODES = ("voice", "video", "vtuber", "music", "hangout", "coop")
VTUBER_MATERIALS = {
    11: ["avatar", "expressions", "lip_sync"],
    22: ["outfit", "rig", "props"],
    33: ["stage", "backdrop", "landmark"],
}

SCHEMA = """
CREATE TABLE IF NOT EXISTS seeds (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    meaning TEXT NOT NULL DEFAULT '',
    zone TEXT NOT NULL DEFAULT '',
    x REAL NOT NULL,
    y REAL NOT NULL,
    childhood_memory TEXT NOT NULL DEFAULT '',
    passions TEXT NOT NULL DEFAULT '',
    dreams TEXT NOT NULL DEFAULT '',
    hopes TEXT NOT NULL DEFAULT '',
    fears TEXT NOT NULL DEFAULT '',
    loves TEXT NOT NULL DEFAULT '',
    lovers TEXT NOT NULL DEFAULT '',
    hatred TEXT NOT NULL DEFAULT '',
    deceit TEXT NOT NULL DEFAULT '',
    schedule_anchor TEXT NOT NULL DEFAULT '',
    activity TEXT NOT NULL DEFAULT '',
    state INTEGER NOT NULL DEFAULT 0,
    updated_tick INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS archive (
    slot INTEGER PRIMARY KEY CHECK (slot = 1),
    version TEXT NOT NULL,
    milestone TEXT NOT NULL,
    updated_tick INTEGER NOT NULL DEFAULT 0
);
"""


def return_to_source(reason):
    """The water-return shape: one structured Source object, no retry."""
    return {"state": 1, "status": "return_to_source", "reason": reason}


def init_db(conn):
    """Create the seeds and archive tables in the connection you pass."""
    conn.executescript(SCHEMA)
    conn.commit()
    return {"state": 1, "status": "ok"}


def aio_convert(value, from_unit, to_unit):
    """Convert a finite number between the blueprint's measurement units."""
    if (
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
        or from_unit not in TO_METERS
        or to_unit not in TO_METERS
    ):
        return return_to_source("unsupported_unit_or_value")
    meters = value * TO_METERS[from_unit]
    return {
        "state": 1,
        "status": "ok",
        "value": round(meters / TO_METERS[to_unit], 6),
        "unit": to_unit,
    }


def aio_stream_tick(conn, obs_x, obs_y, radius, world_tick):
    """Wake seeds inside the radius (1) and keep the rest dormant (0)."""
    rows = conn.execute(
        "SELECT id, name, meaning, zone, x, y, activity FROM seeds ORDER BY id"
    ).fetchall()
    active = []
    dormant = 0
    for npc_id, name, meaning, zone, x, y, activity in rows:
        dist = math.hypot(x - obs_x, y - obs_y)
        new_state = 1 if dist <= radius else 0
        conn.execute(
            "UPDATE seeds SET state = ?, updated_tick = ? WHERE id = ?",
            (new_state, world_tick, npc_id),
        )
        if new_state == 1:
            tier = 11 if dist <= 8.0 else (22 if dist <= 22.0 else 33)
            active.append(
                {
                    "id": npc_id,
                    "name": name,
                    "meaning": meaning,
                    "zone": zone,
                    "distance_m": round(dist, 3),
                    "activity": activity,
                    "detail_tier": tier,
                }
            )
        else:
            dormant += 1
    conn.commit()
    return {
        "state": 1,
        "active_count": len(active),
        "dormant_count": dormant,
        "active": active,
    }


def aio_asset_spec(target, tier):
    """Return a clean-room specification. Writes no files, opens no program."""
    if target not in ASSET_TARGETS or tier not in ASSET_TIERS:
        return return_to_source("unsupported_target_or_tier")
    if target == "vtuber":
        materials = VTUBER_MATERIALS[tier]
    else:
        materials = {
            11: ["brick", "mortar", "wood", "cloth"],
            22: ["beam", "hearth", "shutter", "furniture"],
            33: ["tower", "plaza", "horizon_ridge"],
        }[tier]
    return {
        "state": 1,
        "status": "clean_room_spec",
        "target": target,
        "tier": tier,
        "original_geometry": True,
        "materials": materials,
        "note": "Specification only. Writes no files and opens no program.",
    }


def aio_media_bridge(mode, consented):
    """Return ready only on explicit consent. Starts no media session.

    App edition modes: voice, video, vtuber, music, hangout. The earlier
    blueprint's coop mode is also accepted.
    """
    if consented is not True:
        return return_to_source("ankh_key_consent_required")
    if mode not in MEDIA_MODES:
        return return_to_source("unsupported_mode")
    return {
        "state": 1,
        "status": "ready",
        "mode": mode,
        "note": "Consent recorded. This function starts no live session.",
    }


def aio_emergency(confirmed, coords=None):
    """Return a tel:911 URI only on explicit confirmation. No dial, no GPS."""
    if confirmed is not True:
        return return_to_source("explicit_user_trigger_required")
    location = "not_shared" if coords is None else coords
    return {
        "state": 1,
        "dial": "tel:911",
        "location": location,
        "note": "URI only. This function does not dial or read location.",
    }


def aio_nomad_archive(conn, version, milestone, world_tick=0):
    """Keep one compact tracker row in the archive table."""
    if not isinstance(version, str) or not version.strip():
        return return_to_source("missing_version")
    if not isinstance(milestone, str) or not milestone.strip():
        return return_to_source("missing_milestone")
    conn.execute(
        "INSERT INTO archive (slot, version, milestone, updated_tick) VALUES (1, ?, ?, ?) "
        "ON CONFLICT(slot) DO UPDATE SET version = excluded.version, "
        "milestone = excluded.milestone, updated_tick = excluded.updated_tick",
        (version.strip(), milestone.strip(), world_tick),
    )
    conn.commit()
    return {
        "state": 1,
        "status": "stored",
        "row": {
            "version": version.strip(),
            "milestone": milestone.strip(),
            "updated_tick": world_tick,
        },
    }
