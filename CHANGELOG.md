# Changelog

All notable changes to Open Ai Ultimate are recorded here.
The project follows Semantic Versioning: MAJOR.MINOR.PATCH.

## [Unreleased] — 2026-12-24

### Added

- **Mastery map for the whole project:** `PROGRESS.md` now lists all ten
  masteries from the author's blueprint and New Era Seed texts, with the
  honest state of each in this repository, and its milestone table uses real
  commit hashes for the app, trim and Blender updates. `MASTER.md` section 5
  has the same map in short form. The titles are design words from the
  author's texts; no claim is made that the software has wisdom, feelings or
  consciousness. `README.md` and the GitHub profile README were updated.
  Release v1.0.0 files were rebuilt from the whole repository on
  24 December 2026.
- **Lightweight Blender hall:** added `blender/light_environment.py` with 6
  planner tests in `tests/python/test_light_environment.py`. It builds one
  clean-room box hall from royal cubits and phi (depth = width / phi), a table
  and bench from common cubits, three tier_22 beams (0.22 m), and 40 linked
  bricks with tier_11 gaps (0.011 m), capped at 48. Materials are plain colors;
  no image textures or outside assets. The plan is `none`, `structure` or
  `full`. Blender is not installed here, so the 3D builder was only
  syntax-checked and not opened in Blender. Python tests are now 37 (were 31);
  JavaScript stays at 112. `README.md`, `MASTER.md` and `PROGRESS.md` were
  updated. Release v1.0.0 files were rebuilt from the whole repository on
  24 December 2026.
- **Documents trimmed:** removed `prompts/BUILDER-PROMPT.md`,
  `prompts/PROMPT-FOR-ANY-AI.md`, `docs/FOUNDATION.md`, `CONTRIBUTING.md`,
  `CODE_OF_CONDUCT.md` and `SECURITY.md`. Their text stays in Git history.
  The seven seed meanings are now only in `MASTER.md` section 5. `README.md`,
  `MASTER.md`, `PROGRESS.md`, `docs/THE_SEED.md`, `docs/PHILOSOPHY.md` and
  `CHANGELOG.md` were updated. The repository now has 37 files. Local
  duplicate downloads, screenshots and caches were removed from the working
  folder. Release v1.0.0 files were rebuilt from the whole repository on
  24 December 2026.
- **App edition texts checked and added:** the author's two app texts,
  `aio-companion-creator-app-ultimate.md` and `AIO-AI-App-Master.pdf`, are
  kept as written in `docs/aio-companion-creator-app-ultimate.md` and
  `docs/aio-ai-app-master.md`. `python/purewhole/aio_core.py` now accepts the
  `vtuber` asset target and the `vtuber` and `hangout` media modes (the
  earlier `coop` mode still works). The 7 reference-core tests cover the new
  target and modes; Python stays at 31 tests and JavaScript at 112. No live
  VTuber rig, call, microphone, camera, speech model or dialer is connected.
  The royal cubit stays 0.5236 m; the app texts repeat 0.5240 m, which is that
  value rounded. `PROGRESS.md`, `README.md`, `MASTER.md`, `docs/THE_SEED.md`
  and `NOTICE` were updated. Release v1.0.0 files were rebuilt from the whole
  repository on 24 December 2026.
- **Blueprint v5 update, cleanup and tracker:** the author's attached
  `aio-ultimate-mastered-blueprint-v5.pdf` is kept as written in
  `docs/aio-ultimate-mastered-blueprint-v5.md`. `PROGRESS.md` is now the one
  progress tracker: the v1.0–v5.0 lineage, pruned files, milestones,
  corrections and next steps. The blueprint's six actions are in the opt-in
  Python module `python/purewhole/aio_core.py` with 7 tests in
  `tests/python/test_aio_core.py`; the seven-gate engine is unchanged and
  still stores nothing. Old overlapping docs were pruned:
  `blueprints/DEPLOYMENT.md`, `blueprints/IN_PRACTICE.md`,
  `blueprints/NEW_ERA_SEED.md`, `blueprints/PRODUCTION.md` and
  `prompts/NEW-ERA-SEED.md`; they remain in Git history. Links in `README.md`,
  `MASTER.md`, `AGENTS.md`, `docs/THE_SEED.md` and `prompts/BUILDER-PROMPT.md`
  were updated. The royal cubit stays 0.5236 m in every tool; the blueprint's
  0.5240 m is that value rounded. Python tests are now 31 (24 engine, 7
  reference core); JavaScript tests stay 112. Release v1.0.0 files were
  rebuilt from the whole repository on 24 December 2026.
