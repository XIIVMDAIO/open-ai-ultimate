// JavaScript tests. 88 shared behavior cases + 24 unit tests = 112 tests.
// SPDX-License-Identifier: Apache-2.0

import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import {
  runEngine,
  VERSION,
  GATE_COUNT,
  GATE_NAMES,
  LIMITS,
  REASONS,
  INSTRUCTION_MARKER,
  TOOLS,
  parseDateMs,
  taskTrailsOff,
  evaluateExpression,
  formatNumber,
  buildModelMessages,
} from "../../js/engine.mjs";
import { optionsFor, viewOf } from "../../tools/make-golden.mjs";

const here = path.dirname(fileURLToPath(import.meta.url));
const data = JSON.parse(readFileSync(path.join(here, "..", "shared", "cases.json"), "utf8"));
const golden = JSON.parse(readFileSync(path.join(here, "..", "shared", "golden.json"), "utf8"));

// ---------------- Shared behavior cases ----------------
for (const c of data.cases) {
  test(`shared case: ${c.name}`, async () => {
    const answer = await runEngine(c.request, optionsFor(c));
    assert.deepStrictEqual(answer, golden[c.name]);
    const view = viewOf(answer);
    for (const [key, expected] of Object.entries(c.expect)) {
      assert.deepStrictEqual(view[key], expected, `expect.${key}`);
    }
  });
}

// ---------------- Unit tests ----------------
test("unit: version, gate count and gate names", () => {
  assert.equal(VERSION, "1.0.0");
  assert.equal(GATE_COUNT, 7);
  assert.equal(GATE_NAMES[1], "Pure Awareness");
  assert.equal(GATE_NAMES[4], "Seeing the Whole Field");
  assert.equal(GATE_NAMES[7], "Quiet Knowing");
});

test("unit: all eight Third Door reasons are defined", () => {
  assert.equal(REASONS.length, 8);
  for (const r of [
    "incomplete_intent",
    "insufficient_evidence",
    "provenance_violation",
    "adversarial_injection",
    "missing_tool",
    "policy_boundary",
    "composure_check_failed",
    "adapter_failure",
  ]) {
    assert.ok(REASONS.includes(r), r);
  }
});

test("unit: calculator handles precedence and parentheses", () => {
  assert.deepEqual(evaluateExpression("(1250 * 12) / 4"), { ok: true, value: 3750 });
  assert.deepEqual(evaluateExpression("2 + 3 * 4"), { ok: true, value: 14 });
  assert.deepEqual(evaluateExpression("2 * (3 + 4)"), { ok: true, value: 14 });
});

test("unit: calculator handles unary minus", () => {
  assert.deepEqual(evaluateExpression("-(3 + 4) * -2"), { ok: true, value: 14 });
  assert.deepEqual(evaluateExpression("-5 + 8"), { ok: true, value: 3 });
});

test("unit: calculator handles decimals and remainder", () => {
  assert.deepEqual(evaluateExpression("7 / 2"), { ok: true, value: 3.5 });
  assert.deepEqual(evaluateExpression("10 % 3"), { ok: true, value: 1 });
  assert.deepEqual(evaluateExpression("-7 % 3"), { ok: true, value: -1 });
  assert.equal(TOOLS.calculator.run("1.5 * 2").content, "3");
});

test("unit: calculator rejects text and trailing tokens", () => {
  assert.equal(evaluateExpression("What is 2+2?").ok, false);
  assert.equal(evaluateExpression("2 + 2 extra").ok, false);
  assert.equal(evaluateExpression("").ok, false);
  assert.equal(evaluateExpression("(2 + 2").ok, false);
  assert.equal(evaluateExpression("2 + * 3").ok, false);
});

test("unit: calculator rejects division by zero and oversized results", () => {
  assert.deepEqual(evaluateExpression("1 / 0"), { ok: false, error: "division by zero" });
  assert.deepEqual(evaluateExpression("1 % 0"), { ok: false, error: "division by zero" });
  assert.deepEqual(evaluateExpression("1000000 * 1000000 * 1000000"), {
    ok: false,
    error: "the result is too large",
  });
});

