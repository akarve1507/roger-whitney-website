#!/usr/bin/env python3
"""Copy Roger Whitney's original website into data/original-site.

Run from the project folder:  python3 scripts/copy_site.py
Run it again to resume. It needs no extra packages.
"""
import argparse, csv, hashlib, time, urllib.error, urllib.robotparser
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote, urldefrag, urljoin, urlsplit
from urllib.request import Request, urlopen

AGENT = "WhitneySiteArchive/1.0"
MEDIA = {".mp3", ".mp4", ".m4a", ".m4v", ".mov", ".wav", ".avi"}


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found = []
        self.base = None

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if value and tag == "base" and name == "href":
                self.base = value
            elif value and name in ("href", "src", "background", "data"):
                self.found.append(value)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", default="https://eli.sdsu.edu/")
    ap.add_argument("--hosts", default="eli.sdsu.edu,www.eli.sdsu.edu")
    ap.add_argument("--out", default="data/original-site")
    ap.add_argument("--delay", type=float, default=0.5, help="seconds between requests")
    ap.add_argument("--max-mb", type=float, default=45, help="skip files larger than this")
    ap.add_argument("--media", action="store_true", help="also copy lecture audio and video")
    ap.add_argument("--limit", type=int, default=50000)
    a = ap.parse_args()

    hosts, first = set(a.hosts.split(",")), urlsplit(a.start)
    root = f"{first.scheme}://{first.netloc}"
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)

    robots = urllib.robotparser.RobotFileParser()
    try:
        with urlopen(Request(root + "/robots.txt", headers={"User-Agent": AGENT}), timeout=30) as r:
            robots.parse(r.read().decode("utf-8", "replace").splitlines())
    except urllib.error.HTTPError:
        robots.parse([])

    def clean(url):
        p = urlsplit(urldefrag(url)[0])
        if p.scheme not in ("http", "https") or p.netloc.lower() not in hosts or p.query:
            return None
        return root + quote(unquote(p.path or "/"), safe="/~:@!$&'()*+,;=")

    queue, seen, rows = [clean(a.start)], set(), []
    while queue and len(seen) < a.limit:
        url = queue.pop(0)
        if url in seen:
            continue
        seen.add(url)
        rel = unquote(urlsplit(url).path).lstrip("/")
        if not rel or rel.endswith("/"):
            rel += "index.html"
        path = (out / rel).resolve()
        if out not in path.parents:
            continue
        if path.suffix.lower() in MEDIA and not a.media:
            rows.append((url, "skipped: media", "", ""))
            continue
        if not robots.can_fetch(AGENT, url):
            rows.append((url, "skipped: robots.txt", "", ""))
            continue
        real, kind = url, ""
        if path.is_file():
            body, status = path.read_bytes(), "already copied"
        else:
            time.sleep(a.delay)
            try:
                with urlopen(Request(url, headers={"User-Agent": AGENT}), timeout=60) as r:
                    real, kind = r.geturl(), r.headers.get("Content-Type", "")
                    if clean(real) is None:
                        rows.append((url, "skipped: leaves the site", "", ""))
                        continue
                    if clean(real) != url:
                        rows.append((url, "redirect to " + real, "", ""))
                        queue.append(clean(real))
                        continue
                    body = r.read(int(a.max_mb * 1e6) + 1)
            except Exception as e:
                rows.append((url, f"failed: {e}", "", ""))
                continue
            if len(body) > a.max_mb * 1e6:
                rows.append((url, "skipped: too large", "", ""))
                continue
            try:
                if path.is_dir():
                    path = path / "index.html"
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(body)
            except OSError as e:
                rows.append((url, f"failed: {e}", "", ""))
                continue
            status = "copied"
        rows.append((url, status, len(body), hashlib.sha256(body).hexdigest()))
        if "html" in kind or path.suffix.lower() in (".html", ".htm"):
            links = Links()
            links.feed(body.decode("utf-8", "replace"))
            base = urljoin(real, links.base or "")
            for link in links.found:
                try:
                    nxt = clean(urljoin(base, link.strip()))
                except ValueError:
                    continue
                if nxt and nxt not in seen:
                    queue.append(nxt)
        if len(seen) % 50 == 0:
            print(len(seen), "checked,", len(queue), "waiting", flush=True)

    with open(out / "manifest.csv", "w", newline="") as f:
        csv.writer(f).writerows([("url", "status", "bytes", "sha256"), *rows])
    count = lambda s: sum(r[1].startswith(s) for r in rows)
    print(f"Done. {count('copied') + count('already')} files, {count('skipped')} skipped, {count('failed')} failed. See {out / 'manifest.csv'}")


if __name__ == "__main__":
    main()