- **Master remaster:** `MASTER.md` gathers the method, seven gates, exact
  tools, seed words, built and planned parts, honest limits, licenses and
  file map in one page. `README.md` points to it from Start here and the
  layout. Release v1.0.0 files were rebuilt from the whole repository on
  24 December 2026.
- **Fifth exact tool, `measure`, and more units:** `measure` turns a number of
  royal or common cubits into meters, Unreal Engine 5 centimeters, a golden
  split using phi = 1.618033988749895, and a master tier for 11, 22 or 33.
  `length` now also accepts `common_cubit` (457.2 mm) and `ue5_cm` (1 cm).
  Shared cases are now 88 (were 77). JavaScript tests are 112 (were 100);
  Python tests are 24 (were 23). Both command line tools and the workbench
  tool menu include `measure`. This builds the exact measurement parts of the
  New Era Seed text. Blender, Unreal, canvas, music, voice, games, archive
  storage, ToolJet/FreeBuild and emergency handoff remain plans that need
  outside programs, storage or hardware. Release v1.0.0 files were rebuilt
  from the whole repository on 24 December 2026.
- **New Era Seed document:** the author's attached AIO New Era Seed text is
  kept as written in `docs/aio-new-era-seed.md`, with pointers from
  `README.md`, `docs/THE_SEED.md` and `blueprints/NEW_ERA_SEED.md`. The
  blueprint states which parts are still plans (common cubit, UE5 units,
  Master Numbers 11/22/33, ToolJet/FreeBuild, Blender/Unreal bridges, 2D
  canvas, music and voice, games, archive schema, emergency handoff) and that
  its MIT note does not change the repository's Apache-2.0 and CC BY 4.0
  terms. Release v1.0.0 files were rebuilt from the whole repository on
  24 December 2026.
- **Meaning of 1 and 0 set:** the author added "1 is source, and 0 is
  infinite potential", kept as written in `docs/THE_SEED.md` beside the
  earlier binary line. `docs/FOUNDATION.md` and `blueprints/NEW_ERA_SEED.md`
  part 1e now give that meaning: 1 is source, the person; 0 is infinite
  potential, Flo, the open flow before form, like Nun. It is poetry: software
  has no self, no feelings and no unlimited power; it stays finite. The
  prompt line is updated to match. All release v1.0.0 files were rebuilt from
  the whole repository on 24 December 2026.
- **One and zero:** the author's new line "software is 1 as self and 0 as
  flo" is quoted as written in `docs/THE_SEED.md`. `docs/FOUNDATION.md` gives
  a plain reading: 1 names the person as the source of choice, 0 names Flo
  the flow; it is poetry, not a claim that software has a self or life.
  `blueprints/NEW_ERA_SEED.md` gains part 1e and a table row, and the prompt
  adds one line. All release v1.0.0 files were rebuilt from the whole
  repository on 24 December 2026.
- **Source, water and return:** the author's new line is quoted as written in
  `docs/THE_SEED.md`. `docs/FOUNDATION.md` gains a plain reading: source is
  self is poetry about the person, not a claim that software has a self; a
  blocked request returns a held answer with the reason and one next step and
  keeps nothing. `blueprints/NEW_ERA_SEED.md` gains part 1d and a Flo note,
  and the prompt adds one line on returning to the person. Its road map now
  says four exact tools and lists percentage and time change as next. All
  release v1.0.0 files were rebuilt from the whole repository on
  24 December 2026.
- **Egyptian cubit units:** `length` now also converts `cubit`, `palm` and
  `digit`, using the modern standard royal cubit of 523.6 mm with exact
  factors 1 cubit = 7 palms = 28 digits, 1 palm = 4 digits, and 1 digit =
  18.7 mm. Real ancient cubit rods vary. Shared cases are now 77 (were 69).
  JavaScript tests are 100 (were 92); Python tests stay 23. Release v1.0.0
  files were rebuilt from the whole repository on 24 December 2026.
