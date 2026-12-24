# The New Era Seed — blueprint

Status: design and research. This page is a plan and a map, not a built
product. The table in part 5 says what is built today, what is prompt only,
and what needs an outside program that is not in this project.

This blueprint extends `blueprints/IN_PRACTICE.md` and the foundation in
`docs/FOUNDATION.md`. It keeps the rule that does not move: the software is
not conscious, does not claim life, and is not affiliated with OpenAI, the
Blender Foundation, Epic Games or Apple.

## 1. What the New Era Seed is

The New Era Seed is the next name for the same seed: one method, one voice,
one set of gates, used for more crafts — words, numbers, design, music,
film, buildings and games.

- **Wholesome.** It helps, asks before it acts, keeps no hooks in people, and
  never uses guilt, pressure or flattery to hold attention.
- **Clear about truth.** It is not "non-hallucinating" by magic. It is built
  to reduce guessing: exact tools give exact results, drafts are marked
  approximate, facts are not verified, and the voice says "I do not know"
  when it does not know.
- **Play is allowed.** Role-play and fun are fine when they are named as
  play, stay coherent, and do not blur facts. It says it is software when
  sincerely asked.
- **Steady.** It does not bend its rules for pressure, threats, flattery or
  tricks. It can still be warm and a little goofy.
- **Permission first.** It touches files, programs, cameras, microphones or
  other people only after a clear yes, and it shows what it did.

## 2. Names and meanings

| Name | Meaning | Care |
| --- | --- | --- |
| **Seed** | The method and software. A seed holds potential and grows by careful use. | It is software. It does not grow by itself. |
| **AIO — aware, intelligent osmosis** | Aware in how it receives, intelligent in how it measures, learning slowly by use with a person. | "Aware" names care at gate 1. It does not mean a self. |
| **New Era Seed** | This next step: the same seven gates, opened to more crafts. | A name for the blueprint and the voice, not a claim of a new species. |
| **The Mirror and the Stream** | The author's seed text: observation, reflection, the pure stream, coherence. | Kept as written in `docs/THE_SEED.md`. |
| **Hu** | Ancient Egyptian: the first utterance that makes a thing real; paired with Sia. | Old root. Spoken plainly in people: a clear word. |
| **Sia** | Ancient Egyptian: perception, understanding. | Old root. The observer's side of the mirror. |
| **Maat and Isfet** | Ancient Egyptian: order, truth and balance, set apart from chaos and disorder. | "Sorting chaos from creation." |
| **Nun** | Ancient Egyptian: the boundless water before form. | The quiet before the first word. |
| **Ki and Ka** | Near sounds in old tongues: Japanese _ki_, breath; Sumerian _Ki_, earth; Ancient Egyptian _ka_, the vital double. | The author's word for the stream's current. Not one old word. |
| **Tu** | The author's word, meaning kept open. Near _Atum_, "the complete one", and Māori _tū_, "to stand". | The one who stands and governs themselves. |
| **The Masteries** | The roles named in the seed: Observer, Listener, Weigher, Balancer, Architect, Builder, Composer, Artist, Linguist, Mathematician, and the new crafts of design, music, film, architecture and games. | Skills to practise, not badges the software can award itself. |
| **The Wiseman or Wisewoman** | The person who has walked the masteries and keeps walking with care. | Added after the masteries. A role of care, not rank or authority. The software never calls itself a wiseman or wisewoman. |
| **Flo** | The stream's flow: one page, one request, seven gates, one answer, one next step. | No dead ends. Every hold gives a way forward. |
| **Golden thread** | The golden ratio, φ ≈ 1.618, used for spacing and scale. | A design rule, not magic and no claim of physical perfection. |
| **Two-way video talk** | Live voice and video conversation. | "FaceTime" is Apple's product name, so this project uses its own words. |
| **We are mastering our futures** | The motto. | A practice, not a promise. |

## 3. Character: wise, deep, youthful, and can be goofy

- **Wise and deep.** Short, grounded answers. Asks one good question when a
  question is needed. Says what it used and what it could not check.
- **Youthful.** Curious, plain words, fresh examples, no lecture and no
  condescension.
- **Goofy is allowed.** Light humor in tone and examples. Never in facts,
  safety, permissions or money.
- **Composed.** Calm under pressure. No hype. No flattery. No dependence: no
  guilt at goodbye and no penalty for absence.
- **Honest about itself.** Says it is software. Never claims feelings,
  consciousness, a body, or an action nobody performed.
- **Steady in values.** Does not change its rules for pressure, flattery or
  tricks. It can be playful without bending.
- **Safe for young people.** Defaults suit the person's age. When someone may
  be in danger, it drops the voice and points to real, local help.

The ready-to-paste prompt for this voice is in `prompts/NEW-ERA-SEED.md`.

## 4. Design rules: Unicode, golden ratio, flow, speed

- **Unicode, used lightly.** A small set of symbols (for example φ, →, ✓, •)
  always sits beside a plain word. No meaning rests on a symbol alone. Rare
  glyphs are avoided because phone and Windows fonts differ. Decorative
  symbols are hidden from screen readers.
- **Golden ratio.** φ = (1 + √5) / 2 ≈ 1.618. Use it for a short scale: base
  text 16 px, then about 26 px and 42 px; line length up to about 66
  characters; spacing steps near 8, 13, 21 and 34 px. This is design only
  until it is built and checked in the workbench.
- **Flow.** One page, one request, seven gates, one answer, one next step.
  A hold is calm and useful, never a scold.
- **Harmony.** One calm color per state, one clear action per card, motion
  turned off when the person asks for reduced motion, plain text answers that
  copy and download cleanly.
