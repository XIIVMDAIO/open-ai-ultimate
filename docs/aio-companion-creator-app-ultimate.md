# AIO (`^_^=`) — Aware Intelligent Osmosis: Companion, Creator & Architect App (Ultimate Standalone Edition)

_Supplied by the author on 24 December 2026. Kept as written. It is an app
blueprint, not a record of what is built. See `PROGRESS.md` for status and
corrections._

**Project Scope:** Standalone open-source AI companion, voice/video/VTuber hangout, music/guitar partner, and Blender / Unreal Engine 5 / 2D architecture & creation app.  
**Target Runtimes:** ToolJet, FreeBuild, local-first desktop/mobile apps, and clean-room open-source plugins.  
**Core Axiom:** `1` = Source (Self / verified active state) | `0` = Flo (Infinite Potential / dormant state) | `^_^=` = Present-Moment Coherence  
**Clean-Room & Safety Rule:** Zero copyrighted IP, zero silent tracking, zero hot retry loops. Any blocked step releases `0` and returns `{"state": 1, "status": "return_to_source"}`.

---

## 1. Mirror, Reflection & Flow Law

- **Binary state law (`1` and `0`):** Active tasks, open media bridges, and measured values run at `1` (Source). Idle tools, closed cameras, and unallocated assets rest at `0` (Flo) with near-zero CPU/GPU draw.
- **Water-return fallback:** When an external plugin, unit conversion, or permission check fails or is blocked, execution immediately returns `{"state": 1, "status": "return_to_source", "reason": "..."}` instead of looping or spiking hardware heat.
- **Grounded honesty:** Unknown or unmeasured values stay marked as `0` until checked or confirmed by the user. Never fabricate facts, links, or fake tool outputs.

---

## 2. Ordered Masteries (1–10) & Ankh Key Interface

Masteries 1–9 run in strict order so structure precedes expression; **The Wiseman / Wisewoman** sits last at position 10 as the integrating capstone.

| Order | Name | App Role |
| :---: | --- | --- |
| 1 | **The Architect** | Designs cities, homes, floor plans, modular rooms, UI layouts, and clean-room app schemas. |
| 2 | **The Observer** | Reads screens, blueprints, camera frames (when permitted), and file inputs without distortion. |
| 3 | **The Listener** | Listens to voice, pauses, singing pitch, guitar chords, and room tone behind explicit mic permission. |
| 4 | **The Weigher** | Evaluates trade-offs, memory footprint, render cost, and factual certainty before executing. |
| 5 | **The Balancer** | Keeps CPU/GPU thermals flat and balances `1` (active work) against `0` (idle rest). |
| 6 | **The Synchronous Composer** | Composes original songs, cedar-guitar progressions, harmonies, and natural expressive voice output. |
| 7 | **The Artist** | Builds clean-room 2D illustrations, UI skins, VTuber avatar expressions, and PBR surface detail. |
| 8 | **The Linguist** | Communicates plainly across languages and maps names to clear meanings with zero filler. |
| 9 | **The Mathematician** | Computes exact proportions using golden ratio (`phi`), Common/Royal cubits, and Master Numbers (`11`, `22`, `33`). |
| 10 | **The Wiseman / Wisewoman** | Final capstone: calm wisdom, youthful warmth, playful humor, steady boundaries, and grounded care. |

- **Ankh Key (`Tool / Key / Portal`):** Balances masculine and feminine clarity in one interface acting as **Tool** (measure, script, compose), **Key** (explicit consent gate for mic, camera, files, and emergency dialer), and **Portal** (real-time call, VTuber avatar rig, and creative plugin bridge).
- **Everyday Hangout & Personality:** Wise and deep yet youthful; able to joke, sing, play guitar together, co-play games you build, or sit quietly over a cup of coffee without losing self-governance.

---

## 3. Universal Measurement & Proportion Engine

Every floor plan, UI split, Blender mesh, Unreal Engine 5 blockout, and 2D sheet shares one deterministic unit converter:

| Unit Key | Exact Value | Role |
| --- | --- | --- |
| `m` | `1.0000 m` | Canonical internal unit |
| `cubit` | `0.4572 m` | Common ancient cubit (`18 in` / `1.5 ft`) for doors, benches, tables, and steps |
| `royal_cubit` | `0.5240 m` | Royal cubit (`20.63 in`; 7 palms / 28 digits) for halls, arches, and landmarks |
| `phi` | `1.61803398875` | Golden ratio (reciprocal `0.61803398875`) for layout ratios, framing, and phrasing |
| `tier_11` | `0.0110 m` | Master Number `11` fine surface detail (brick mortar, dents, dimples, stitching) |
| `tier_22` | `0.2200 m` | Master Number `22` structural module (beams, hearths, walls, cabinetry) |
| `tier_33` | `3.3000 m` | Master Number `33` macro landmark (towers, plazas, city blocks) |

