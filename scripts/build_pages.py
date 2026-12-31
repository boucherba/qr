#!/usr/bin/env python3
"""Build a static GitHub Pages site with the real public URL in HTML metadata."""
import argparse
from html import escape
from pathlib import Path
from shutil import copyfile
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
ASSETS = (
    "style.css", "app.js", "jsQR.js", "LICENSE-jsQR.txt", "demo-qr.json",
    "favicon.ico", "favicon.png", "apple-touch-icon.png", "og-image.png"
)
PLACEHOLDER = "https://qr-noir.invalid/"

def build(base_url: str, output: Path) -> None:
    u = urlsplit(base_url.strip())
    if u.scheme != "https" or not u.hostname or u.username or u.password or u.query or u.fragment or u.hostname.endswith(".invalid"):
        raise ValueError("Indiquez l'URL HTTPS publique de votre GitHub Pages, sans paramètre ni fragment.")
    base_url = base_url.strip().rstrip("/") + "/"
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    if html.count(PLACEHOLDER) != 5:
        raise ValueError("Les cinq références à l'URL de publication sont introuvables dans index.html.")
    html = html.replace(PLACEHOLDER, escape(base_url, quote=True))
    output.mkdir(parents=True, exist_ok=True)
    (output / "index.html").write_text(html, encoding="utf-8")
    for filename in ASSETS:
        copyfile(ROOT / filename, output / filename)
    (output / ".nojekyll").touch()
    print(f"Site préparé : {base_url} → {output}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--output", type=Path, default=ROOT / "_site")
    args = parser.parse_args()
    build(args.base_url, args.output)
