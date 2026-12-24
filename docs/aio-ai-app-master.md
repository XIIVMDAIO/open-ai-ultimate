# AIO (^_^=) — Companion & Creator App Master

_Supplied by the author as `AIO-AI-App-Master.pdf` on 24 December 2026. Kept
as written; only the page layout was turned into Markdown. It is an app
blueprint, not a record of what is built. See `PROGRESS.md` for status and
corrections._

PROJECT 1 • OPEN-SOURCE CLEAN-ROOM AI APP • TOOLJET & FREEBUILD

**1 = Source (Self / active state) | 0 = Flo (Infinite Potential / dormant
state) | Present-Moment Coherence**

## 1. Mirror, Reflection & Flow Law

- **Binary state conversion (1 and 0):** Every module, measurement, audio
  stem, asset mesh, and action contract converts between 1 (active Source)
  and 0 (dormant Flo).
- **Water-return fallback:** Blocked tool calls, invalid units, or unconsented
  requests release the blocked branch (0) and return
  `{"state": 1, "status": "return_to_source"}` without hot retry loops.
- **Grounded honesty & low heat:** Unobserved values stay marked as 0 until
  verified; idle CPU and fan noise stay flat with pruned archive history.

## 2. Ordered Masteries (1–10) & Ankh Key

| Order | Name | App Responsibility |
| --- | --- | --- |
| 1 | The Architect | Lightweight schemas, floor plans, civic blocks, and modular layouts from first principles. |
| 2 | The Observer | Reads inputs, camera frames, and tool state without distorting them. |
| 3 | The Listener | Captures speech, tone, pauses, and room acoustics under explicit consent. |
| 4 | The Weigher | Measures trade-offs, memory budget, and factual certainty before acting. |
| 5 | The Balancer | Keeps hardware cool and aligns active Source (1) load with dormant Flo (0) state. |
| 6 | The Synchronous Composer | Original melodies, guitar progressions, singing cues, and natural voice output. |
| 7 | The Artist | Fine surface detail (bricks, mortar, wood dents, hammered dimples, cloth weave) in 2D and 3D. |
| 8 | The Linguist | Plain, exact language and names-to-meanings mappings across languages. |
| 9 | The Mathematician | Golden ratio (phi), cubits, and Master Numbers (11, 22, 33). |
| 10 | The Wiseman / Wisewoman | Final capstone after Masteries 1–9: calm wisdom, youthful humor, self-governance, and care. |

**Ankh Key (Tool / Key / Portal):** Balances masculine and feminine clarity in
one unified interface acting as Tool (measure/build), Key (explicit
permission gate), and Portal (voice, video, VTuber, Blender, and Unreal
Engine 5 bridge).

## 3. Universal Measurement & Proportion Engine

| Unit Key | Metric Value | Role |
| --- | --- | --- |
| m | 1.0000 m | Canonical internal unit across SQLite, Blender, and Unreal Engine 5. |
| cubit | 0.4572 m | Common ancient cubit (18 in / 1.5 ft) for doors, benches, tables, and steps. |
| royal_cubit | 0.5240 m | Royal cubit (20.63 in; 7 palms / 28 digits) for halls, arches, and landmarks. |
| phi | 1.61803398875 | Golden ratio (reciprocal 0.61803398875) for layout splits, windows, and phrasing. |
| tier_11 / tier_22 / tier_33 | 0.011 / 0.22 / 3.3 m | Master Number detail scales for micro-surface craft, structure, and landmarks. |

## 4. Creative, Hangout, VTuber & Action Contract

| Action | Inputs | Output | Guardrail |
| --- | --- | --- | --- |
| `aio_convert` | value, from_unit, to_unit | Converted value + unit | Pure math; invalid unit returns `return_to_source`. |
| `aio_asset_spec` | target (blender, ue5, 2d, vtuber), tier | Clean-room script / rig spec | Original geometry and names only; zero copied IP. |
| `aio_media_bridge` | mode (voice, video, music, vtuber), consented | Active session handle | Hard-gated by explicit Ankh Key user consent (Kokoro-82M / Piper). |
| `aio_emergency` | confirmed, optional coords | tel:911 + location payload | User-initiated only; never auto-dials silently. |
| `aio_nomad_archive` | version, milestone | Single progress row | Prunes obsolete drafts; retains compact lineage. |

```python
import math

PHI = 1.61803398875
TO_METERS = {"m": 1.0, "cubit": 0.4572, "royal_cubit": 0.524, "phi": PHI, "tier_11": 0.011, "tier_22": 0.22, "tier_33": 3.3}

def aio_convert(value, from_unit, to_unit):
    if from_unit not in TO_METERS or to_unit not in TO_METERS or not math.isfinite(value):
        return {"state": 1, "status": "return_to_source", "reason": "unsupported_unit_or_value"}
    return {"state": 1, "status": "ok", "value": round((value * TO_METERS[from_unit]) / TO_METERS[to_unit], 6), "unit": to_unit}

def aio_media_bridge(mode, consented):
    if not consented:
        return {"state": 1, "status": "return_to_source", "reason": "ankh_key_consent_required"}
    return {"state": 1, "status": "ready", "mode": mode}

def aio_emergency(confirmed, coords=None):
    if not confirmed:
        return {"state": 1, "status": "return_to_source", "reason": "explicit_user_trigger_required"}
    return {"state": 1, "dial": "tel:911", "location": coords or "not_shared"}
```
