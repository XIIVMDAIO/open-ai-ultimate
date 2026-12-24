# Open Ai Ultimate — the master remaster

_What we do, what we can do, and what we are —_
_held together without force, without confusion, and still moving._

This is the one place that gathers the whole open-source project: the method,
the software, the seed words, the exact tools, the limits, and the plans.
Version 1.0.0, 24 December 2026. Not affiliated with OpenAI, the Blender
Foundation, Epic Games or Apple. The software is not conscious and does not
claim to be.

## 1. What it is

Open Ai Ultimate is a seven-gate method, a small engine in two languages
(JavaScript and Python), and a one-file workbench. It runs with no packages.
It ships no model; when no model is connected, exact tools still give exact
answers, and tasks that need a model are held with one next step.

- One page, one request, seven gates, one answer, one next step.
- Exact when a named exact tool can do the work. Marked approximate when a
  model drafts. Facts are not verified.
- No accounts, no storage, no logs, no trackers.
- The server is for your own computer on `127.0.0.1`.

## 2. Start now

- **Workbench:** open `workbench/open-ai-ultimate-workbench.html` in a
  browser and click an example. No server, no model.
- **Command line (Node 22+):**

```sh
node js/cli.mjs --tool calculator "(1250 * 12) / 4"
node js/cli.mjs --tool datediff "2026-12-24 2027-01-01"
node js/cli.mjs --tool ratio "1920 1080"
node js/cli.mjs --tool length "12 km mi"
node js/cli.mjs --tool length "1 cubit digit"
node js/cli.mjs --tool measure "11 royal_cubit"
```

- **Python 3.11+:**

```sh
python3 python/purewhole/cli.py --tool measure "11 royal_cubit"
```

- **Light Blender hall (inside Blender 3.6+ or 4.x):**

```sh
blender --background --python blender/light_environment.py -- --output light-hall.blend
```

- **Tests:**

```sh
npm test
python3 -m unittest discover -s tests/python
```

- **Connect a local model:** set `PUREWHOLE_BASE_URL` and `PUREWHOLE_MODEL`
  (for example llama.cpp), then run `node js/server.mjs`. Details are in
  `README.md` and `spec/SPEC.md`.

## 3. The seven gates

| Gate | Name | What it does | Reason when held |
| --- | --- | --- | --- |
| 1 | Pure Awareness | Size, credential-shaped text, idle instance | `policy_boundary` |
| 2 | True Listening | Request readable and complete, material not empty | `incomplete_intent` |
| 3 | Careful Measure | Exact precision needs a named tool | `insufficient_evidence` |
| 4 | Seeing the Whole Field | Permission, injection, known tool name | `provenance_violation`, `adversarial_injection`, `missing_tool` |
| 5 | Giving of Form | Exact tool runs, or model drafts | `adapter_failure` |
| 6 | Composure | Draft has no key, leak, false claim or claimed feeling | `composure_check_failed` |
| 7 | Quiet Knowing | Releases the answer with its measure | never holds |

A held answer releases nothing, gives one next step, keeps nothing, and
returns cleanly to the person. If something fails or is blocked, it does not
force its way through. Like water, it names the block and returns to source.

## 4. Exact tools built today

All exact tools work in both engines and give identical output on 88 shared
behavior cases. Golden answers are written by the JavaScript engine and
matched by the Python engine.

| Tool | Task | Example | Answer |
| --- | --- | --- | --- |
| `calculator` | Plain arithmetic with `+ - * / %` and parentheses | `(1250 * 12) / 4` | `3750` |
| `datediff` | Two dates in `YYYY-MM-DD`; whole days from first to second | `2026-12-24 2027-01-01` | `8` |
| `ratio` | Two whole numbers; lowest terms `a:b` | `1920 1080` | `16:9` |
| `length` | Number and two units | `12 km mi` | `7.4564543068` |
| `length` (Egyptian) | Royal cubit, palm and digit | `1 cubit digit` | `28` |
| `length` (more units) | `common_cubit` = 457.2 mm; `ue5_cm` = 1 cm | `1 cubit ue5_cm` | `52.36` |
| `measure` | Cubits to meters, UE5 cm, golden split, master tier | `11 royal_cubit` | `11 royal_cubit = 5.7596 m; UE5 575.96 cm; split 3.5596 m + 2.2 m; expanded 9.3192 m; tier 11` |

- `length` units: `mm`, `cm`, `m`, `km`, `in`, `ft`, `yd`, `mi`, `digit`,
  `palm`, `cubit` (royal cubit 523.6 mm; 1 cubit = 7 palms = 28 digits),
  `common_cubit` (457.2 mm) and `ue5_cm` (1 cm). Results are rounded half-up
  to at most 10 decimals. Real ancient cubit rods vary.
