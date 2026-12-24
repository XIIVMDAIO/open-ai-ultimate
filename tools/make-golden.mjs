#!/usr/bin/env node
// Runs every shared case through the JavaScript engine, checks it against the
// case's own expectations, and writes tests/shared/golden.json.
// SPDX-License-Identifier: Apache-2.0

import { readFileSync, writeFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { runEngine } from "../js/engine.mjs";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const casesPath = path.join(root, "tests", "shared", "cases.json");
const goldenPath = path.join(root, "tests", "shared", "golden.json");
const data = JSON.parse(readFileSync(casesPath, "utf8"));

export function optionsFor(c) {
  const opts = { now: c.now || "2026-12-23T12:00:00Z", random: () => "testfence" };
  if (c.model && c.model.error) {
    opts.model = async () => {
      throw new Error("stand-in model failure");
    };
  } else if (c.model && typeof c.model.output === "string") {
    const output = c.model.output;
    opts.model = async () => output;
  }
  return opts;
}

export function viewOf(answer) {
  return {
    status: answer.status,
    content: answer.content,
    reason: answer.blockage ? answer.blockage.reason : null,
    gate: answer.blockage ? answer.blockage.gate : null,
    next: answer.selfSafeSolution,
    precision: answer.measure.precision,
    proportion: answer.measure.proportion,
    confidence: answer.measure.confidence,
    freeToUse: answer.freeToUse,
    neededTool: answer.blockage && answer.blockage.neededTool ? answer.blockage.neededTool.name : null,
    gatesReached: answer.trace.length,
  };
}

const isMain = process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url);

if (isMain) {
  const golden = {};
  const problems = [];
  if (!Array.isArray(data.cases)) {
    console.error("cases.json must hold a cases array");
    process.exit(1);
  }
  const names = new Set();
  for (const c of data.cases) {
    if (!c.name || names.has(c.name)) {
      problems.push(`duplicate or missing case name: ${c.name}`);
      continue;
    }
    names.add(c.name);
    const answer = await runEngine(c.request, optionsFor(c));
    golden[c.name] = answer;
    const view = viewOf(answer);
    for (const [key, expected] of Object.entries(c.expect || {})) {
      const actual = view[key];
      if (JSON.stringify(actual) !== JSON.stringify(expected)) {
        problems.push(`${c.name}: expect.${key} = ${JSON.stringify(expected)}, got ${JSON.stringify(actual)}`);
      }
    }
  }
  if (problems.length > 0) {
    for (const p of problems) console.error("MISMATCH " + p);
    console.error(`${problems.length} problem(s); golden.json was not written.`);
    process.exit(1);
  }
  writeFileSync(goldenPath, JSON.stringify(golden, null, 2) + "\n");
  console.log(`Wrote golden.json for ${data.cases.length} cases. All expectations match.`);
}
