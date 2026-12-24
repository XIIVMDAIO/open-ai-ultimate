# Progress Tracker — Nomad Inheritance

One place to see what is built, what was pruned, what was corrected, and what
comes next. History stays in Git and `CHANGELOG.md`; this page keeps the
lineage short and clear.

Version 1.0.0, blueprint v5.0 adopted 24 December 2026. The software is not
conscious and claims no perfection. Every status below is what was seen in
this repository.

## 1. Blueprint v5 lineage (pruned)

| Version | Retained mastery | Pruned bloat |
| --- | --- | --- |
| 1.0 | 1 = Source (Self), 0 = Flo (Infinite Potential), the `^_^=` marker, water-return fallback (`return_to_source`). | Duplicate draft prose. |
| 2.0 | Masteries 1–9 in order with The Wiseman / Wisewoman at 10; cubits, phi, Master Numbers 11, 22, 33. | Redundant formatting variants. |
| 3.0 | Pure-stream on/off-screen living-world rules and the ToolJet / FreeBuild action contract. | Pre-stream template blocks. |
| 4.0 | Runnable Python + SQLite reference core; the blueprint reports all its checks passed in 1.859 ms. That timing was not remeasured here. | Unverified prose-only claims. |
| 5.0 | One unified blueprint: `docs/aio-ultimate-mastered-blueprint-v5.md`, with this tracker. | Scattered multi-file overlap. |

### Mastery map: all ten masteries and what is here

The mastery titles come from the author's blueprint and New Era Seed texts. A
built item below is a document or a tool, not proof that software has a human
quality. The software is not conscious and claims no wisdom or feelings.

| Order | Mastery | What this repository has today |
| --- | --- | --- |
| 0 | The Mirror & Satellite Star (`^_^=`) | The author's marker and 1/0 lines are kept in `docs/THE_SEED.md`. A blocked request returns a held answer and one next step. Poetry only; no claim of consciousness. |
| 1 | The Architect | The specification, two small engines and the one-file workbench. The clean-room Blender hall builds a shell, three beams, a table and a bench from boxes. |
| 2 | The Observer | Gates 1 and 2 read the request as given. `aio_stream_tick` wakes only rows inside the observer radius. No camera, sensor or telemetry reader exists. |
| 3 | The Listener | Gate 2 reads the request; gate 4 checks permission. `aio_media_bridge` returns `ready` only when `consented is True`. No microphone, camera or speech model runs. |
| 4 | The Weigher | Five exact tools in both engines (`calculator`, `datediff`, `ratio`, `length`, `measure`) with 88 shared cases. Gate 3 holds unmeasured exact work. The royal cubit is corrected to 0.5236 m. |
| 5 | The Balancer | The engine stores nothing and writes no log. `aio_stream_tick` keeps unobserved rows dormant, and plans use tiers 11, 22 and 33. Thermal cost was not measured here. |
| 6 | The Synchronous Composer | Plan only. The `music` and `voice` modes of `aio_media_bridge` return a consent state only. There is no melody, guitar, singing or voice synthesis. |
| 7 | The Artist | `blender/light_environment.py` builds a clean-room hall with plain-color materials, no image textures and linked bricks. It was not opened in Blender here. No 2D canvas or UE5 export exists. |
| 8 | The Linguist | The specification, README and tracker use plain English. Gate reason codes are English only; the engine is not a translation tool. Unicode mastery titles are kept in the author's texts. |
| 9 | The Mathematician | Exact tools for arithmetic, whole days, ratios, lengths and cubits. `measure` uses phi = 1.618033988749895 and names a master tier only for whole 11, 22 or 33. All values are exact arithmetic on stated constants. |
| 10 | The Wiseman / Wisewoman | A design aim in the author's texts, not a software feature. The project does not claim that its software has lived wisdom, warmth or presence. |

## 2. What changed on 24 December 2026 to keep it light

Added:
- `docs/aio-ultimate-mastered-blueprint-v5.md` — the author's attached v5
  PDF, kept as written.
- `docs/aio-companion-creator-app-ultimate.md` and `docs/aio-ai-app-master.md`
  — the author's two app edition texts, kept as written. They add the
  companion, creator, VTuber and hangout scope, and the `vtuber` and `hangout`
  actions.
- `PROGRESS.md` — this tracker.
- `python/purewhole/aio_core.py` — the blueprint's six actions as a small,
  opt-in Python module with SQLite. It is not wired into the seven-gate
  engine or the workbench.
