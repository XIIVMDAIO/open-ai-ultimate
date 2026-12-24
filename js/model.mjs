// Model adapter for any OpenAI-style chat completions route.
// Used by the server and the command line tool. No dependencies.
// SPDX-License-Identifier: Apache-2.0

function trimBaseUrl(url) {
  return url.trim().replace(/\/+$/, "");
}

// Reads PUREWHOLE_BASE_URL and PUREWHOLE_MODEL from the environment.
// Returns null when either is missing.
export function modelFromEnv(env = process.env) {
  const baseUrl = trimBaseUrl(env.PUREWHOLE_BASE_URL || "");
  const modelName = (env.PUREWHOLE_MODEL || "").trim();
  const apiKey = (env.PUREWHOLE_API_KEY || "").trim();
  if (!baseUrl || !modelName) return null;
  const url = baseUrl + "/chat/completions";

  return {
    name: modelName,
    baseUrl,
    async generate({ messages, maxChars }) {
      const controller = new AbortController();
      const timer = setTimeout(() => controller.abort(), 60000);
      try {
        const headers = { "content-type": "application/json" };
        if (apiKey) headers.authorization = "Bearer " + apiKey;
        const maxTokens = Math.min(1024, Math.max(64, Math.ceil(maxChars / 3)));
        const res = await fetch(url, {
          method: "POST",
          headers,
          body: JSON.stringify({
            model: modelName,
            messages,
            max_tokens: maxTokens,
            temperature: 0.2,
            stream: false,
          }),
          signal: controller.signal,
        });
        if (!res.ok) throw new Error("model server returned status " + res.status);
        const data = await res.json();
        const text = data && data.choices && data.choices[0] && data.choices[0].message
          ? data.choices[0].message.content
          : undefined;
        if (typeof text !== "string") throw new Error("model server returned no message content");
        return text;
      } finally {
        clearTimeout(timer);
      }
    },
  };
}