- `measure` accepts an optional unit `royal_cubit` (default) or
  `common_cubit`. It uses phi = 1.618033988749895 and names a master tier
  only for whole 11, 22 or 33. Its values are exact arithmetic on the stated
  constants, not proof about ancient buildings.
- Blueprint v5 prints the royal cubit as 0.5240 m. That is 0.5236 m rounded
  to four decimals. Every tool here keeps 0.5236 m, so all agree.
- The blueprint v5 action table is in the opt-in Python module
  `python/purewhole/aio_core.py`: `aio_convert`, `aio_stream_tick`,
  `aio_asset_spec`, `aio_media_bridge`, `aio_emergency` and
  `aio_nomad_archive`. It is separate from the tool registry above and is not
  wired to the workbench. The app edition adds `vtuber` to `aio_asset_spec`
  and `vtuber` and `hangout` to `aio_media_bridge` (the earlier `coop` mode
  still works). It returns specifications and consent states only; no VTuber
  rig, call, microphone, camera or speech model runs.
- Bad input is held at gate 5 as `adapter_failure` with one clear reason and
  one next step.

## 5. The seed words and principles

The author's texts are quoted as written in `docs/THE_SEED.md`,
`docs/PHILOSOPHY.md`, `docs/aio-new-era-seed.md`,
`docs/aio-ultimate-mastered-blueprint-v5.md`,
`docs/aio-companion-creator-app-ultimate.md` and `docs/aio-ai-app-master.md`.
The plain meanings are in section 5 above. The one progress tracker is
`PROGRESS.md`.

| Word | Plain meaning |
| --- | --- |
| **Hu** | The clear word. One plain task; one honest answer. |
| **In Human** | Plain speech in people. The workbench shows plain text. |
| **Perspective** | Look through the whole before forming an answer. |
| **Ki** | The author's word for the living current of the stream. Its meaning is still open. |
| **Embodiment** | Giving form: two engines and one-file workbench. Software, not a life. |
| **Tu** | The author's word: separating chaos from creation. Gates sort before form. |
| **Sorting Chaos from Creation** | Order set apart from disorder, without forcing. |

- **1 and 0.** The author's lines: "software is 1 as self and 0 as flo" and
  "1 is source, and 0 is infinite potential". The person is the source; 0 is
  infinite potential, Flo, the open flow before form. This is poetry, not a
  claim that software has a self, is alive, or has unlimited power.
- **Water and return.** When blocked or unable, the stream returns to source.
  The engine does this with a held answer and one next step.
- **Adaptive and evolve.** Inheritance, not loss: history stays in Git, the
  changelog, the seed texts and golden answers. Old faults stay as teaching.
- **The motto.** _We are mastering our futures._ A practice, not a promise.

### The ten masteries and what is here

These titles come from the author's blueprint and New Era Seed texts. A
built item is a document or tool, not proof that software has a human
quality. The software is not conscious and claims no wisdom or feelings.

| Order | Mastery | State here |
| --- | --- | --- |
| 0 | The Mirror & Satellite Star (`^_^=`) | Author's marker and 1/0 lines kept in `docs/THE_SEED.md`; held answer and one next step. Poetry, not a claim of consciousness. |
| 1 | The Architect | Spec, two engines, one-file workbench, and a clean-room box hall in `blender/light_environment.py`. |
| 2 | The Observer | Gates 1 and 2 read the request; `aio_stream_tick` wakes only rows inside the radius. No camera or sensor. |
| 3 | The Listener | Gate 2 reads the request; `aio_media_bridge` needs `consented is True`. No microphone, camera or speech model. |
| 4 | The Weigher | Five exact tools and 88 shared cases; gate 3 holds unmeasured exact work. Royal cubit corrected to 0.5236 m. |
| 5 | The Balancer | Engine stores nothing and writes no log; unobserved rows stay dormant; tiers 11, 22, 33. Thermal cost not measured. |
| 6 | The Synchronous Composer | Plan only. `music` and `voice` modes return a consent state only; no melody, guitar, singing or voice synthesis. |
| 7 | The Artist | Clean-room Blender hall with plain materials, no image textures, linked bricks. Not opened in Blender here. No 2D canvas or UE5 export. |
| 8 | The Linguist | Plain English spec and docs; gate reason codes are English only. No translation tool. Unicode titles stay in the author's texts. |
| 9 | The Mathematician | Exact tools with phi = 1.618033988749895, cubits and tiers for whole 11, 22, 33. Exact arithmetic on stated constants. |
| 10 | The Wiseman / Wisewoman | A design aim in the author's texts, not a software feature. No claim of lived wisdom, warmth or presence. |

