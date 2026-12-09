const CACHE_NAME = "mergulho-c-compiler-v1";
const NETWORK_IDLE_MS = 25_000;
const PART_BYTES = 1024 * 1024;
const PARALLEL_PARTS = 3;

class AssetError extends Error {
  constructor(code, status) {
    super(code);
    this.code = code;
    this.status = status;
  }
}

async function readBytes(response, bytes, start, end, progress = () => {}) {
  if (!response.body) throw new AssetError("integrity");
  const reader = response.body.getReader();
  let offset = start;
  try {
    for (let chunk; !(chunk = await reader.read()).done;) {
      if (offset + chunk.value.length > end) throw new AssetError("integrity");
      bytes.set(chunk.value, offset);
      offset += chunk.value.length;
      progress(offset - start);
    }
  } catch (error) {
    void reader.cancel().catch(() => {});
    throw error;
  } finally {
    reader.releaseLock();
  }
  if (offset !== end) throw new AssetError("integrity");
}

async function verifyBytes(bytes, asset) {
  const hash = new Uint8Array(await crypto.subtle.digest("SHA-256", bytes));
  const hex = Array.from(hash, (byte) => byte.toString(16).padStart(2, "0")).join("");
  if (hex !== asset.sha256) throw new AssetError("integrity");
}

async function transfer(fetcher, url, bytes, { start, end, retry, progress, signal }) {
  const controller = new AbortController();
  const partial = end - start < bytes.length;
  const abort = () => controller.abort();
  if (signal?.aborted) abort();
  signal?.addEventListener("abort", abort, { once: true });
  let timer;
  const resetTimeout = () => {
    clearTimeout(timer);
    timer = setTimeout(() => controller.abort(), NETWORK_IDLE_MS);
  };
  resetTimeout();
  try {
    const headers = partial ? { Range: `bytes=${start}-${end - 1}` } : undefined;
    const response = await fetcher(url, {
      cache: retry ? "reload" : "default", signal: controller.signal, headers,
      credentials: "omit", referrerPolicy: "no-referrer",
    });
    if (!response.ok) {
      void response.body?.cancel().catch(() => {});
      throw new AssetError("http", response.status);
    }
    if (response.status === 200 && start === 0) {
      end = bytes.length; // Hosts without Range support can return the complete file.
    } else if (!partial || response.status !== 206 ||
      response.headers.get("Content-Range") !== `bytes ${start}-${end - 1}/${bytes.length}`) {
      void response.body?.cancel().catch(() => {});
      throw new AssetError("integrity");
    }
    resetTimeout();
    await readBytes(response, bytes, start, end, (loaded) => {
      resetTimeout();
      progress(loaded);
    });
    return end;
  } catch (error) {
    if (controller.signal.aborted) throw new AssetError("timeout");
    if (error instanceof AssetError) throw error;
    throw new AssetError("network");
  } finally {
    clearTimeout(timer);
    signal?.removeEventListener("abort", abort);
  }
}

async function download(fetcher, url, asset, report) {
  const bytes = new Uint8Array(asset.bytes);
  const controller = new AbortController();
  const parts = new Map();
  let received = 0;
  const update = (start, loaded, retry, force = false) => {
    received += loaded - (parts.get(start) ?? 0);
    parts.set(start, loaded);
    report(received, retry, force);
  };
  const fetchPart = async (start, end, forceRetry = false) => {
    const get = async (retry) => {
      const target = new URL(url);
      if (retry) {
        target.searchParams.set("retry", Date.now());
        update(start, 0, true, true);
      }
      const limit = await transfer(fetcher, target, bytes, { start, end, retry,
        signal: controller.signal, progress: (loaded) => update(start, loaded, retry) });
      if (start === 0 && limit === bytes.length) await verifyBytes(bytes, asset);
      return limit;
    };
    if (forceRetry) return get(true);
    try {
      return await get(false);
    } catch (error) {
      if (controller.signal.aborted || error.status === 404 || error.status === 410) throw error;
      return get(true);
    }
  };

  // Primeiro confirme que a hospedagem respeita Range antes de pedir outros trechos.
  let next = await fetchPart(0, Math.min(PART_BYTES, bytes.length));
  if (next === bytes.length) return bytes;
  const fetchRemaining = async () => {
    while (next < bytes.length) {
      const start = next;
      next = Math.min(start + PART_BYTES, bytes.length);
      await fetchPart(start, next);
    }
  };
  try {
    await Promise.all(Array.from({ length: PARALLEL_PARTS }, fetchRemaining));
  } catch (error) {
    controller.abort();
    throw error;
  }
  try {
    await verifyBytes(bytes, asset);
  } catch (error) {
    // O checksum cobre o arquivo inteiro. Refaça a transferência se os trechos não coincidirem.
    if (!(error instanceof AssetError)) throw error;
    parts.clear();
    received = 0;
    await fetchPart(0, bytes.length, true);
  }
  return bytes;
}

