import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import test from "node:test";
import { gzipSync } from "node:zlib";
import { compilerFetch } from "../web/compiler-assets.js";

const base = "https://example.test/projeto/compile.worker.js";
const file = "llvm.core.wasm";
const url = new URL(`toolchain/${file}`, base);
const compressed = gzipSync("compiler content");
const corrupt = Buffer.from(compressed);
corrupt[10] ^= 1;
const manifest = {
  [file]: { bytes: compressed.length, sha256: createHash("sha256").update(compressed).digest("hex") },
};

test("discarding a corrupted 200 from cache and a corrupted network response recovers transparently", async () => {
  let entry = new Response(corrupt);
  const calls = [];
  const updates = [];
  const actions = [];
  const store = {
    open: async () => ({
      match: async () => entry?.clone(),
      delete: async () => { actions.push("delete"); entry = null; },
      put: async (key, response) => { actions.push("put"); entry = response; },
    }),
  };
  const fetcher = async (request, options) => {
    calls.push({ url: request.href, cache: options.cache });
    return new Response(calls.length === 1 ? corrupt : compressed);
  };
  const load = compilerFetch(fetcher, base, manifest, (event) => updates.push(event), store);
  const response = await load(url);
  assert.equal(response.headers.get("content-type"), "application/wasm");
  assert.equal(await response.text(), "compiler content");
  assert.deepEqual(actions, ["delete", "put"]);
  assert.deepEqual(calls.map(({ cache }) => cache), ["default", "reload"]);
  assert.notEqual(calls[0].url, calls[1].url);
  assert.ok(updates.some(({ retry }) => retry));
  assert.equal(updates.at(-1).loaded, compressed.length);
  assert.equal(await (await load(url)).text(), "compiler content");
  assert.equal(calls.length, 2);
});

test("an inaccessible cache still allows downloads and errors retain the HTTP status and file", async () => {
  const store = { open: async () => { throw new Error("Cache blocked"); } };
  let attempts = 0;
  const fetcher = async () => {
    attempts++;
    return attempts === 1 ? new Response(compressed) : new Response("", { status: 503 });
  };
  const load = compilerFetch(fetcher, base, manifest, () => {}, store);
  assert.equal(await (await load(url)).text(), "compiler content");
  await assert.rejects(load(url), { code: "http", status: 503, file: `${file}.gz` });
  assert.equal(attempts, 3);
});
