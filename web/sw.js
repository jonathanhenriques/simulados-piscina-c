const prefix = "piscina-c-";
const version = "__VERSION__";
const assets = __ASSETS__;
const cacheName = prefix + version;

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
self.addEventListener("fetch", (event) => {
  const request = event.request;
  if (request.method !== "GET" || !request.url.startsWith(self.registration.scope)) return;
  event.respondWith((async () => {
    const cache = await caches.open(cacheName);
    if (request.mode === "navigate") {
      try {
        return await fetch(request);
      } catch {
        return (await cache.match(request)) || (await cache.match("index.html")) || Response.error();
      }
    }
    const known = await cache.match(request);
    if (known) return known;
    const response = await fetch(request);
    if (response.ok && new URL(request.url).pathname.includes("/toolchain/")) {
      await cache.put(request, response.clone());
    }
    return response;
  })());
});
