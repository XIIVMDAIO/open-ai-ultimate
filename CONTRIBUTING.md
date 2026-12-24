# Contributing

Thank you for considering a contribution to Open Ai Ultimate.

This project is calm and plain. It is built to be light, free, and still well
made. Small, complete changes are welcome.

## Before you start

- Read `README.md`, `spec/SPEC.md` and `AGENTS.md`.
- Read `docs/PHILOSOPHY.md` to understand the tone and the method.
- Open an issue first for a change that alters behavior, a gate, a reason code
  or the answer shape.

## The builder's discipline

Before shipping any feature, ask:

1. Does it begin from awareness and listening?
2. Does it stay composed under load?
3. Does it keep the two movements distinct and complete?
4. Is the method light and free, and still well made?
5. Does it protect what is made and the one who made it?
6. Does it leave the whole intact, not broken into disconnected parts?

If any answer is no, redesign before shipping.

## Making a change

- Make the smallest change that meets the goal.
- Keep the JavaScript and Python engines identical in behavior. Change the
  spec, the shared cases and both engines together.
- Keep `js/engine.mjs` free of imports and use named exports only. The
  workbench inlines it.
- Add or change a shared case in `tools/write-cases.mjs` for any behavior
  change. Do not edit `tests/shared/cases.json` or `tests/shared/golden.json`
  by hand.
- Keep the workbench a single HTML file with no external resources. Show
  text as text, never as HTML.
- Put `SPDX-License-Identifier: Apache-2.0` at the top of every source file.
- Do not weaken, skip or delete a test to make it pass.

## Checks to run

```sh
npm test
python3 -m unittest discover -s tests/python
npm run build:workbench
```

Run the workbench build after any change to `js/engine.mjs` or
`workbench/workbench.template.html`.

## Reporting what you checked

In your pull request, say:

- what changed and why;
- which checks ran and what they printed;
- what you did not test;
- anything a reviewer should look at with extra care.

## Review

A person reviews every change before it is merged. AI assistance is welcome.
Disclose it in the pull request. Do not paste code whose license or origin you
cannot state.

## License of contributions

By contributing code, you agree that it is licensed under Apache-2.0, the same
license as the code in this repository. Do not contribute text or code whose
license does not allow this.

The philosophy text in `docs/PHILOSOPHY.md` belongs to its author and is not
covered by Apache-2.0. It is licensed under CC BY 4.0. See `NOTICE`.

## Communication

Be kind, be plain, assume good intent. See `CODE_OF_CONDUCT.md`.

Security problems go through `SECURITY.md`, not public issues.

Contact: TommyLynnCallaway1985@Gmail.Com
