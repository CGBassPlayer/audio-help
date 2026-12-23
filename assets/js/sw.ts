/// <reference lib="webworker" />
export {};
declare const self: ServiceWorkerGlobalScope;

// Filled in by layouts/_partials/service-worker.html.
declare const BUILD: string;
declare const PAGES: string[];
declare const ASSETS: string[];
declare const ALIASES: Record<string, string>;

const CACHE = `offline-${BUILD}`;

// A cold request on slow mobile data takes about 2 s; 4 s leaves room for a lost packet without stranding someone mid-show.
const TIMEOUT = 4000;

// Saves whatever is missing, so an interrupted download resumes. Returns whether everything is saved.
async function fill() {
  const cache = await caches.open(CACHE);
  const saved = new Set((await cache.keys()).map((request) => new URL(request.url).pathname));
  const save = async (path: string, isPage: boolean) => {
    if (saved.has(path)) return;
    // GitHub Pages lets browsers reuse a page for 10 minutes, which could be the previous deploy's.
    const response = await fetch(path, { cache: isPage ? "reload" : "default" });
    // The CDN can lag behind a deploy too, and an old page would ask for CSS this cache does not have.
    if (!response.ok || (isPage && !(await response.clone().text()).includes(BUILD))) throw new Error(path);
    await cache.put(path, response);
  };
  const results = await Promise.allSettled([...ASSETS.map((path) => save(path, false)), ...PAGES.map((path) => save(path, true))]);
  return results.every((result) => result.status === "fulfilled");
}

let filling: Promise<unknown> | undefined;
const topUp = () => (filling ??= fill().catch(() => {}).finally(() => (filling = undefined)));

// Storage can be blocked or evicted; that must never stop a page from loading.
const saved = (path: string) => caches.match(path, { cacheName: CACHE }).catch(() => undefined);

async function page(request: Request) {
  const path = new URL(request.url).pathname.replace(/\/?$/, "/");
  const copy = await saved(ALIASES[path] ?? path);
  // "no-cache" skips the browser's 10-minute copy. "manual" lets the browser follow redirects itself, as navigations require.
  const network = fetch(request.url, { cache: "no-cache", redirect: "manual" });
  if (!copy) return network.catch(async () => (await saved("/offline/")) ?? Response.error());
  // Waits for the whole body, because a connection can also hang halfway through a page.
  const current = network.then(async (response) => {
    await response.clone().arrayBuffer();
    return response.status >= 500 ? copy : response;
  });
  const timeout = new Promise<Response>((resolve) => setTimeout(resolve, TIMEOUT, copy));
  return Promise.race([current, timeout]).catch(() => copy);
}

async function asset(event: FetchEvent, path: string) {
  const copy = await saved(path);
  if (copy) return copy;
  const response = await fetch(event.request);
  if (response.ok) {
    const viewed = response.clone();
    event.waitUntil(caches.open(CACHE).then((cache) => cache.put(path, viewed)).catch(() => {}));
  }
  return response;
}

self.addEventListener("install", (event) => {
  event.waitUntil(
    (async () => {
      // With holes, the previous complete copy stays in use and the browser retries on the next visit.
      // A first visit has nothing to fall back on, so it keeps what it got and tops up later.
      if (!(await fill()) && self.registration.active) throw new Error("incomplete");
      await self.skipWaiting();
    })(),
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    (async () => {
      for (const name of await caches.keys()) if (name !== CACHE) await caches.delete(name);
      await self.clients.claim();
    })(),
  );
});

self.addEventListener("fetch", (event) => {
  const { request } = event;
  const { origin, pathname } = new URL(request.url);
  if (request.method !== "GET" || origin !== self.location.origin) return;
  if (request.mode === "navigate") {
    const response = page(request);
    event.respondWith(response);
    event.waitUntil(response.then(topUp));
  } else if (ASSETS.includes(pathname) || request.destination === "image") {
    event.respondWith(asset(event, pathname));
  }
});
