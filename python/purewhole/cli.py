#!/usr/bin/env python3
# Open Ai Ultimate command line tool, Python edition.
# SPDX-License-Identifier: Apache-2.0

import json
import math
import os
import sys
import urllib.error
import urllib.request

if __package__ in (None, ""):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from engine import VERSION, run_engine  # type: ignore
else:
    from .engine import VERSION, run_engine

HELP = f"""Open Ai Ultimate {VERSION} — command line (Python edition)

Usage:
  python3 python/purewhole/cli.py [options] <task>

Options:
  --tool <name>        Require a tool (for example: calculator, datediff, ratio, length or measure)
  --precision <p>      any | approximate | exact
  --resonance <r>      parallel_100_100 | parallel_50_50
  --material <file>    Attach a UTF-8 text file as material
  --permission <p>     Permission for the material (default: open_license)
  --id <id>            Id for the material (default: material-1)
  --instance <id> <lastActive>   Supply an instance (ISO date)
  --json               Print the full answer as JSON
  --version            Print the version
  --help               Show this help

Model: set PUREWHOLE_BASE_URL and PUREWHOLE_MODEL to reach a model server.
Without a model, only exact tools such as calculator, datediff, ratio, length and measure can produce a draft.

Examples:
  python3 python/purewhole/cli.py --tool calculator "(1250 * 12) / 4"
  python3 python/purewhole/cli.py --tool datediff "2026-12-24 2027-01-01"
  python3 python/purewhole/cli.py --tool ratio "1920 1080"
  python3 python/purewhole/cli.py --tool length "12 km mi"
  python3 python/purewhole/cli.py --tool length "1 cubit digit"
  python3 python/purewhole/cli.py --tool measure "11 royal_cubit"
  python3 python/purewhole/cli.py --material page.txt --permission open_license "Summarize this page."
"""


def model_from_env(env=None):
    """Reads PUREWHOLE_BASE_URL and PUREWHOLE_MODEL from the environment.
    Returns a callable(messages, max_chars) -> str, or None."""
    env = os.environ if env is None else env
    base_url = (env.get("PUREWHOLE_BASE_URL") or "").strip().rstrip("/")
    model_name = (env.get("PUREWHOLE_MODEL") or "").strip()
    api_key = (env.get("PUREWHOLE_API_KEY") or "").strip()
    if not base_url or not model_name:
        return None
    url = base_url + "/chat/completions"

    def generate(messages, max_chars):
        payload = {
            "model": model_name,
            "messages": messages,
            "max_tokens": min(1024, max(64, math.ceil(max_chars / 3))),
            "temperature": 0.2,
            "stream": False,
        }
        headers = {"content-type": "application/json"}
        if api_key:
            headers["authorization"] = "Bearer " + api_key
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as res:
                data = json.loads(res.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            raise RuntimeError(f"model server returned status {e.code}")
        try:
            text = data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError):
            raise RuntimeError("model server returned no message content")
        if not isinstance(text, str):
            raise RuntimeError("model server returned no message content")
        return text

    return generate


def parse_args(argv):
    opts = {
        "json": False,
        "tools": [],
        "precision": "any",
        "resonance": "parallel_100_100",
        "materials": [],
        "instance": None,
        "words": [],
        "last_material": None,
    }
    i = 0

    def need(flag):
        nonlocal i
        if i >= len(argv):
            sys.stderr.write(f"Missing value for {flag}\n")
            sys.exit(2)
        value = argv[i]
        i += 1
        return value

    while i < len(argv):
        a = argv[i]
        i += 1
        if a in ("--help", "-h"):
            sys.stdout.write(HELP)
            sys.exit(0)
        elif a == "--version":
            sys.stdout.write(VERSION + "\n")
            sys.exit(0)
        elif a == "--json":
            opts["json"] = True
        elif a == "--tool":
            opts["tools"].append(need(a))
        elif a == "--precision":
            opts["precision"] = need(a)
        elif a == "--resonance":
            opts["resonance"] = need(a)
        elif a == "--material":
            path = need(a)
            try:
                with open(path, "r", encoding="utf-8") as f:
                    text = f.read()
            except OSError:
                sys.stderr.write(f"Cannot read material file: {path}\n")
                sys.exit(2)
            item = {
                "id": "material-" + str(len(opts["materials"]) + 1),
                "text": text,
                "permission": "open_license",
            }
            opts["materials"].append(item)
            opts["last_material"] = item
        elif a == "--permission":
            value = need(a)
            if opts["last_material"] is None:
                sys.stderr.write("--permission must come after --material\n")
                sys.exit(2)
            opts["last_material"]["permission"] = value
        elif a == "--id":
            value = need(a)
            if opts["last_material"] is None:
                sys.stderr.write("--id must come after --material\n")
                sys.exit(2)
            opts["last_material"]["id"] = value
        elif a == "--instance":
            instance_id = need(a)
            last_active = need(a)
            opts["instance"] = {"id": instance_id, "lastActive": last_active}
        elif a.startswith("--"):
            sys.stderr.write(f"Unknown option: {a}\n")
            sys.exit(2)
        else:
            opts["words"].append(a)
    return opts


def main(argv=None):
    opts = parse_args(sys.argv[1:] if argv is None else argv)
    task = " ".join(opts["words"])
    if not task:
        sys.stderr.write(HELP)
        return 2

    request = {
        "task": task,
        "context": opts["materials"],
        "requiredTools": opts["tools"],
        "precision": opts["precision"],
        "resonance": opts["resonance"],
    }
    if opts["instance"] is not None:
        request["instance"] = opts["instance"]

    answer = run_engine(request, model=model_from_env())

    if opts["json"]:
        sys.stdout.write(json.dumps(answer, indent=2, ensure_ascii=False) + "\n")
    elif answer["status"] == "released":
        sys.stdout.write(answer["content"] + "\n")
    else:
        blockage = answer["blockage"]
        gate_name = answer["trace"][-1]["name"]
        sys.stdout.write(
            f"Held at gate {blockage['gate']} ({gate_name}).\n"
            f"Reason: {blockage['reason']}\n"
            f"{blockage['message']}\n"
            f"Next step: {answer['selfSafeSolution']}\n"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
