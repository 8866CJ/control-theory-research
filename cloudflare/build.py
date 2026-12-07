"""Mirror the built GitHub Pages site into cloudflare/dist/control-theory-research/.
GitHub Pages runs the Jekyll build; this just copies its output so Cloudflare can serve it."""
import re, pathlib, urllib.request
from urllib.parse import urljoin, urlparse

BASE = "https://8866cj.github.io/control-theory-research/"
OUT = pathlib.Path(__file__).parent / "dist"
seen, queue = set(), [BASE, BASE + "404.html"]
while queue:
    url = queue.pop()
    if url in seen: continue
    seen.add(url)
    try:
        with urllib.request.urlopen(url) as r: body = r.read()
    except urllib.error.HTTPError as e:
        if e.code != 404 or not url.endswith("404.html"): raise
        body = e.read()
    path = urlparse(url).path
    dest = OUT / path.lstrip("/")
    if path.endswith("/"): dest = dest / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(body)
    if dest.suffix in (".html", ".css"):
        for link in re.findall(rb'(?:href|src)="([^"#?]+)', body):
            u = urljoin(url, link.decode())
            if u.startswith(BASE) and u not in seen: queue.append(u)
print(len(seen), "files ->", OUT)