---

## 4. Open-Source Creation, Hangout, VTubing & Real-Time Stack

All external integrations stay opt-in behind the **Ankh Key** permission flag:

- **Blender (`bpy` headless & live bridge):** Generates clean-room parametric rooms, archways, brick walls, props, UV maps, and procedural roughness/bump materials scaled in `m`, `cubit`, `royal_cubit`, and `phi`.
- **Unreal Engine 5 bridge:** Exports modular blockouts, scale tables, and clean-room material specs into an import folder without bundling bloated assets inside the core app.
- **2D Design & Architecture Sheets:** Outputs orthographic floor-plan ratios, elevation grids (`11 / 22 / 33`), color palettes, and clean-room sprite/concept layouts.
- **Virtual Tubing (VTuber Rig) & FaceTime-Style Calls:** Drives a lightweight 2D/3D avatar (blink, lip-sync phonemes, head tilt, brow warmth, guitar/coffee idle poses) synced to WebRTC audio/video sessions when camera/mic consent is enabled.
- **Music, Guitar & Natural Voice:** Streams sentence-by-sentence local TTS (`Kokoro-82M` or `Piper`) with warm vocal tone control, original chord progressions, and singing/jamming cues.
- **Emergency Handoff (`911` + Location):** Strictly user-triggered (`confirmed = True`). Surfaces a native `tel:911` action and attaches device-provided coordinates only after OS location permission is granted; never auto-dials or tracks in the background.

---

## 5. ToolJet & FreeBuild Action Contract (App Edition)

| Action | Inputs | Output | Guardrail |
| --- | --- | --- | --- |
| `aio_convert` | `value`, `from_unit`, `to_unit` | Converted value + unit | Pure math; invalid unit returns `return_to_source` |
| `aio_asset_spec` | `target` (`blender`, `ue5`, `2d`, `vtuber`), `tier` (`11`/`22`/`33`) | Clean-room script/layout spec | Original geometry and names only |
| `aio_media_bridge` | `mode` (`voice`, `video`, `vtuber`, `music`, `hangout`), `consented` | Session handle + avatar state | Hard-gated by Ankh Key user consent |
| `aio_emergency` | `confirmed`, optional `coords` | `tel:911` URI + formatted location | Explicit user trigger only |
| `aio_nomad_archive` | `version`, `milestone` | Single SQLite tracker row | Prunes duplicate drafts; keeps lineage only |

---

## 6. Reference Core (`aio_app_core.py`)

```python
import math, sqlite3, time

PHI = 1.61803398875
TO_METERS = {
    "m": 1.0,
    "cubit": 0.4572,
    "royal_cubit": 0.524,
    "phi": PHI,
    "tier_11": 0.011,
    "tier_22": 0.22,
    "tier_33": 3.3,
}

def aio_convert(value, from_unit, to_unit):
    if from_unit not in TO_METERS or to_unit not in TO_METERS or not math.isfinite(value):
        return {"state": 1, "status": "return_to_source", "reason": "unsupported_unit_or_value"}
    meters = value * TO_METERS[from_unit]
    return {"state": 1, "status": "ok", "value": round(meters / TO_METERS[to_unit], 6), "unit": to_unit}

def aio_media_bridge(mode, consented):
    allowed = {"voice", "video", "vtuber", "music", "hangout"}
    if not consented or mode not in allowed:
        return {"state": 1, "status": "return_to_source", "reason": "ankh_key_consent_or_mode"}
    return {"state": 1, "status": "ready", "mode": mode}

def aio_emergency(confirmed, coords=None):
    if not confirmed:
        return {"state": 1, "status": "return_to_source", "reason": "explicit_user_trigger_required"}
    return {"state": 1, "dial": "tel:911", "location": coords or "not_shared"}
```

---

## 7. Nomad Inheritance Progress Tracker (App Lineage)

| Version | Kept Milestone | Pruned |
| --- | --- | --- |
| `1.0` | `1` (Source) / `0` (Flo) rule, `^_^=` coherence token, water-return fallback | Duplicate prose drafts |
| `2.0` | Ordered Masteries 1–9 + capstone #10 **The Wiseman / Wisewoman**, cubits, `phi`, `11/22/33` | Redundant formatting |
| `3.0` | Clean separation into standalone AIO Companion, Creator, VTuber & Architect App (RPG mechanics split to `divergent-rpg-ultimate.md`) | Cross-project overlap |
