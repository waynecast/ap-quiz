// Offline support: network-first for the app files so updates show up, cache fallback when offline.
const CACHE = "apq-v24";
const FILES = ["./", "index.html", "questions.json", "manifest.webmanifest", "icon.svg", "icon-180.png", "icon-512.png", "img/skull.jpg", "img/spine.jpg", "img/girdle.jpg", "img/scapula.jpg", "img/humerus.jpg", "img/forearm.jpg", "img/hand.jpg", "img/pelvis.jpg", "img/femur.jpg", "img/leg.jpg", "img/foot.jpg", "story.html", "stories/index.json", "tabs.js", "schedule.json", "diagrams.html", "diagrams.json", "img/clean/pelvis.jpg", "img/clean/scapula.jpg", "img/clean/leg.jpg", "img/clean/humerus.jpg"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, {cache: "reload"})))).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  // revalidate app files with the server every time, so a new version shows on the next open
  // (GitHub Pages lets browsers reuse a copy for 10 minutes otherwise); audio range requests pass through
  const url = new URL(e.request.url);
  const fresh = url.origin === location.origin && !e.request.headers.has("range");
  e.respondWith(
    (fresh ? fetch(e.request.url, {cache: "no-cache", credentials: "same-origin"}) : fetch(e.request)).then(res => {
      if (res.status === 200) {
        const copy = res.clone();
        caches.open(CACHE).then(c => c.put(e.request, copy));
      }
      return res;
    }).catch(() => caches.match(e.request).then(r => r || caches.match("index.html")))
  );
});