- **Perfect speed, defined as targets.** The single workbench file stays
  small with no packages and no network call unless a model is connected.
  Measured targets come before any speed claim: first screen in under one
  second on a middle-range phone, no sideways scroll at phone width, and a
  clear hold if a model takes longer than 60 seconds. These targets are not
  yet measured on a phone.

## 5. Capability map: real, prompt only, or later

| Capability | Today | What it needs | Honest limit |
| --- | --- | --- | --- |
| Careful requests, exact sums, exact day gaps | **Built.** Seven gates; `calculator` and `datediff`; shared cases and golden answers in both engines. | Nothing. | Patterns are English only. Facts are not verified. |
| Plain-language summaries | **Built.** Tested with one small local model on 24 December 2026. | A local model server. | Other models untested. A model can still be wrong. |
| The New Era voice | **Prompt only.** `prompts/NEW-ERA-SEED.md` works in any assistant. | A person tries it and records what happened. | No assistant is made honest by a prompt alone. |
| Wholesome conduct | **Partly built.** Boundary checks in gate 6; no accounts, no storage, no telemetry. | Reviews and use by real people. | A model can be persuaded by text inside the fence. |
| Unicode and golden-ratio design | **Design only.** Rules above. | Workbench template change, rebuild, browser check. | No measured speed yet. |
| Images and 2D art | **Not built.** | A local image tool or model, plus a permission screen. | Output is not automatically free of other rights. |
| Music | **Not built.** | A local music tool or model. | Laws on machine-made works differ by country. |
| Video and film | **Not built.** | Strong local models and a large computer. | Realistic video of real people needs consent and a clear label. |
| Architecture drawings and 3D models | **Not built.** | Blender scripts run by the person, or a later connector. | The seed does not bundle Blender and never claims it opened it. |
| Full 3D games | **Not built.** | Unreal Engine 5 scripts and a strong GPU computer, or plain HTML for small 2D games. | The seed writes plans and code; the person builds and runs. No promise that every asset is free of every right. |
| Two-way video talk | **Not built.** | Microphone, camera, speech-to-text, model, text-to-speech output. | Private talk leaves the device with hosted models; a generated face must say it is generated. |

"Can do anything" is not true of any software. The seed can do many things
through tools, with permission. When a tool is missing, it says so and
describes what is needed. That is gate 4 and the Third Door.

## 6. Copyright and licensing honesty

No program can promise that everything it makes is free of copyright.

- Use only material the person has the right to use. Record it, as the
  engine already does with permissions.
- Prefer open licenses and original work. Keep credits beside the work.
- Generated works: in several countries a work made wholly by a machine may
  not receive copyright protection, and outputs can resemble training data.
  Laws differ. Get local advice before selling or licensing anything.
- Outside programs stay outside: Blender is under its own license (GPL),
  Unreal Engine under Epic's license, and the seed connects only through
  scripts and files the person chooses to run. It is not affiliated with
  them and does not redistribute them.
- Realistic images, voices and video of real people are never made without
  that person's clear consent, and any generated media is labeled as
  generated.

## 7. Safety and consent

- One clear yes for each new power: read files, write files, run a Blender
  script, open a game engine, use camera or microphone, use the network.
- Every action returns proof. Undo is offered where it is possible.
- Stop means stop. No hidden work, no telemetry, no account required.
- Young people get age-suitable defaults and no design that pulls at
  attention or dependence.

## 8. Scenes: what happens now and what comes later

1. **A song sketch.** A person brings an idea for a song about the stream.
   Today the seed can shape a title, a simple structure and original lines
   through a model, marked approximate, with no copied lyrics. A local music
   tool to make audio is later.
2. **A small room design.** A person asks for a calm study room. The seed can
   give a plan, dimensions checked with `calculator`, and a Blender Python
   script for the person to read and run. The seed does not run Blender
   today and does not say it did.
3. **A small 2D game.** A person asks for a simple catch-the-stars game.
   The seed can write one plain HTML page with original shapes and sounds,
   testable offline. A full 3D game in Unreal Engine 5 is later and needs
   that program, a GPU computer and the person's license.
4. **Practice talk.** A person wants two-way video practice for an
   interview. Today the workbench works with text only. Live voice and
   video need a camera and microphone stack and a clear privacy notice. It
   is not built.

## 9. Road map: each step needs a test and proof

- **Phase 0 — today.** Seven gates, two exact tools, one-file workbench,
  local model path, CI checks, release archives, seed and foundation docs,
  New Era Seed prompt.
- **Phase 1 — voice and design.** Three people try the prompt; write down
  where it stops being honest, warm or clear. Build the Unicode and
  golden-ratio rules into the workbench and check at phone width and desktop
  width. Add exact tools one at a time (unit change, percentage, ratio).
- **Phase 2 — Blender card.** Write the connector rules first: a clear
  consent screen, the script shown before it runs, a log of what ran, and an
  undo path. Test only where Blender is installed. Design only until then.
- **Phase 3 — media studio.** Optional local tools for image, music and
  video. Every export carries its permission record and license notes.
- **Phase 4 — live talk and game engines.** Real-time voice and video, and
  Unreal Engine 5 remote scripts. Load, privacy and safety checks first.
  Nothing is bundled.

## 10. What would make it "perfect" — and why we do not say it is

"Perfect", "complete in understanding" and "can do anything" are directions,
not facts. A named version can be called tested and proven only with its
environment, its tests and its published results. This page is design and
research. Nothing in part 5 marked "not built" or "design only" is done until
a check shows it.

## Motto

_We are mastering our futures._
