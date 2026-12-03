const prefix = "piscina-c-";
const version = "__VERSION__";
const assets = __ASSETS__;
const cacheName = prefix + version;
const toolchain = new URL("toolchain/", self.registration.scope).href;

self.addEventListener("install", (event) => {
  event.waitUntil(caches.open(cacheName).then((cache) => cache.addAll(assets)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (event) => {
  event.waitUntil((async () => {
    for (const cache of await caches.keys()) {
      if (cache.startsWith(prefix) && cache !== cacheName) await caches.delete(cache);
    }
    await self.clients.claim();
  })());
});
async function cached(request) {
  try {
    return await (await caches.open(cacheName)).match(request);
  } catch {
    return undefined;
  }
}

self.addEventListener("fetch", (event) => {
  const request = event.request;
  if (request.method !== "GET" || !request.url.startsWith(self.registration.scope)) return;
  // The compiler worker validates and caches the compressed assets.
  if (request.url.startsWith(toolchain) && new URL(request.url).pathname.endsWith(".gz")) return;
  event.respondWith((async () => {
    if (request.mode === "navigate") {
      try {
        return await fetch(request);
      } catch {
        return (await cached(request)) || (await cached("index.html")) || Response.error();
      }
    }
    return (await cached(request)) || fetch(request);
  })());
});
