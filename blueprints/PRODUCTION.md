# Before calling it production

The server is for your own computer. It has no sign-in and must not be
exposed to a network. This blueprint lists what is needed before serving other
people. It states plainly what the code does today and what is left to build.

Data-protection and account law differ by country, and may give people rights
that the account rules below do not allow for. Get advice before building
them.

## The production list

Before serving others:

- Evidence behind any assessment or confidence figure
- Licensing and permission resolved for the material you accept
- Privacy, safety and policy checks for your setting
- Least-privilege tools that return proof of each action
- Attack testing of the model boundary
- Verified retention and deletion
- Accessibility, load and recovery testing
- Published test results and known limits for each release

## Principles and protection: today and left to build

| Rule | What the code does today | Left to build |
| --- | --- | --- |
| Never take what is not given | Each item carries a permission; denied or unknown material stops | Real license records |
| Protect what is made | Untrusted text is fenced; credentials are stopped; only named tools run | Protected storage |
| Each user has an isolated instance | The engine accepts an instance and stores nothing | Accounts and access control |
| Nine months untouched ends cleanly | An instance idle 270 days is refused | Deletion from storage, with notice |
| No password recovery | No accounts exist | Decide with care: offer passkeys or recovery codes, or say so plainly before sign-up |
| Theft ends the offender's progress | Nothing | A standard of proof, human review and appeal |
| Private data is shared only with explicit, revocable permission | The engine keeps nothing; a model server receives what you send it | Consent and withdrawal |
| Honest about what it is | A draft claiming consciousness or feelings is held | |

## Data and lifecycle

The engine, server and workbench keep no database and no log of requests. An
instance idle for 270 days is refused, which is not the same as deleting
anything.

A product with accounts must:

- define activity;
- warn before ending an instance;
- delete on a published schedule;
- keep what law requires;
- verify that deletion works.

Do not promise "zero residue": copies persist in backups and in other systems.

## Character and world (design only)

The source material describes a living character-presence that can meet,
create and open doors, and a separate living world beside it that stays true
to itself. Neither is built. If you build them:

- "Living" describes behavior. The character says it is software when
  sincerely asked, and claims no feelings.
- Nothing is designed to create dependence: no guilt at goodbye, no penalty
  for absence.
- When someone may be in danger, it drops the character and points to real
  help.
- Defaults suit the person's age, and their memory is theirs to see and erase.
- The world is a separate program that uses the engine through the same
  request and answer.

## What the workbench and request checks already do

From the specification:

- **Gate 1:** size limits, credential-shaped text in input, and a 270-day idle
  instance limit.
- **Gate 2:** the request must be readable; the task must not be blank or
  trail off; material must not be empty.
- **Gate 3:** an exact request needs a named verifying tool.
- **Gate 4:** permissions must be allowed; obvious injection attempts in
  material are blocked; missing tools are named in the Model Context Protocol
  tool shape.
- **Gate 5:** only named exact tools run (`calculator`, `datediff`, `ratio`, `length` and `measure` today); a draft can never call a tool.
- **Gate 6:** a draft is held if it holds credential-shaped text, repeats the
  private marker, claims feelings or consciousness, or claims an action that
  was not performed.
- **Server:** binds to `127.0.0.1`, body limit 256 KiB, no sign-in, no database
  and no log of requests.

## Limits of the checks

- Gates 2, 4 and 6 use patterns written for English. They miss paraphrases and
  can flag innocent text.
- A model can still be persuaded by text inside the fence, so a person should
  review anything that matters.
- Credential patterns do not detect other personal data.
- A reworded or partial instruction leak is not caught.
- Facts are not verified.
- One small local model was connected on 24 December 2026 (Qwen2.5-0.5B-Instruct
  through llama.cpp, 4,096-token context). Draft quality with other models and
  with a hosted model is unknown. A partial instruction leak and a soft claim
  about feelings were released with that model, as the specification says such
  patterns are not caught.
- There has been no screen-reader, load or independent security review.

## Against the OWASP LLM risks of 2026

| Risk | What this engine does |
| --- | --- |
| LLM01 Prompt Injection | Partly. Untrusted text is fenced, obvious attempts are flagged or blocked, and only named tools run. |
| LLM02 Sensitive Information Disclosure | Partly. Credential-shaped text is stopped going in and coming out. Other personal data is not detected. |
| LLM03 Excessive Agency | Limited by design. A draft cannot call tools. |
| LLM04 Supply Chain | Partly. No packages; the model and server you connect are yours to vet. |
| LLM05 Data and Model Poisoning | Not addressed. |
| LLM06 Unbounded Consumption | Partly. Input and output are limited; there is no rate limit. |
| LLM07 Misinformation | Partly. The measure says what was not checked; facts are not verified. |
| LLM08 Hidden Context Exposure | Partly. A private marker catches a draft that repeats it; a reworded or partial leak is not caught. |
| LLM09 Vector and Embedding Weaknesses | Not addressed. There is no retrieval store. |
| LLM10 Improper Output Handling | Partly. The workbench shows text as text; your program must treat output as untrusted. |

The NIST AI Risk Management Framework 1.0 is the current published version.
On 9 December 2026 NIST released a draft successor, the SI RMF 2.0, open for
comment until 8 February 2027. This project has not been assessed against
either.

## Evidence still to collect

| Pillar | Failure it targets | Evidence needed |
| --- | --- | --- |
| Seven-gate loop | Invention under momentum | Abstention on unanswerable prompts; completeness results |
| Stillness | Guessing on unclear input | How often it asks, and whether it was right to |
| Two movements | Flattery or stiffness | Consistency across long conversations under pressure |
| Third Door | Injection and drift | Attack testing and recovery results |
| Lifecycle and provenance | Stale data, reuse without right | Deletion audits and permission tests |
| Workbench | Misleading or inaccessible display | Accessibility audit, load and latency tests |

"Tested and proven" belongs only to a named version, with its environment,
tests and published results.
