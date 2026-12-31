// Keeps a copy of the app on the phone, so that it opens without internet. Newest file first, the saved copy if nothing answers.
const FILES = ["index.html", "style.css", "app.js", "manifest.json", "icon.png"];
self.addEventListener("install", e => { self.skipWaiting(); e.waitUntil(caches.open("kharcha").then(c => c.addAll(FILES.map(f => new Request(f, { cache: "reload" }))))); });
self.addEventListener("activate", e => e.waitUntil(self.clients.claim()));
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET" || !e.request.url.startsWith(self.registration.scope)) return;
  e.respondWith(fetch(e.request, { cache: "no-store" })
    .then(r => { if (r.ok) { const copy = r.clone(); caches.open("kharcha").then(c => c.put(e.request, copy)); } return r; })
    .catch(() => caches.match(e.request, { ignoreSearch: true }).then(r => r || caches.match("index.html"))));
});
