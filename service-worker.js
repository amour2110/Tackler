/* service-worker.js - simple cache-first PWA service worker */
const CACHE_NAME = 'tasktackler-v1';
const PRECACHE_URLS = [
  '/', '/index.html', '/style.css', '/app.js', '/manifest.json', '/offline.html'
];

self.addEventListener('install', event => {
  self.skipWaiting();
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => cache.addAll(PRECACHE_URLS))
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys => Promise.all(keys.map(k => {
      if(k !== CACHE_NAME) return caches.delete(k);
    }))).then(()=> self.clients.claim())
  );
});

self.addEventListener('fetch', event => {
  const req = event.request;
  const url = new URL(req.url);

  // Try network first for API-like requests (none here) else cache-first for assets
  if(req.method !== 'GET') return;

  // Offline fallback for navigation
  if(req.mode === 'navigate'){
    event.respondWith(
      fetch(req).then(res => {
        const clone = res.clone();
        caches.open(CACHE_NAME).then(c => c.put(req, clone));
        return res;
      }).catch(()=> caches.match('/offline.html'))
    );
    return;
  }

  // For other GETs: cache-first
  event.respondWith(
    caches.match(req).then(cached => cached || fetch(req).then(networkRes => {
      if(!networkRes || networkRes.status !== 200) return networkRes;
      const copy = networkRes.clone();
      caches.open(CACHE_NAME).then(c => c.put(req, copy));
      return networkRes;
    }).catch(()=> caches.match('/offline.html')))
  );
});
