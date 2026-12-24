# Security Policy

Thank you for helping keep Open Ai Ultimate safe.

## How to report a problem

- Do not open a public issue for a vulnerability.
- Once the project is published on GitHub, use private vulnerability
  reporting for this repository.
- Before that: email TommyLynnCallaway1985@Gmail.Com

Include:

- the version or commit you tested;
- what you did, step by step;
- what happened, and what you expected;
- any proof of concept. Use fake data and fake keys only.

## What is in scope

- The engines: `js/engine.mjs` and `python/purewhole/engine.py`.
- The local server: `js/server.mjs` and its routes.
- The workbench: `workbench/open-ai-ultimate-workbench.html`.
- The model adapter: `js/model.mjs`.

## Known limits (not vulnerabilities by design)

This project states its limits plainly. These are known and documented:

- **The server is local only.** It has no sign-in and binds to `127.0.0.1`.
  Exposing it to a network is outside its design. Reports about a server that
  was placed on a network are known limits, not new findings.
- **Injection fences are partial.** Untrusted text is fenced with a random tag,
  obvious attempts are flagged or blocked, and only named tools run. The
  patterns are written for English. They miss paraphrases and can flag
  innocent text. A model can still be persuaded by text inside the fence.
- **Credential patterns are partial.** They stop credential-shaped text, not
  all personal data.
- **Composure checks are partial.** A reworded or partial instruction leak is
  not caught.
- **Facts are not verified.** The engine does not check whether facts are
  true.
- **The engine keeps no database and no log.** There is no stored data to
  leak from the engine itself.
- **The calculator is not a code execution tool.** It evaluates plain
  arithmetic only.

## What is a vulnerability

Examples of useful reports:

- escaping the calculator's arithmetic grammar to run code;
- a request that gets past gate 4 with a denied or unknown permission, or
  that makes the engine follow an instruction from material;
- a way to make the workbench show material as HTML or run script;
- a way to read the private marker or the drafting instructions through the
  released answer in a way the checks miss;
- a path or body-handling flaw in the local server.

## What not to do

- Do not put real keys, passwords or private data in an issue, report or test.
- Do not test against systems you do not own or have permission to test.
- Do not use a finding to harm people.

## After a report

You will get an answer as soon as the maintainer can. If the report is valid,
a fix and a test will come together. We will say what was fixed and what was
not tested. With your agreement, your name will be credited.
