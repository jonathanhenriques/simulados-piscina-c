const CACHE_NAME = "mergulho-c-compiler-v1";
const NETWORK_IDLE_MS = 25_000;

class AssetError extends Error {
  constructor(code, status) {
    super(code);
    this.code = code;
    this.status = status;
  }
}

async function checkedBytes(response, asset, progress = () => {}) {
  if (!response.ok) throw new AssetError("http", response.status);
  if (!response.body) throw new AssetError("integrity");
  const reader = response.body.getReader();
  const bytes = new Uint8Array(asset.bytes);
  let offset = 0;
  try {
    for (let chunk; !(chunk = await reader.read()).done;) {
      if (offset + chunk.value.length > bytes.length) throw new AssetError("integrity");
      bytes.set(chunk.value, offset);
      offset += chunk.value.length;
      progress(offset);
    }
  } catch (error) {
    void reader.cancel().catch(() => {});
    throw error;
  } finally {
    reader.releaseLock();
  }
  if (offset !== bytes.length) throw new AssetError("integrity");
  const hash = new Uint8Array(await crypto.subtle.digest("SHA-256", bytes));
  const hex = Array.from(hash, (byte) => byte.toString(16).padStart(2, "0")).join("");
  if (hex !== asset.sha256) throw new AssetError("integrity");
  return bytes;
}

async function download(fetcher, url, asset, retry, progress) {
  const controller = new AbortController();
  let timer;
  const resetTimeout = () => {
    clearTimeout(timer);
    timer = setTimeout(() => controller.abort(), NETWORK_IDLE_MS);
  };
  resetTimeout();
  try {
    const response = await fetcher(url, { cache: retry ? "reload" : "default", signal: controller.signal });
    if (!response.ok) void response.body?.cancel().catch(() => {});
    return await checkedBytes(response, asset, (bytes) => {
      resetTimeout();
      progress(bytes);
    });
  } catch (error) {
    if (controller.signal.aborted) throw new AssetError("timeout");
    if (error instanceof AssetError) throw error;
    throw new AssetError("network");
  } finally {
    clearTimeout(timer);
  }
}

export function compilerFetch(fetcher, base, files, notify, cacheStorage = globalThis.caches) {
  const total = Object.values(files).reduce((sum, file) => sum + file.bytes, 0);
  const received = new Map();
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

  return async (value, options) => {
    const url = new URL(value instanceof Request ? value.url : value, base);
    const name = url.pathname.split("/").at(-1);
    if (!Object.hasOwn(files, name) || url.href !== new URL(`toolchain/${name}`, base).href) {
      return fetcher(value, options);
    }
    const asset = files[name];
    const file = name + ".gz";
    url.pathname += ".gz";
    // Keep one cached response per file and only trust it after checking the build digest.
    const key = url.href;
    cachePromise ??= Promise.resolve().then(() => cacheStorage?.open(CACHE_NAME)).catch(() => undefined);
    const cache = await cachePromise;
    let bytes;
    try {
      const cached = await cache?.match(key);
      if (cached) bytes = await checkedBytes(cached, asset);
    } catch {
      await cache?.delete(key).catch(() => {});
    }
    if (!bytes) {
      url.searchParams.set("v", asset.sha256.slice(0, 16));
      report(file, 0, false, true);
      try {
        bytes = await download(fetcher, url, asset, false, (loaded) => report(file, loaded));
      } catch {
        report(file, 0, true, true);
        // A fresh URL also avoids a bad entry in a previous service worker.
        url.searchParams.set("retry", Date.now());
        try {
          bytes = await download(fetcher, url, asset, true, (loaded) => report(file, loaded, true));
        } catch (error) {
          throw Object.assign(error, { file });
        }
      }
      await cache?.put(key, new Response(bytes)).catch(() => {});
      report(file, asset.bytes, false, true);
    } else {
      received.set(file, asset.bytes);
    }
    const type = name.endsWith(".wasm") ? "application/wasm" : "application/octet-stream";
    return new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream("gzip")), {
      headers: { "content-type": type },
    });
  };
}