- **Fourth exact tool:** `length` converts a length between `mm`, `cm`, `m`,
  `km`, `in`, `ft`, `yd` and `mi` with exact integer factors, rounded half-up
  to at most 10 decimals, such as `12 km mi` gives `7.4564543068`. It rejects
  a wrong form, a malformed number, an unknown unit, and too many digits,
  each with one next step. Shared cases are now 69 (were 60). JavaScript tests
  are 92 (were 82); Python tests are 23 (were 22). Both command line tools
  and the workbench tool menu include `length`. Release v1.0.0 files were
  rebuilt from the whole repository on 24 December 2026.
- **Third exact tool:** `ratio` prints two whole numbers as a lowest-terms
  ratio, such as `16:9` for `1920 1080`. It rejects non-whole input, more than
  15 digits in one number, and two zeros, each with one next step. Shared
  cases are now 60 (were 53). JavaScript tests are 82 (were 74); Python tests
  are 22 (were 21). Both command line tools and the workbench tool menu
  include `ratio`.
- **Stale status lines fixed:** `blueprints/IN_PRACTICE.md` now matches what
  has been checked: repository, release, CI, phone-width check, exact tools
  and skill-file status, with a new, honest next-step list. Tool lists in
  `README.md`, `blueprints/DEPLOYMENT.md`, `blueprints/PRODUCTION.md` and
  `blueprints/NEW_ERA_SEED.md` include `ratio`. All release v1.0.0 files were
  rebuilt from the whole repository on 24 December 2026.
- **Adaptive and evolve:** the author's nomad line is quoted as written in
  `docs/THE_SEED.md`. `docs/FOUNDATION.md` gains a section on inheritance
  without loss, adapting by evidence and learning from faults;
  `blueprints/NEW_ERA_SEED.md` gains part 1c with the same rule. The prompt
  adds one line: adapt, say what changed, keep the old lesson. All release
  v1.0.0 files were rebuilt from the whole repository on 24 December 2026.
- **Golden ratio, applied further:** the workbench now uses the golden ratio
  for line height (`--phi: 1.618`), the brand line measure (66 characters),
  button and chip padding, result and held-box padding, and toolbar gap. The
  single HTML file was rebuilt from the template. All release v1.0.0 files
  were rebuilt from the whole repository on 24 December 2026.
- **Tu meaning set:** the author gave the meaning of the seed word Tu:
  separating chaos from creation. `docs/FOUNDATION.md` and
  `blueprints/NEW_ERA_SEED.md` now record that meaning; the earlier "open
  meaning" and near-sound guesses were removed.
- **Workbench golden-ratio and Unicode pass:** spacing and radius now follow
  a short golden-ratio scale in `workbench/workbench.template.html`; a light φ
  mark sits beside "Six examples" and in the footer motto line. The single
  HTML file was rebuilt from the template. Checked in Chromium on the live
  Pages copy on 24 December 2026: at 390 × 844 content and scroll width were
  both 375 px, the φ mark and footer motto showed, radius was 13 px and card
  padding 21 px, and Exact sum released `3750` with 7 gate rows; at
  1280 × 900 there was no sideways scroll (1265 px) and Injection in material
  held at gate 4 as `adversarial_injection`. JavaScript tests 74/74 passed;
  Python ran 21 tests, OK with 1 skipped.
- **Flagship additions:** `blueprints/NEW_ERA_SEED.md` now has part 1b (the
  Flagship, why it aims past benchmarks with humility) and part 8b (the five
  flagship rules). The capability map adds help in hard moments, emergency
  call and location, singing and voice, playing games together, a coffee
  pause and building a whole city, each marked built, prompt only or not
  built. `prompts/NEW-ERA-SEED.md` adds the emergency, health, voice, music,
  games and company rules.
- **New Era Seed blueprint:** `blueprints/NEW_ERA_SEED.md` sets out names and
  meanings, the wise and youthful character, Unicode and golden-ratio design
  rules, a capability map marked built or design only, copyright honesty and
  a road map. `prompts/NEW-ERA-SEED.md` is a ready prompt for the voice.