- `tests/python/test_aio_core.py` — checks for that module.
- `blender/light_environment.py` — a small clean-room Blender hall builder
  with plain materials and linked bricks, and `tests/python/test_light_environment.py`
  for its 6 planner tests.
- The mastery map in this tracker and `MASTER.md` section 5, so every mastery
  in the author's texts has one stated place and one honest state.

Pruned (old overlapping files; their full text stays in Git history and in
the commit list):
- `blueprints/DEPLOYMENT.md`
- `blueprints/IN_PRACTICE.md`
- `blueprints/NEW_ERA_SEED.md`
- `blueprints/PRODUCTION.md`
- `prompts/NEW-ERA-SEED.md`
- `prompts/BUILDER-PROMPT.md`, `prompts/PROMPT-FOR-ANY-AI.md`
- `docs/FOUNDATION.md` (its seven plain meanings are in `MASTER.md` section 5)
- `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md` (standard notes,
  not needed for this small project)

Local duplicate downloads, screenshots and caches were removed from the
working folder; the release files on GitHub are the one copy to download.

Kept on purpose: the author's texts (`docs/THE_SEED.md`, `docs/PHILOSOPHY.md`,
`docs/aio-new-era-seed.md`, the v5 blueprint and the two app texts),
`README.md`, `MASTER.md`, `spec/SPEC.md`, the two engines, the workbench, the
tests, `LICENSE`, `NOTICE`, `CHANGELOG.md` and `AGENTS.md`.

## 3. Milestones (for lineage)

| Commit | Milestone |
| --- | --- |
| `f6f1b26` | First import of project files. |
| `ea7496d` | Open Ai Ultimate v1.0.0: seven-gate engine, workbench, docs, tests. |
| `9d80339` | Seed-in-practice blueprint; model notes corrected. |
| `d28d832` | `datediff` tool, CI workflow, first guide. |
| `541a47a` | `measure` exact tool; `common_cubit` and `ue5_cm` units. |
| `c01283c` | One-time workflow removed after the tool release. |
| `edf79d3` | `MASTER.md` added; release rebuilt. |
| `1e95351` | One-time master workflow removed; checks and Pages passed. |
| `966d5b7` | Master posted as the GitHub profile README. |
| `aa013c3` | Blueprint v5 added, old blueprints pruned, tracker and reference core added. |
| `7b5ab1e` | App edition texts added; reference core adds `vtuber` target and `vtuber`, `hangout` modes. |
| `6283774` | Old prompts and boilerplate notes removed; 37 files in the repository. |
| `6ddbc52` | Lightweight Blender hall builder and 6 planner tests added. |
| mastery update | Mastery map for all ten masteries added to `PROGRESS.md` and `MASTER.md`; release and profile refreshed. |

## 4. Built and checked today

| Part | State | Where |
| --- | --- | --- |
| Seven-gate method, two engines, one-file workbench | Built; 88 shared cases match | `js/engine.mjs`, `python/purewhole/engine.py`, `workbench/` |
| Exact tools: `calculator`, `datediff`, `ratio`, `length`, `measure` | Built | Both engines, workbench menu |
| Local model path (OpenAI-style server) | Built; tested with one small local model | `js/server.mjs`, `js/model.mjs` |
| Reference core actions: `aio_convert`, `aio_stream_tick`, `aio_asset_spec`, `aio_media_bridge`, `aio_emergency`, `aio_nomad_archive` | Built as a local Python reference module | `python/purewhole/aio_core.py` |
| Public repository, CI checks, release v1.0.0 | Built | GitHub |
| Lightweight Blender hall builder | Script built; 6 planner tests pass; not opened in Blender here (not installed) | `blender/light_environment.py` |
| Author texts: seed, philosophy, v5 blueprint, app edition | Written | `docs/` |
| Master page and this tracker | Written | `MASTER.md`, `PROGRESS.md` |

## 5. Blueprint v5 actions: what the reference module does

`python/purewhole/aio_core.py` uses only the Python standard library
(`sqlite3`, `math`). You pass the SQLite connection; the seven-gate engine
still stores nothing.

- `aio_convert(value, from_unit, to_unit)` — pure conversion on the blueprint
  table. Bad value or unit returns `return_to_source`.
