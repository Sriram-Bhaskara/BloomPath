// BloomPath offline service worker
// Strategy: cache-first for the single-file app, with a safe update path.
// Bump CACHE_VERSION on any index.html change so clients refresh.

const CACHE_VERSION = 'bloompath-v11';
const CORE_ASSETS = [
  './',
  './index.html',
  './assets/fonts/nunito-latin.woff2',
  './assets/fonts/OpenDyslexic-Regular.woff',
  './assets/fonts/pacifico-latin.woff2'
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_VERSION).then(cache => cache.addAll(CORE_ASSETS)).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys =>
      Promise.all(keys.filter(k => k !== CACHE_VERSION).map(k => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', event => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  event.respondWith((async () => {
    const cached = await caches.match(req, { ignoreSearch: true });
    if (cached) {
      fetch(req).then(res => {
        if (res && res.ok) {
          caches.open(CACHE_VERSION).then(cache => cache.put(req, res.clone()));
        }
      }).catch(() => {});
      return cached;
    }
    try {
      const res = await fetch(req);
      if (res && res.ok && (url.pathname === '/' || url.pathname.endsWith('/index.html'))) {
        const cache = await caches.open(CACHE_VERSION);
        cache.put(req, res.clone());
      }
      return res;
    } catch (e) {
      const fallback = await caches.match('./index.html');
      if (fallback) return fallback;
      return new Response('Offline — open BloomPath once while online to cache the app.', { status: 503, headers: { 'Content-Type': 'text/plain' } });
    }
  })());
});