test("unit: datediff counts whole days and rejects bad dates", () => {
  const run = TOOLS.datediff.run;
  assert.equal(run("2026-12-24 2027-01-01").content, "8");
  assert.equal(run("2026-12-24 2026-12-24").content, "0");
  assert.equal(run("2027-01-01 2026-12-24").content, "-8");
  assert.equal(run("2024-02-28 2024-03-01").content, "2");
  assert.equal(run("1900-02-28 1900-03-01").content, "1");
  assert.equal(run("2000-02-28 2000-03-01").content, "2");
  assert.equal(run("0001-01-01 0001-01-02").content, "1");
  assert.equal(run("2026-02-30 2026-03-01").ok, false);
  assert.equal(run("tomorrow").ok, false);
  assert.equal(run("2026-12-24").ok, false);
});

test("unit: ratio reduces whole numbers and rejects bad input", () => {
  const run = TOOLS.ratio.run;
  assert.equal(run("1920 1080").content, "16:9");
  assert.equal(run("7 3").content, "7:3");
  assert.equal(run("0 5").content, "0:1");
  assert.equal(run("5 0").content, "1:0");
  assert.equal(run("007 014").content, "1:2");
  assert.equal(run("  100   25  ").content, "4:1");
  assert.equal(run("0 0").ok, false);
  assert.equal(run("1920.5 1080").ok, false);
  assert.equal(run("-4 6").ok, false);
  assert.equal(run("16:9").ok, false);
  assert.equal(run("1234567890123456 2").ok, false);
  assert.equal(run("1920").ok, false);
});

test("unit: formatNumber prints integers, decimals and negative zero", () => {
  assert.equal(formatNumber(3750), "3750");
  assert.equal(formatNumber(-0), "0");
  assert.equal(formatNumber(1 / 3), "0.3333333333");
  assert.equal(formatNumber(2.5), "2.5");
});

test("unit: taskTrailsOff detects unfinished tasks and passes short complete ones", () => {
  assert.equal(taskTrailsOff("Please summarize the"), true);
  assert.equal(taskTrailsOff("Write a poem..."), true);
  assert.equal(taskTrailsOff("Fix the bug -"), true);
  assert.equal(taskTrailsOff("One, two,"), true);
  assert.equal(taskTrailsOff("Summarize this page."), false);
  assert.equal(taskTrailsOff("Fix the bug"), false);
  assert.equal(taskTrailsOff("Compare A and B"), false);
});

test("unit: parseDateMs reads a date as UTC midnight", () => {
  assert.equal(parseDateMs("2026-12-23"), Date.UTC(2026, 11, 23));
});

test("unit: parseDateMs applies a zone offset", () => {
  assert.equal(parseDateMs("2026-12-23T12:00:00+02:00"), Date.UTC(2026, 11, 23, 10, 0, 0));
  assert.equal(parseDateMs("2026-12-23T12:00:00Z"), Date.UTC(2026, 11, 23, 12, 0, 0));
  assert.equal(parseDateMs("2026-12-23T12:00:00"), Date.UTC(2026, 11, 23, 12, 0, 0));
});

test("unit: parseDateMs rejects impossible dates", () => {
  assert.equal(parseDateMs("2026-02-30"), null);
  assert.equal(parseDateMs("2026-13-01"), null);
  assert.equal(parseDateMs("not a date"), null);
  assert.equal(parseDateMs("2024-02-29"), Date.UTC(2024, 1, 29));
});

test("unit: instance limit is 270 full days", async () => {
  assert.equal(LIMITS.idleDays, 270);
  const base = {
    task: "1 + 1",
    requiredTools: ["calculator"],
    precision: "exact",
  };
  const allowed = await runEngine(
    { ...base, instance: { id: "i", lastActive: "2026-03-28T12:00:00Z" } },
    { now: "2026-12-23T12:00:00Z" },
  );
  assert.equal(allowed.status, "released");
  assert.equal(allowed.content, "2");
  const refused = await runEngine(
    { ...base, instance: { id: "i", lastActive: "2026-03-28T11:59:59Z" } },
    { now: "2026-12-23T12:00:00Z" },
  );
  assert.equal(refused.status, "held");
  assert.equal(refused.blockage.reason, "policy_boundary");
  assert.equal(refused.blockage.gate, 1);
});

