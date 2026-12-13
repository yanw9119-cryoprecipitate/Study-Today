/* StudyToday service worker: network first (so updates and the update badge always see the live site),
   falls back to the saved copy when offline. "Save offline" in Settings stores every note and card file. */
const C = 'studytoday-v1';
self.addEventListener('install', e => { self.skipWaiting(); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin || r.headers.has('range') || u.search.includes('vcheck')) return;
  e.respondWith((async () => {
    const cache = await caches.open(C);
    try {
      const res = await Promise.race([fetch(r), new Promise((_, rej) => setTimeout(() => rej(new Error('slow')), 6000))]);
      if (res && res.status === 200) cache.put(r, res.clone());
      return res;
    } catch (err) {
      const hit = await cache.match(r, { ignoreSearch: true });
      if (hit) return hit;
      if (r.mode === 'navigate') { const idx = await cache.match(new URL('./', location.href).href, { ignoreSearch: true }) || await cache.match('index.html', { ignoreSearch: true }); if (idx) return idx; }
      return new Response('Offline and not saved yet.', { status: 503, statusText: 'Offline' });
    }
  })());
});
