#!/usr/bin/env node
// Open Ai Ultimate command line tool.
// SPDX-License-Identifier: Apache-2.0

import { readFileSync } from "node:fs";
import { runEngine, VERSION } from "./engine.mjs";
import { modelFromEnv } from "./model.mjs";

const HELP = `Open Ai Ultimate ${VERSION} — command line

Usage:
  node js/cli.mjs [options] <task>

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
  node js/cli.mjs --tool calculator "(1250 * 12) / 4"
  node js/cli.mjs --tool datediff "2026-12-24 2027-01-01"
  node js/cli.mjs --tool ratio "1920 1080"
  node js/cli.mjs --tool length "12 km mi"
  node js/cli.mjs --tool length "1 cubit digit"
  node js/cli.mjs --tool measure "11 royal_cubit"
  node js/cli.mjs --material page.txt --permission open_license "Summarize this page."
`;

function parseArgs(argv) {
  const opts = {
    json: false,
    tools: [],
    precision: "any",
    resonance: "parallel_100_100",
    materials: [],
    instance: null,
    words: [],
  };
  let i = 0;
  const need = (flag) => {
    if (i >= argv.length) {
      process.stderr.write(`Missing value for ${flag}\n`);
      process.exit(2);
    }
    return argv[i++];
  };
  while (i < argv.length) {
    const a = argv[i++];
    if (a === "--help" || a === "-h") {
      process.stdout.write(HELP);
      process.exit(0);
    } else if (a === "--version") {
      process.stdout.write(VERSION + "\n");
      process.exit(0);
    } else if (a === "--json") {
      opts.json = true;
    } else if (a === "--tool") {
      opts.tools.push(need(a));
    } else if (a === "--precision") {
      opts.precision = need(a);
    } else if (a === "--resonance") {
      opts.resonance = need(a);
    } else if (a === "--material") {
      const file = need(a);
      let text;
      try {
        text = readFileSync(file, "utf8");
      } catch {
        process.stderr.write(`Cannot read material file: ${file}\n`);
        process.exit(2);
      }
      opts.materials.push({
        id: "material-" + (opts.materials.length + 1),
        text,
        permission: "open_license",
      });
      opts.lastMaterial = opts.materials[opts.materials.length - 1];
    } else if (a === "--permission") {
      const value = need(a);
      if (!opts.lastMaterial) {
        process.stderr.write("--permission must come after --material\n");
        process.exit(2);
      }
      opts.lastMaterial.permission = value;
    } else if (a === "--id") {
      const value = need(a);
      if (!opts.lastMaterial) {
        process.stderr.write("--id must come after --material\n");
        process.exit(2);
      }
      opts.lastMaterial.id = value;
    } else if (a === "--instance") {
      const id = need(a);
      const lastActive = need(a);
      opts.instance = { id, lastActive };
    } else if (a.startsWith("--")) {
      process.stderr.write(`Unknown option: ${a}\n`);
      process.exit(2);
    } else {
      opts.words.push(a);
    }
  }
  return opts;
}

const opts = parseArgs(process.argv.slice(2));
const task = opts.words.join(" ");
if (!task) {
  process.stderr.write(HELP);
  process.exit(2);
}

const request = {
  task,
  context: opts.materials,
  requiredTools: opts.tools,
  precision: opts.precision,
  resonance: opts.resonance,
};
if (opts.instance) request.instance = opts.instance;

const adapter = modelFromEnv(process.env);
const answer = await runEngine(request, {
  model: adapter ? (args) => adapter.generate(args) : undefined,
});

if (opts.json) {
  process.stdout.write(JSON.stringify(answer, null, 2) + "\n");
} else if (answer.status === "released") {
  process.stdout.write(answer.content + "\n");
} else {
  process.stdout.write(
    `Held at gate ${answer.blockage.gate} (${answer.trace[answer.trace.length - 1].name}).\n` +
      `Reason: ${answer.blockage.reason}\n` +
      `${answer.blockage.message}\n` +
      `Next step: ${answer.selfSafeSolution}\n`,
  );
}
