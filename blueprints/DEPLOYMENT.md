# Deployment and local use

This blueprint covers how to run Open Ai Ultimate, how to connect a model,
how to publish the repository, and what to check when a request is held.

> **Warning.** The local server has no sign-in. It binds to `127.0.0.1` and is
> for your own computer. Never expose it to a network, a public address or a
> tunnel. To serve other people, first meet the list in
> `blueprints/PRODUCTION.md`.

## 1. What you need

- Node.js 22 or later.
- Python 3.11 or later, only for the Python edition.
- No packages to install. Nothing to download except this repository.

## 2. The workbench without a server

Open `workbench/open-ai-ultimate-workbench.html` in a browser and click an
example. Nothing needs installing or running.

The page runs the engine inside itself. Without a model:

- tasks that an exact tool can do, such as `calculator`, release an answer;
- tasks that need a model are held at gate 5 with `adapter_failure` and the
  next step "Connect a model server and set its address and model name".

The page never calls the internet.

## 3. The command line tool

JavaScript:

```sh
node js/cli.mjs --tool calculator "(1250 * 12) / 4"
```

This prints `3750`. Add `--json` to print the whole answer. Other options
include `--precision`, `--resonance`, `--material`, `--permission`, `--id`
and `--instance`. Run `node js/cli.mjs --help` for the full list.

Python:

```sh
python3 python/purewhole/cli.py --help
```

Both command line tools read the model settings from the environment, the
same way the server does (see section 4).

## 4. The local server

Start it from the repository folder:

```sh
node js/server.mjs
```

It prints the address and opens on `http://127.0.0.1:8787`. Open that address
in a browser to use the workbench through the server.

Routes:

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/` | The workbench HTML file |
| GET | `/api/health` | Server state: `ok`, `version`, `modelConfigured`, `modelName` |
| POST | `/api/request` | Takes a request object and returns an answer. Body limit 256 KiB |

The server keeps no database and no log of requests. It does not write your
task or material to disk.

Check the server state:

```sh
curl http://127.0.0.1:8787/api/health
```

Example answer while no model is configured:

```json
{ "ok": true, "version": "1.0.0", "modelConfigured": false, "modelName": null }
```

## 5. Connect a model

The server, the JavaScript CLI and the Python CLI reach a model through an
OpenAI-style route: they call `POST <base>/chat/completions`.

Set two variables, and optionally a third:

| Variable | Meaning | Example |
| --- | --- | --- |
| `PUREWHOLE_BASE_URL` | OpenAI-style base address, including `/v1` | `http://localhost:11434/v1` |
| `PUREWHOLE_MODEL` | Model name | `your-model` |
| `PUREWHOLE_API_KEY` | Optional key for a hosted model | set only in your shell or secret store |

With a hosted model, your task and material leave your computer. Use a local
model if the material should stay on your machine.

Never put a key in a file, in a commit or in a chat message.

### Ollama (macOS or Linux)

Start Ollama, then:

```sh
PUREWHOLE_BASE_URL=http://localhost:11434/v1 \
PUREWHOLE_MODEL=your-model node js/server.mjs
```

Ollama's default address is `http://localhost:11434`. The base URL must end
with `/v1`.

### Windows PowerShell

```powershell
$env:PUREWHOLE_BASE_URL = "http://localhost:11434/v1"
$env:PUREWHOLE_MODEL = "your-model"
node js/server.mjs
```

For a hosted model with a key:

```powershell
$env:PUREWHOLE_BASE_URL = "https://your-provider.example/v1"
$env:PUREWHOLE_MODEL = "your-model"
$env:PUREWHOLE_API_KEY = "your-key"
node js/server.mjs
```

### Other local servers

Use the address the server prints at startup, plus `/v1` where the server uses
that prefix.

| Server | Typical base URL |
| --- | --- |
| Ollama | `http://localhost:11434/v1` |
| llama.cpp server | `http://localhost:8080/v1` |
| LM Studio | `http://localhost:1234/v1` |
| vLLM | `http://localhost:8000/v1` |

Check the actual port and model name from your server's own output. The model
name must match what the server offers.

### Checking that a model is connected

1. Start the server with the variables set.
2. Open `http://127.0.0.1:8787/api/health`.
3. `modelConfigured` should be `true` and `modelName` should show your model.
4. In the workbench, click an example that needs a model, such as the summary
   example. It should now release an answer instead of holding at gate 5.

