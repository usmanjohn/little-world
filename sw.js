// Bump VERSION whenever any file changes, so phones pick up the new copy.
const VERSION = 'littleworld-v1';
const FILES = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(VERSION).then(c => c.addAll(FILES))); self.skipWaiting(); });
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== VERSION).map(k => caches.delete(k)))));
  self.clients.claim();
});
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(r => r || fetch(e.request).then(res => {
    // keep Google Fonts for offline use too
    if (res.ok && /fonts\.(googleapis|gstatic)\.com/.test(e.request.url)) { const c = res.clone(); caches.open(VERSION).then(k => k.put(e.request, c)); }
    return res;
  })));
});