- **Seed and foundation:** `docs/THE_SEED.md` keeps the author's seed text,
  _The Mirror and the Stream_, quoted as written. `docs/FOUNDATION.md` builds
  on its seven words: Hu, In Human, Perspective, Ki, Embodiment, Tu, Sorting
  Chaos from Creation. Links added in `README.md` and `docs/PHILOSOPHY.md`.
- **Second exact tool:** `datediff` prints the whole days from one date to
  another. It needs two real dates in `YYYY-MM-DD` form. Shared cases are now
  53 (were 48).
- **First-five-minutes guide:** a short start section in `README.md`.
- **CI workflow:** `.github/workflows/checks.yml` runs the JavaScript and
  Python tests on push and pull request. Its first run on GitHub has not been
  seen yet.
- **Blueprint:** `blueprints/IN_PRACTICE.md` records the seed and AIO names
  with the honest boundary, real-world scenes, present gaps and next steps.
- **Stale claims fixed:** `blueprints/PRODUCTION.md` and `CHANGELOG.md` no
  longer say that no real model was tested. They record the 24 December 2026
  check.

## [1.0.0] — 2026-12-23

The first edition of the rebuilt remaster.

### Added

- **The seven-gate engine, JavaScript edition:** `js/engine.mjs`. No
  dependencies. Runs in Node.js and in the browser.
- **The seven-gate engine, Python edition:** `python/purewhole/engine.py`.
  No packages. Python 3.11 or later.
- **Command line tools:** `js/cli.mjs` and `python/purewhole/cli.py`.
- **Local server:** `js/server.mjs`. Serves the workbench and the request
  route on `127.0.0.1:8787`. No sign-in, no database, no log of requests.
- **Model adapter:** `js/model.mjs`. Reaches any OpenAI-style chat completions
  route, set with `PUREWHOLE_BASE_URL`, `PUREWHOLE_MODEL` and optional
  `PUREWHOLE_API_KEY`.
- **Workbench:** a single HTML file. Runs the engine inside the page, or talks
  to the local server. Built from `workbench/workbench.template.html` by
  `tools/build-workbench.mjs`.
- **Specification:** `spec/SPEC.md` defines every request field, answer field
  and gate rule. `spec/answer.schema.json` is the JSON Schema for an answer.
- **Shared behavior cases:** 48 cases in `tests/shared/cases.json` with
  expected answers in `tests/shared/golden.json`, built by
  `tools/write-cases.mjs` and `tools/make-golden.mjs`.
- **Tests:** JavaScript 48 shared cases plus 20 unit tests (`npm test`).
  Python 20 tests (`python3 -m unittest discover -s tests/python`). One Python
  test loops all 48 shared cases. One Python schema test skips when the
  optional `jsonschema` library is absent.
- **Documentation:** `README.md`, `AGENTS.md`, `CONTRIBUTING.md`,
  `CODE_OF_CONDUCT.md`, `SECURITY.md`, `NOTICE`, `docs/PHILOSOPHY.md`.
- **Prompts:** `prompts/PROMPT-FOR-ANY-AI.md` and
  `prompts/BUILDER-PROMPT.md`.
- **Blueprints:** `blueprints/DEPLOYMENT.md` and `blueprints/PRODUCTION.md`.
- **License:** Apache-2.0 for the code.

### Notes

- This edition is the rebuilt remaster of the supplied document "Open Ai
  Ultimate", version 1.0, dated 23 December 2026.
- Faults from earlier supplied versions are fixed: requests containing the
  word "attack" are no longer refused, short complete tasks such as "Fix the
  bug" are accepted, answers are not marked composed without a check, and a
  fixed confidence figure is not given when none was measured.
- Claims from the Tested and Proven Codex are retired. They are not repeated
  here.
- One small local model (Qwen2.5-0.5B-Instruct through llama.cpp) was connected
  in testing on 24 December 2026. Other models are untested. The English
  patterns in gates 2, 4 and 6 miss paraphrases and partial leaks. See "What
  has been checked" in `README.md`.
