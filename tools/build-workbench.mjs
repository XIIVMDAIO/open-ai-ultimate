#!/usr/bin/env node
// Builds the single-file workbench by placing the engine source inside the
// HTML template. Run after changing js/engine.mjs or the template.
// SPDX-License-Identifier: Apache-2.0

import { readFileSync, writeFileSync, existsSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const enginePath = path.join(root, "js", "engine.mjs");
const templatePath = path.join(root, "workbench", "workbench.template.html");
const outPath = path.join(root, "workbench", "open-ai-ultimate-workbench.html");
const marker = "/* @@ENGINE@@ */";

let engineSrc = readFileSync(enginePath, "utf8");
if (/^\s*import\s/m.test(engineSrc)) {
  console.error("js/engine.mjs must not import anything: the workbench inlines it.");
  process.exit(1);
}
if (/\bexport\s+default\b/.test(engineSrc)) {
  console.error("js/engine.mjs must use named exports only.");
  process.exit(1);
}
engineSrc = engineSrc.replace(/^export\s+/gm, "");

const template = readFileSync(templatePath, "utf8");
if (!template.includes(marker)) {
  console.error("Template does not contain the engine marker.");
  process.exit(1);
}
const out = template.replace(marker, () => engineSrc);
writeFileSync(outPath, out);
console.log(`Built ${path.relative(root, outPath)} (${Buffer.byteLength(out)} bytes).`);
if (!existsSync(outPath)) process.exit(1);
