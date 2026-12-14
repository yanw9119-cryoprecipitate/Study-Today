/* StudyToday service worker.
   Pages (index.html and the shell): network first with a 3 s timeout, so updates and the update badge see the live site but a weak connection falls back to the saved copy quickly.
   Big content files (content/, search/, comms/img/): saved copy first, refreshed quietly in the background, so a 2 MB note is not downloaded again on mobile data.
   "Save offline" in Settings stores every note and card file. */
const C = 'studytoday-v1';
const BIG = /\/(content|search|comms\/img)\//;
self.addEventListener('install', e => { self.skipWaiting(); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin || r.headers.has('range') || u.search.includes('vcheck')) return;
  e.respondWith((async () => {
    const cache = await caches.open(C);
    if (BIG.test(u.pathname)) {
      const hit = await cache.match(r, { ignoreSearch: true });
      const refresh = fetch(r).then(res => { if (res && res.status === 200) cache.put(r, res.clone()); return res; });
      if (hit) { e.waitUntil(refresh.catch(() => {})); return hit; }
      try { return await refresh; } catch (err) { return new Response('Offline and not saved yet.', { status: 503, statusText: 'Offline' }); }
    }
    try {
      const res = await Promise.race([fetch(r), new Promise((_, rej) => setTimeout(() => rej(new Error('slow')), 3000))]);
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