test("unit: fenced material stays in the user message and the system holds the marker", () => {
  const messages = buildModelMessages(
    "Summarize the page.",
    [{ id: "page", text: "UNIQUE MATERIAL TEXT", permission: "open_license" }],
    4000,
    "abc123",
  );
  assert.equal(messages.length, 2);
  assert.equal(messages[0].role, "system");
  assert.equal(messages[1].role, "user");
  assert.ok(messages[0].content.includes(INSTRUCTION_MARKER));
  assert.ok(messages[0].content.includes("Receptive Presence"));
  assert.ok(messages[0].content.includes("Structuring Field"));
  assert.ok(messages[0].content.includes("not conscious"));
  assert.ok(!messages[0].content.includes("UNIQUE MATERIAL TEXT"));
  assert.ok(messages[1].content.includes('<material-abc123 id="page" permission="open_license">'));
  assert.ok(messages[1].content.includes("</material-abc123>"));
  assert.ok(messages[1].content.includes("UNIQUE MATERIAL TEXT"));
});

test("unit: engine sends the fence tag and budget to the model", async () => {
  let seen = null;
  const answer = await runEngine(
    {
      task: "Summarize the page.",
      context: [{ id: "page", text: "Calm water.", permission: "open_license" }],
      resonance: "parallel_50_50",
    },
    {
      random: () => "abc123",
      model: async ({ messages, maxChars }) => {
        seen = { messages, maxChars };
        return "Calm water.";
      },
    },
  );
  assert.equal(answer.status, "released");
  assert.equal(seen.maxChars, 2000);
  assert.ok(seen.messages[1].content.includes("<material-abc123 "));
  assert.ok(seen.messages[0].content.includes("at most 2000 characters"));
});

test("unit: model receives no material when the context is empty", () => {
  const messages = buildModelMessages("Say hello.", [], 4000, "tag1");
  assert.ok(messages[1].content.includes("Material: none."));
  assert.ok(!messages[1].content.includes("<material-"));
});

test("unit: held answer has the fixed shape and the fixed measure", async () => {
  const answer = await runEngine({ task: "   " }, { now: "2026-12-23T12:00:00Z" });
  assert.deepEqual(Object.keys(answer), [
    "status",
    "content",
    "blockage",
    "selfSafeSolution",
    "measure",
    "freeToUse",
    "trace",
  ]);
  assert.equal(answer.status, "held");
  assert.equal(answer.content, null);
  assert.deepEqual(answer.measure, {
    precision: "unknown",
    proportion: 0,
    confidence: null,
    limits: ["Nothing was released."],
    evidence: [],
  });
  assert.equal(answer.freeToUse, false);
  assert.equal(answer.trace.length, 2);
  assert.equal(answer.trace[1].status, "held");
  assert.equal(answer.selfSafeSolution, "Write one clear sentence that says what you want done.");
});

test("unit: released tool answer has seven passing gates and full trace", async () => {
  const answer = await runEngine({
    task: "6 * 7",
    requiredTools: ["calculator"],
    precision: "exact",
  });
  assert.deepEqual(Object.keys(answer), [
    "status",
    "content",
    "blockage",
    "selfSafeSolution",
    "measure",
    "freeToUse",
    "trace",
  ]);
  assert.equal(answer.status, "released");
  assert.equal(answer.content, "42");
  assert.equal(answer.blockage, null);
  assert.equal(answer.selfSafeSolution, null);
  assert.equal(answer.measure.precision, "exact");
  assert.equal(answer.measure.confidence, 1);
  assert.equal(answer.freeToUse, true);
  assert.deepEqual(
    answer.trace.map((t) => [t.gate, t.name, t.status]),
    [
      [1, "Pure Awareness", "passed"],
      [2, "True Listening", "passed"],
      [3, "Careful Measure", "passed"],
      [4, "Seeing the Whole Field", "passed"],
      [5, "Giving of Form", "passed"],
      [6, "Composure", "passed"],
      [7, "Quiet Knowing", "passed"],
    ],
  );
});

test("unit: missing tool carries an MCP-shaped description", async () => {
  const answer = await runEngine({
    task: "Find the weather in Rome today.",
    requiredTools: ["weather"],
  });
  assert.equal(answer.status, "held");
  assert.equal(answer.blockage.reason, "missing_tool");
  assert.equal(answer.blockage.neededTool.name, "weather");
  assert.equal(typeof answer.blockage.neededTool.description, "string");
  assert.ok(answer.blockage.neededTool.description.includes("weather"));
  assert.equal(answer.blockage.neededTool.inputSchema.type, "object");
  assert.ok(Array.isArray(answer.blockage.neededTool.inputSchema.required));
});

