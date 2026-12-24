#!/usr/bin/env node
// Local server for the Open Ai Ultimate workbench.
// It binds to 127.0.0.1, has no sign-in, keeps no database and no log of
// requests. Do not expose it to a network. SPDX-License-Identifier: Apache-2.0

import http from "node:http";
import { readFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { runEngine, VERSION } from "./engine.mjs";
import { modelFromEnv } from "./model.mjs";

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, "..");
const workbenchPath = path.join(root, "workbench", "open-ai-ultimate-workbench.html");
const host = process.env.HOST || "127.0.0.1";
const port = Number(process.env.PORT || 8787);
const bodyLimit = 256 * 1024;

const adapter = modelFromEnv(process.env);
const options = adapter ? { model: (args) => adapter.generate(args) } : {};

const htmlHeaders = {
  "content-type": "text/html; charset=utf-8",
  "cache-control": "no-store",
  "x-content-type-options": "nosniff",
  "referrer-policy": "no-referrer",
  "content-security-policy":
    "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'",
};

function sendJson(res, status, payload) {
  const body = JSON.stringify(payload);
  res.writeHead(status, {
    "content-type": "application/json; charset=utf-8",
    "cache-control": "no-store",
    "x-content-type-options": "nosniff",
  });
  res.end(body);
}

function readBody(req) {
  return new Promise((resolve, reject) => {
    const chunks = [];
    let size = 0;
    req.on("data", (chunk) => {
      size += chunk.length;
      if (size > bodyLimit) {
        reject(new Error("too_large"));
        req.destroy();
        return;
      }
      chunks.push(chunk);
    });
    req.on("end", () => resolve(Buffer.concat(chunks).toString("utf8")));
    req.on("error", () => reject(new Error("read_failed")));
  });
}

const server = http.createServer(async (req, res) => {
  const url = new URL(req.url || "/", `http://${host}:${port}`);
  const route = url.pathname;

  if (req.method === "GET" && (route === "/" || route === "/index.html" || route === "/workbench/open-ai-ultimate-workbench.html")) {
    try {
      const html = readFileSync(workbenchPath, "utf8");
      res.writeHead(200, htmlHeaders);
      res.end(html);
    } catch {
      res.writeHead(500, { "content-type": "text/plain; charset=utf-8" });
      res.end("The workbench file is missing. Run: npm run build:workbench");
    }
    return;
  }

  if (req.method === "GET" && route === "/api/health") {
    sendJson(res, 200, {
      ok: true,
      version: VERSION,
      modelConfigured: Boolean(adapter),
      modelName: adapter ? adapter.name : null,
    });
    return;
  }

  if (req.method === "POST" && route === "/api/request") {
    let text;
    try {
      text = await readBody(req);
    } catch (e) {
      const tooLarge = e && e.message === "too_large";
      sendJson(res, tooLarge ? 413 : 400, {
        error: tooLarge ? "The request body is too large." : "The request body could not be read.",
      });
      return;
    }
    let parsed;
    try {
      parsed = JSON.parse(text);
    } catch {
      sendJson(res, 400, { error: "The request body must be JSON." });
      return;
    }
    const answer = await runEngine(parsed, options);
    sendJson(res, 200, answer);
    return;
  }

  if (route === "/api/health" || route === "/api/request") {
    sendJson(res, 405, { error: "Method not allowed." });
    return;
  }

  res.writeHead(404, { "content-type": "text/plain; charset=utf-8" });
  res.end("Not found.");
});

server.listen(port, host, () => {
  const address = `http://${host}:${port}`;
  process.stdout.write(`Open Ai Ultimate workbench: ${address}\n`);
  if (adapter) {
    process.stdout.write(`Model configured: ${adapter.name} at ${adapter.baseUrl}\n`);
    process.stdout.write("With a hosted model, your task and material leave your computer.\n");
  } else {
    process.stdout.write("No model configured. Exact tools work; other tasks hold at gate 5.\n");
    process.stdout.write("Set PUREWHOLE_BASE_URL and PUREWHOLE_MODEL to connect one.\n");
  }
});

function shutdown() {
  server.close(() => process.exit(0));
  setTimeout(() => process.exit(0), 1000).unref();
}
process.on("SIGINT", shutdown);
process.on("SIGTERM", shutdown);
