"""Writes sw.js, which keeps a copy of the game on the tablet. Run this after changing any file."""
import hashlib, json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
files = ['index.html', 'manifest.webmanifest'] + sorted(p.relative_to(root).as_posix() for d in ('js', 'lib', 'fonts', 'icons') for p in (root / d).iterdir() if p.is_file())
h = hashlib.sha256()
for f in files:
    h.update(f.encode() + (root / f).read_bytes())
(root / 'sw.js').write_text('''// Made by tools/update-sw.py. Keeps the whole game on the tablet so it plays without the internet.
const CACHE = 'toymaker-%s';
const FILES = %s;
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, { cache: 'reload' }))))));
// A new version takes over the next time the game is opened. Only this game's old copies are removed.
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('toymaker-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  e.respondWith(caches.open(CACHE).then(async c => (await c.match(e.request, { ignoreSearch: true })) || (e.request.mode === 'navigate' && await c.match('index.html')) || fetch(e.request)));
});
''' % (h.hexdigest()[:10], json.dumps(['./'] + files, indent=2)))
print(len(files), 'files')