function gzipStream(bytes) {
  return new Blob([bytes]).stream().pipeThrough(new DecompressionStream("gzip"));
}

async function readCached(response, asset) {
  const mirror = response.headers.get("X-Compiler-Mirror");
  const metadata = mirror ? asset.raw : asset;
  if (!metadata || !response.body) throw new AssetError("integrity");
  const body = mirror === "gzip"
    ? new Response(response.body.pipeThrough(new DecompressionStream("gzip")))
    : response;
  const bytes = new Uint8Array(metadata.bytes);
  await readBytes(body, bytes, 0, bytes.length);
  await verifyBytes(bytes, metadata);
  return { bytes, raw: Boolean(mirror) };
}

function cacheResponse({ bytes, raw }) {
  if (!raw) return new Response(bytes);
  if (!globalThis.CompressionStream) return new Response(bytes, { headers: { "X-Compiler-Mirror": "raw" } });
  return new Response(new Blob([bytes]).stream().pipeThrough(new CompressionStream("gzip")), {
    headers: { "X-Compiler-Mirror": "gzip" },
  });
}

export function compilerFetch(fetcher, base, files, notify, cacheStorage = globalThis.caches, mirrors = []) {
  const total = Object.values(files).reduce((sum, file) => sum + file.bytes, 0);
  const fileCount = Object.keys(files).length;
  const received = new Map();
  const ready = new Set();
  let finished = false;
  let cachePromise;
  let lastUpdate = -Infinity;
  const report = (file, bytes, retry = false, force = false) => {
    received.set(file, bytes);
    const now = performance.now();
    if (!force && now - lastUpdate < 100) return;
    lastUpdate = now;
    const loaded = [...received.values()].reduce((sum, value) => sum + value, 0);
    notify({ kind: "download", loaded, total, file, retry });
  };

  async function retrieve(url, asset, name) {
    const file = name + ".gz";
    url.searchParams.set("v", asset.sha256.slice(0, 16));
    report(file, 0, false, true);
    let failure;
    try {
      return { bytes: await download(fetcher, url, asset, (loaded, retry, force) => report(file, loaded, retry, force)), raw: false };
    } catch (error) {
      failure = error;
    }
    for (const { source, base: mirror } of asset.raw ? mirrors : []) {
      const bytes = new Uint8Array(asset.raw.bytes);
      let last = -Infinity;
      const progress = (loaded, force = false) => {
        const now = performance.now();
        if (!force && now - last < 100) return;
        last = now;
        notify({ kind: "mirror", file: name, source, loaded, total: bytes.length });
      };
      progress(0, true);
      try {
        await transfer(fetcher, new URL(name, mirror), bytes, { start: 0, end: bytes.length, progress });
        await verifyBytes(bytes, asset.raw);
        return { bytes, raw: true };
      } catch (error) {
        failure = error;
      }
    }
    throw Object.assign(failure, { file, allSources: Boolean(asset.raw && mirrors.length) });
  }

  return async (value, options) => {
    const requestUrl = new URL(value instanceof Request ? value.url : value, base);
    const name = requestUrl.pathname.split("/").at(-1);
    if (!Object.hasOwn(files, name) || ![name, `toolchain/${name}`].some((path) => requestUrl.href === new URL(path, base).href)) {
      return fetcher(value, options);
    }
    const asset = files[name];
    const file = name + ".gz";
    const url = new URL(`toolchain/${file}`, base);
    // Keep one cached response per file and only trust it after checking the build digest.
    const key = url.href;
    cachePromise ??= Promise.resolve().then(() => cacheStorage?.open(CACHE_NAME)).catch(() => undefined);
    const cache = await cachePromise;
    let loaded;
    try {
      const cached = await cache?.match(key);
      if (cached?.ok) loaded = await readCached(cached, asset);
    } catch {
      await cache?.delete(key).catch(() => {});
    }
    if (!loaded) {
      loaded = await retrieve(url, asset, name);
      await cache?.put(key, cacheResponse(loaded)).catch(() => {});
      if (!loaded.raw) report(file, asset.bytes, false, true);
      else received.set(file, asset.bytes);
    } else {
      received.set(file, asset.bytes);
    }
    ready.add(file);
    if (!finished && ready.size === fileCount) {
      finished = true;
      notify({ kind: "initialize" });
    }
    const type = name.endsWith(".wasm") ? "application/wasm" : "application/octet-stream";
    return new Response(loaded.raw ? loaded.bytes : gzipStream(loaded.bytes), {
      headers: { "content-type": type },
    });
  };
}
