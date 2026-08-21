// Offline support that still shows updates immediately.
// Strategy: network-first (always try the live version), fall back to cache only when offline.
const CACHE = 'randomizer-v2';
const ASSETS = ['.', 'index.html', 'manifest.json',
  'icons/icon-192.png', 'icons/icon-512.png', 'icons/icon-180.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).catch(()=>{}));
  self.skipWaiting();
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
  );
  self.clients.claim();
});

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith(
    // Try the network first so changes appear right away.
    fetch(e.request).then(res => {
      const copy = res.clone();
      caches.open(CACHE).then(c => c.put(e.request, copy)).catch(()=>{});
      return res;
    }).catch(() =>
      // Offline: serve the saved copy (or the app shell for navigations).
      caches.match(e.request).then(hit => hit || caches.match('index.html'))
    )
  );
});