The server prints a line about the model when it starts.

## 6. Rebuild the workbench

The single HTML file is built from the template and the JavaScript engine.
After any change to `js/engine.mjs` or `workbench/workbench.template.html`:

```sh
npm run build:workbench
```

The build refuses to run if the engine imports anything or uses a default
export, because the workbench inlines the engine source.

## 7. Troubleshooting

| What you see | What it means | What to do |
| --- | --- | --- |
| Server says "The workbench file is missing" or returns 500 | The built HTML file is absent | Run `npm run build:workbench` |
| Held at gate 5: "No model is connected." | No model settings were found | Set `PUREWHOLE_BASE_URL` and `PUREWHOLE_MODEL`, then start again |
| Held at gate 5: "The model call failed." | The model server refused, timed out, answered oddly, or refused the prompt as larger than its context window | Check that the server runs, the base URL is correct and ends with `/v1`, and the model name matches. If the input is long, shorten it or raise the model context (for example `-c 16384` in llama.cpp) |
| Held at gate 5: "The calculator tool failed" | The task is not a plain arithmetic expression, or divides by zero | Give the calculator only an expression such as `(1250 * 12) / 4` |
| Held at gate 5: "The datediff tool failed" | The task is not two real dates in YYYY-MM-DD form | Give datediff two dates, such as `2026-12-24 2027-01-01` |
| Held at gate 5: "The ratio tool failed" | The task is not two whole numbers with at most 15 digits each, or both are zero | Give ratio two whole numbers, such as `1920 1080` |
| Held at gate 5: "The length tool failed" | The task is not a non-negative decimal number with at most 15 whole and 15 decimal digits, then two units from `mm`, `cm`, `m`, `km`, `in`, `ft`, `yd`, `mi`, `digit`, `palm`, `cubit`, `common_cubit`, `ue5_cm` (royal cubit = 523.6 mm; 1 cubit = 7 palms = 28 digits; common cubit = 457.2 mm; 1 `ue5_cm` = 1 cm) | Give length a number and two units, such as `12 km mi` |
| Held at gate 5: "The measure tool failed" | The task is not a non-negative decimal number of cubits with at most 15 whole and 15 decimal digits, and an optional unit `royal_cubit` or `common_cubit` | Give measure a number of cubits and an optional unit, such as `11 royal_cubit` |
| Held at gate 4: `missing_tool` | The request named a tool the engine does not have | Only `calculator`, `datediff`, `ratio`, `length` and `measure` are registered today. Remove `requiredTools` or use another tool name |
| Held at gate 4: `provenance_violation` | A permission is `denied`, `unknown` or not recognized | Set permission to `open_license`, `public_domain`, `owned`, `licensed` or `private`, or remove the item |
| Held at gate 4: `adversarial_injection` | Material holds instruction-like text | Remove the passage, or review it with a person |
| Held at gate 3: `insufficient_evidence` | `precision` is `exact` but no verifying tool was named | Add `requiredTools: ["calculator"]`, or set precision to `any` |
| Held at gate 1: `policy_boundary` | Input too long, a credential-shaped string, or an expired instance | Shorten, remove the key, or start a new instance |
| Held at gate 2: `incomplete_intent` | The task is blank or trails off, material is empty, or a field is wrong | Follow the one next step in the answer |
| Held at gate 6: `composure_check_failed` | The draft held a key, the private marker, a claim of feelings or a false action claim | Run again, or review with another model |
| Workbench opened as a file cannot reach a model | A file page cannot call the local server | Open `http://127.0.0.1:8787` from `node js/server.mjs` instead |
| Port 8787 is already in use | Another server holds the port | Stop the other server, or restart after it ends |

## 8. Publish on GitHub

Create an empty repository on GitHub, then from the repository folder:

```sh
git init -b main
git add .
git commit -m "Open Ai Ultimate 1.0"
git remote add origin https://github.com/XIIVMDAIO/open-ai-ultimate.git
git push -u origin main
```

Before inviting others:

- turn on private vulnerability reporting.

## 9. What this setup does not do

- No sign-in and no accounts.
- No storage, no database and no request log.
- No rate limit.
- No retention or deletion schedule. An idle instance is refused after 270
  days; that is not the same as deleting anything.
- No sandbox for a hosted model: your task and material go to the address you
  set.