- `aio_stream_tick(conn, obs_x, obs_y, radius, world_tick)` — wakes only rows
  inside the radius (state 1), leaves the rest dormant (state 0), and returns
  active actors with a detail tier: 11 (<= 8 m), 22 (<= 22 m), 33 (> 22 m).
- `aio_asset_spec(target, tier)` — returns a clean-room material and script
  specification for `blender`, `ue5`, `2d` or `vtuber` and tier `11`, `22` or
  `33`. It writes no files and opens no program.
- `aio_media_bridge(mode, consented)` — returns `ready` for `voice`, `video`,
  `vtuber`, `music`, `hangout` or the earlier `coop` only when
  `consented is True`; it starts no live media session and no microphone or
  camera.
- `aio_emergency(confirmed, coords=None)` — returns the `tel:911` URI and the
  given location, or `not_shared`. It never dials and never reads location.
  It is user-triggered only.
- `aio_nomad_archive(conn, version, milestone, world_tick=0)` — keeps one
  tracker row in the `archive` table.

ToolJet, FreeBuild, Blender, Unreal Engine 5, WebRTC, the VTuber rig, Kokoro-82M
or Piper speech, guitar and music playback, games and the operating-system
dialer are **not connected**. The module is a local reference only. Those
links need outside programs, accounts, consent or hardware. The app text
splits RPG mechanics to `divergent-rpg-ultimate.md`; that file was not
supplied and no RPG mechanics are added here.

## 6. What is right (corrections and decisions)

- **Royal cubit:** the blueprint table says `0.5240 m` (20.63 in) and its
  reference code uses `0.524`. The modern standard used by the existing
  `length` and `measure` tools is `0.5236 m` (523.6 mm; 28 digits of 18.7 mm,
  7 palms). `0.5240` is that value rounded to four decimals. This repository
  keeps `0.5236 m` everywhere, including `aio_core.aio_convert`, so all tools
  agree. For example, `aio_convert(10, "royal_cubit", "m")` returns `5.236`,
  not `5.24`.
- **Cubit names:** in the blueprint, `cubit` is the common cubit (`0.4572 m`).
  In the existing `length` and `measure` tools, `cubit` is the royal cubit and
  `common_cubit` is `0.4572 m`. `aio_convert` follows the blueprint names
  (`cubit` = `0.4572 m`) and also accepts `common_cubit` as an alias.
  `royal_cubit` is `0.5236 m` in every tool.
- **Timing:** the 1.859 ms figure is the blueprint's own report for its
  reference core. It was not remeasured here and is not claimed.
- **SQLite storage:** only `aio_core.py` uses SQLite, and only when you call
  it with your own connection. The seven-gate engine still stores nothing
  and writes no log.
- **Grounded honesty:** goals such as "100% original assets", "no
  hallucination" and "can do anything" are aims, not guarantees. The software
  is not conscious and has no feelings.
- **Blender environment:** `blender/light_environment.py` uses the corrected
  royal cubit (0.5236 m), common cubit, phi (depth = width / phi), tier_11
  brick gaps (0.011 m) and tier_22 beams (0.22 m). It builds one box-based
  hall, one table, one bench, three beams and 40 linked bricks by default
  (capped at 48). Blender is not installed here, so only the planner tests and
  syntax ran; the 3D builder was not opened in Blender.
- **App edition values:** both app texts repeat `royal_cubit` as `0.5240 m`
  and `cubit` as `0.4572 m`; the same correction applies: every tool here
  uses `royal_cubit` = `0.5236 m` and `aio_core.aio_convert` accepts
  `common_cubit` as an alias for `cubit`. Their emergency rule matches this
  module: a URI and given coordinates only, after explicit confirmation and
  permission; nothing dials or tracks on its own.
- **Licenses:** code stays Apache-2.0; the author's philosophy and seed texts
  stay CC BY 4.0. The earlier seed document mentions MIT; that note does not
  change the repository licenses without the author's clear decision.

## 7. Next steps (only when wanted and allowed)

1. Test the reference core against a real SQLite file and report real timings.
2. Open `blender/light_environment.py` in real Blender 3.6+ or 4.x to check
   the hall visually. Then add other opt-in local bridges only when the outside
   program, consent and hardware exist: Unreal Engine 5 import folder, WebRTC
   voice and video, local speech.
3. Add ToolJet or FreeBuild manifests once an account and destination exist.
4. Keep this page as the only progress tracker. Put new facts in one place and
   remove the older copy.
