import assert from "node:assert/strict";
import { createHash, randomBytes } from "node:crypto";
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
  assert.equal(updates.findLast(({ kind }) => kind === "download").loaded, compressed.length);
  assert.equal(updates.at(-1).kind, "initialize");
  assert.equal(await (await load(url)).text(), "compiler content");
  assert.equal(calls.length, 2);
});

test("a broken segment is retried without downloading the completed segments again", async () => {
  const source = randomBytes(3 * 1024 * 1024);
  const archive = gzipSync(source);
  const files = { [file]: { bytes: archive.length, sha256: createHash("sha256").update(archive).digest("hex") } };
  const calls = [];
  const updates = [];
  const load = compilerFetch(async (request, options) => {
    const part = options.headers.Range;
    const [, start, end] = /^bytes=(\d+)-(\d+)$/.exec(part).map(Number);
    calls.push({ part, retry: request.searchParams.has("retry") });
    const content = archive.subarray(start, end + 1);
    const body = start === 1024 * 1024 && options.cache !== "reload" ? content.subarray(0, 512) : content;
    return new Response(body, {
      status: 206, headers: { "Content-Range": `bytes ${start}-${end}/${archive.length}` },
    });
  }, base, files, (event) => updates.push(event));
  const response = await load(url);
  assert.deepEqual(Buffer.from(await response.arrayBuffer()), source);
  assert.equal(calls.length, 5);
  const failed = calls.filter(({ part }) => part.startsWith("bytes=1048576-"));
  assert.deepEqual(failed.map(({ retry }) => retry), [false, true]);
  assert.ok(updates.some(({ retry, loaded }) => retry && loaded >= 1024 * 1024));
});

test("a host that ignores Range can still return a validated complete archive", async () => {
  const source = randomBytes(1024 * 1024);
  const archive = gzipSync(source);
  const files = { [file]: { bytes: archive.length, sha256: createHash("sha256").update(archive).digest("hex") } };
  const calls = [];
  const load = compilerFetch(async (_, options) => {
    calls.push(options.headers.Range);
    return new Response(archive);
  }, base, files, () => {});
  assert.deepEqual(Buffer.from(await (await load(url)).arrayBuffer()), source);
  assert.deepEqual(calls, ["bytes=0-1048575"]);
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

test("a blocked site download and an invalid first mirror fall through to the verified second mirror", async () => {
  const source = Buffer.from("compiler content");
  const files = { [file]: { ...manifest[file],
    raw: { bytes: source.length, sha256: createHash("sha256").update(source).digest("hex") },
  } };
  const mirrors = [
    { source: "First mirror", base: "https://one.example.test/" },
    { source: "Second mirror", base: "https://two.example.test/" },
  ];
  let cached;
  const updates = [];
  const requests = [];
  const storage = {
    open: async () => ({
      match: async () => cached?.clone(),
      put: async (_, response) => { cached = new Response(await response.arrayBuffer(), { headers: response.headers }); },
    }),
  };
  const load = compilerFetch(async (request, options) => {
    requests.push(request.hostname);
    assert.equal(options.credentials, "omit");
    if (request.hostname === "example.test") return new Response("", { status: 404 });
    if (request.hostname === "one.example.test") return new Response(Buffer.alloc(source.length));
    return new Response(source);
  }, base, files, (event) => updates.push(event), storage, mirrors);

  const bundledUrl = new URL(file, base);
  const response = await load(bundledUrl);
  assert.equal(await response.text(), "compiler content");
  assert.equal(response.headers.get("content-type"), "application/wasm");
  assert.deepEqual(requests, ["example.test", "one.example.test", "two.example.test"]);
  assert.deepEqual(updates.filter(({ kind }) => kind === "mirror").map(({ source }) => source),
    ["First mirror", "Second mirror"]);
  assert.equal(await (await load(bundledUrl)).text(), "compiler content");
  assert.equal(requests.length, 3);
});

test("a failure from every configured source is reported as such", async () => {
  const files = { [file]: { ...manifest[file], raw: manifest[file] } };
  const load = compilerFetch(async () => new Response("", { status: 404 }), base, files, () => {}, undefined, [
    { source: "First mirror", base: "https://one.example.test/" },
    { source: "Second mirror", base: "https://two.example.test/" },
  ]);
  await assert.rejects(load(url), { code: "http", status: 404, file: `${file}.gz`, allSources: true });
});