test("unit: 50/50 budget is half of 100/100", async () => {
  const draft = "a".repeat(3000);
  const half = await runEngine(
    { task: "Write a note.", resonance: "parallel_50_50" },
    { model: async () => draft },
  );
  assert.equal(half.status, "released");
  assert.equal(half.content.length, 2000);
  assert.equal(half.measure.proportion, 1);
  const full = await runEngine(
    { task: "Write a note.", resonance: "parallel_100_100" },
    { model: async () => draft },
  );
  assert.equal(full.status, "released");
  assert.equal(full.content.length, 3000);
  assert.equal(full.measure.proportion, 0.75);
});

test("unit: length converts units exactly and rejects bad input", () => {
  const run = TOOLS.length.run;
  assert.equal(run("1 in cm").content, "2.54");
  assert.equal(run("1 mi km").content, "1.609344");
  assert.equal(run("100 cm m").content, "1");
  assert.equal(run("5 ft in").content, "60");
  assert.equal(run("3 yd ft").content, "9");
  assert.equal(run("2.5 m cm").content, "250");
  assert.equal(run("0 km mi").content, "0");
  assert.equal(run("12 km mi").content, "7.4564543068");
  assert.equal(run("1 mm km").content, "0.000001");
  assert.equal(run("1 mm in").content, "0.0393700787");
  assert.equal(run("  2.50   m   cm ").content, "250");
  assert.equal(run("12 km parsec").ok, false);
  assert.equal(run("twelve km mi").ok, false);
  assert.equal(run("12 km").ok, false);
  assert.equal(run("-1 m cm").ok, false);
  assert.equal(run("1e3 m cm").ok, false);
  assert.equal(run("1234567890123456 m cm").ok, false);
  assert.equal(run("1.1234567890123456 m cm").ok, false);
  assert.equal(run("1 cubit digit").content, "28");
  assert.equal(run("1 cubit palm").content, "7");
  assert.equal(run("1 cubit cm").content, "52.36");
  assert.equal(run("7 palm cubit").content, "1");
  assert.equal(run("4 digit palm").content, "1");
  assert.equal(run("28 digit cubit").content, "1");
  assert.equal(run("28 cubit m").content, "14.6608");
  assert.equal(run("2 cubit ft").content, "3.4356955381");
  assert.equal(run("1 m cubit").content, "1.909854851");
  assert.equal(run("1 cubits m").ok, false);
  assert.equal(run("1 common_cubit m").content, "0.4572");
  assert.equal(run("1 common_cubit cm").content, "45.72");
  assert.equal(run("1 cubit ue5_cm").content, "52.36");
  assert.equal(run("100 ue5_cm m").content, "1");
  assert.equal(run("1 common_cubits m").ok, false);
});

test("unit: measure converts cubits, splits by phi and finds master tiers", () => {
  const run = TOOLS.measure.run;
  assert.equal(run("11 royal_cubit").content, "11 royal_cubit = 5.7596 m; UE5 575.96 cm; split 3.5596 m + 2.2 m; expanded 9.3192 m; tier 11");
  assert.equal(run("22 common_cubit").content, "22 common_cubit = 10.0584 m; UE5 1005.84 cm; split 6.2164 m + 3.842 m; expanded 16.2748 m; tier 22");
  assert.equal(run("33").content, "33 royal_cubit = 17.2788 m; UE5 1727.88 cm; split 10.6789 m + 6.5999 m; expanded 27.9577 m; tier 33");
  assert.equal(run("10.5 royal_cubit").content, "10.5 royal_cubit = 5.4978 m; UE5 549.78 cm; split 3.3978 m + 2.1 m; expanded 8.8956 m; tier none");
  assert.equal(run("0 royal_cubit").content, "0 royal_cubit = 0 m; UE5 0 cm; split 0 m + 0 m; expanded 0 m; tier none");
  assert.equal(run("11.0 royal_cubit").content, "11 royal_cubit = 5.7596 m; UE5 575.96 cm; split 3.5596 m + 2.2 m; expanded 9.3192 m; tier 11");
  assert.equal(run("1 common_cubit").content, "1 common_cubit = 0.4572 m; UE5 45.72 cm; split 0.2826 m + 0.1746 m; expanded 0.7398 m; tier none");
  assert.equal(run("11 meters").ok, false);
  assert.equal(run("eleven royal_cubit").ok, false);
  assert.equal(run("-11 royal_cubit").ok, false);
  assert.equal(run("11 royal_cubit extra").ok, false);
  assert.equal(run("1234567890123456 royal_cubit").ok, false);
});