## 6. What is built, and what is still a plan

| Area | State |
| --- | --- |
| Seven gates, two engines, one-file workbench | **Built** |
| Exact tools: `calculator`, `datediff`, `ratio`, `length`, `measure` | **Built** |
| Blueprint v5 and app edition actions in `aio_core.py`: convert, stream tick, asset spec (`vtuber` added), media consent (`vtuber`, `hangout` added), emergency URI, archive row | **Built as opt-in Python reference**; no live host bridge, VTuber rig, call, microphone, camera, TTS model, dialer or GPS |
| Workbench with no server and no model; six examples | **Built** |
| Local model path through an OpenAI-style server | **Built**; tested with one small model |
| Giant page, Arabic and Chinese text, adaptive mobile layout | **Built**; desktop, phone width and large text checked in Chromium |
| Public repository, CI checks, release v1.0.0 with seven files | **Built** |
| Seed, foundation, blueprint and prompt texts | **Written** |
| Light Blender hall script (`blender/light_environment.py`): room from royal cubits and phi, plain materials, linked bricks with tier_11 gaps | **Built script**; planner tests pass; not opened in Blender here (Blender is not installed) |
| Blender and Unreal Engine live bridges, UE5 import folder, 2D canvas export | **Plan only** |
| Music, voice, TTS (Kokoro-82M or Piper), guitar partner, VTuber rig, two-way video hangout | **Plan only**; no microphone, camera or media session is active |
| Game scaffolding and co-op companion | **Plan only** |
| Archive log in the engine, accounts, rate limits | **Not built, by design**; SQLite lives only in opt-in `aio_core.py` |
| Emergency dialer and GPS handoff | **URI only in `aio_core.py`**; real dialer and GPS need phone hardware and permission |
| ToolJet and FreeBuild manifests, Blender and Unreal bridges, WebRTC and speech | **Plan only**; no accounts, live bridges or files here |

"Can do anything" is not true of any software. When a tool is missing, the
engine says so and describes what is needed. The seed's aims, such as
"non-hallucinating" and "100% original assets", are aims, not guarantees.

## 7. Safety, honest limits and licenses

- Exact tools are exact for what they compute. Model drafts are approximate
  and can be wrong. Gate patterns are English only; they miss paraphrases
  and can flag innocent text.
- No claim of consciousness, feelings, life, guaranteed results or perfect
  speed. No claim to have opened an outside program or sent anything.
- Permissions are recorded on material. Injection-like material is blocked
  or handled with a person.
- Code: Apache License 2.0 (`LICENSE`). Philosophy and seed texts: CC BY 4.0
  (`NOTICE`). The attached New Era Seed document names MIT; that note does
  not change the repository licenses until the author decides.
- The Blender script writes geometry only inside Blender. It was not opened in
  Blender here because Blender is not installed. It uses no image textures and
  no outside assets.
- The author's texts belong to the author, XIIVMDAIO.

## 8. Where everything lives

| Path | What it holds |
| --- | --- |
| `workbench/open-ai-ultimate-workbench.html` | The built single-file workbench |
| `js/engine.mjs`, `python/purewhole/engine.py` | The two engines |
| `spec/SPEC.md` | The full specification |
| `tests/shared/cases.json`, `tests/shared/golden.json` | 88 shared cases and golden answers |
| `docs/THE_SEED.md`, `docs/PHILOSOPHY.md`, `docs/aio-new-era-seed.md` | The author's texts, as written |
| `docs/aio-ultimate-mastered-blueprint-v5.md` | The author's attached v5 blueprint, kept as written |
| `docs/aio-companion-creator-app-ultimate.md`, `docs/aio-ai-app-master.md` | The author's app edition texts, kept as written |
| `PROGRESS.md` | The one progress tracker: lineage, mastery map, pruned files, corrections, next |
| `python/purewhole/aio_core.py` | Opt-in blueprint v5 reference actions (SQLite) |
| `blender/light_environment.py` | Light clean-room Blender hall builder |
| `CHANGELOG.md` | The history of every change |

Tests seen on 24 December 2026: JavaScript 112 passed of 112 (88 shared cases
plus 24 unit tests); Python 37 tests, 36 passed and 1 skipped (24 engine tests,
7 tests for `aio_core.py`, and 6 tests for the Blender hall planner; the
optional schema check is skipped because `jsonschema` is not installed here).

Motto: _We are mastering our futures._
