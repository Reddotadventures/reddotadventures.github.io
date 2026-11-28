"""Mirror the static build of the Franklin site from Netlify into web/.

Follows ./assets/*, root files, and any quoted local path found in HTML/JS/CSS.
Usage: python scripts/mirror_netlify.py [--base URL]
"""
import argparse, re, sys
from pathlib import Path
from urllib.parse import urljoin, urlparse
import requests

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "web"
EXT = r"(?:js|mjs|css|png|jpe?g|webp|gif|svg|ico|avif|woff2?|ttf|otf|mp3|mp4|webm|pdf|json|txt|xml|webmanifest)"
REF = re.compile(r"""["'`(]((?:\.{0,2}/)?[A-Za-z0-9_\-./%]+\.""" + EXT + r""")(?:\?[^"'`)]*)?["'`)]""")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--base", default="https://lambent-liger-2c58b8.netlify.app/")
    base = ap.parse_args().base.rstrip("/") + "/"
    host = urlparse(base).netloc
    s = requests.Session(); s.headers["User-Agent"] = "franklin-mirror/1.0"
    queue = [base, base + "robots.txt", base + "sitemap.xml", base + "favicon.svg", base + "_redirects"]
    seen = set(); saved = []
    while queue:
        url = queue.pop()
        if url in seen: continue
        seen.add(url)
        r = s.get(url, timeout=30)
        if r.status_code != 200: print("skip", r.status_code, url); continue
        path = urlparse(url).path
        if path.endswith("/"): path += "index.html"
        # SPA fallback: a missing file served as index.html is not a real file
        if not path.endswith("index.html") and "text/html" in r.headers.get("content-type", ""):
            print("skip (spa fallback)", url); continue
        dest = OUT / path.lstrip("/")
        dest.parent.mkdir(parents=True, exist_ok=True)
        body = r.content
        if path.endswith("index.html"):  # drop Netlify-injected comment + HUD script
            t = r.text
            t = re.sub(r"<!-- This site is hosted on Netlify.*?-->\n?", "", t, flags=re.S)
            t = re.sub(r"<script[^>]*\.netlify/scripts/hud[^>]*></script>\n?", "", t)
            body = t.encode()
        dest.write_bytes(body); saved.append((path, len(body)))
        if re.search(r"\.(html|js|mjs|css|json|webmanifest)$", path):
            for ref in REF.findall(r.text):
                if ref.startswith(("http", "//")) or "node_modules" in ref: continue
                u = urljoin(url, ref)
                # bundles often reference assets relative to site root
                if urlparse(u).netloc == host: queue.append(u)
                if not ref.startswith((".", "/")): queue.append(urljoin(base, ref))
    for p, n in sorted(saved): print(f"{n:>9}  {p}")
    print(len(saved), "files")

if __name__ == "__main__":
    sys.exit(main())
