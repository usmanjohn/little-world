// Bump VERSION whenever any file changes, so phones pick up the new copy.
// Everything the app needs is listed here, so after one visit with internet it works fully offline.
const VERSION = 'littleworld-v4';
const FILES = ['./', './index.html', './voices-uz.js', './voices-ru.js', './voices-en.js', './baloo2.woff2', './manifest.webmanifest', './icon-192.png', './icon-512.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(VERSION).then(c => c.addAll(FILES))); self.skipWaiting(); });
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== VERSION).map(k => caches.delete(k)))));
  self.clients.claim();
});
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then(r => r || fetch(e.request)));
});
