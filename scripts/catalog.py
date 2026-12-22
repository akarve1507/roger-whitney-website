#!/usr/bin/env python3
"""List every saved course document in data/catalog.csv. Run from the project folder."""
import csv, html, re
from pathlib import Path

ROOT = Path("data/original-site")
DOCS = {".pdf", ".html", ".htm", ".ppt", ".pptx", ".doc", ".docx", ".zip", ".csv", ".txt", ".ipynb", ".key"}
KINDS = [("syllabus", "syllabus"), ("exam", "exam"), ("midterm", "exam"), ("final", "exam"),
         ("assignment", "assignment"), ("hw", "assignment"), ("notes", "lecture notes"), ("code", "code")]
rows = []
for p in sorted((ROOT / "courses").rglob("*")):
    if not p.is_file() or p.suffix.lower() not in DOCS:
        continue
    parts = p.relative_to(ROOT / "courses").parts
    m = re.fullmatch(r"(spring|summer|fall)(\d\d)", parts[0])
    if not m or len(parts) < 3:
        continue
    year = int(m[2]) + (1900 if int(m[2]) > 50 else 2000)
    title = p.stem
    if p.suffix.lower() in (".html", ".htm"):
        t = re.search(r"(?is)<title>(.*?)</title>", p.read_text("utf-8", "replace"))
        title = re.sub(r"\s+", " ", html.unescape(t[1])).strip() if t and t[1].strip() else title
    low = "/".join(parts[2:]).lower()
    kind = "course page" if low == "index.html" else next((k for w, k in KINDS if w in low), "other")
    rows.append((year, m[1], parts[1].upper(), kind, title, p.suffix[1:].lower(), p.stat().st_size, p.relative_to(ROOT).as_posix()))
rows.sort(key=lambda r: (r[0], r[1] == "fall", r[2], r[3], r[7]))
with open("data/catalog.csv", "w", newline="") as f:
    csv.writer(f).writerows([("year", "semester", "course", "kind", "title", "format", "bytes", "file"), *rows])
print(len(rows), "documents listed")
