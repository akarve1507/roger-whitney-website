"""Adds one PDF to a course.
python3 tools/add_lecture.py "Spring 2027" "CS 668" "Lecture title" file.pdf
Add --assignment, --syllabus or --other when it is not a lecture. The course must be in COURSES in data.js.
pip install pypdf"""
import argparse, json, os, re, shutil
from pypdf import PdfReader

a = argparse.ArgumentParser()
for name in ('term', 'code', 'title', 'pdf'):
    a.add_argument(name)
g = a.add_mutually_exclusive_group()
for name in ('assignment', 'syllabus', 'other'):
    g.add_argument('--' + name, action='store_true')
a = a.parse_args()
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
text = open(root + 'data.js', encoding='utf8').read()
courses = json.loads(re.search(r'window\.COURSES=(\[.*?\]);', text, re.S)[1])
start = text.index('window.DOCS=') + len('window.DOCS=')
end = text.rindex(']') + 1
docs = json.loads(text[start:end])
season, year = a.term.split()
found = [i for i, c in enumerate(courses) if c[0] == int(year) and c[1] == season[0].lower() and c[2] == a.code]
if len(found) != 1:
    raise SystemExit(f'{a.code}, {a.term} is not in COURSES in data.js. Add it there first.')
course = found[0]
pages = len(PdfReader(a.pdf).pages)
key = f'courses/{season.lower()}{year[2:]}/{a.code.lower().replace(" ", "")}/{os.path.basename(a.pdf)}'
if any(d[0] == key for d in docs):
    raise SystemExit('A file with this name is already in the course.')
number = 1
while os.path.exists(root + f'files/c/{course}-{number}.pdf'):
    number += 1
shutil.copy(a.pdf, root + f'files/c/{course}-{number}.pdf')
places = json.load(open(root + 'files/c/map.json'))
places[key] = [number, 0, pages]
json.dump(places, open(root + 'files/c/map.json', 'w'))
kind = 1 if a.syllabus else 2 if a.assignment else 3 if a.other else 0
docs.append([key, a.title, course, kind, 'p'])
open(root + 'data.js', 'w', encoding='utf8').write(text[:start] + json.dumps(docs, ensure_ascii=False, separators=(',', ':')) + text[end:])
print(f'Added "{a.title}", {pages} pages, to {a.code}, {a.term}')
