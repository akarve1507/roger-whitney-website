/* Sample days. In the real website every day holds the photo he chose, with his own words */
const PICS = ['lake', 'peaks', 'coast', 'snow', 'lake2', 'shore', 'dusk'], FOOD = 'jars', READ = 'books';
const el = (t, o = {}, ...k) => { const e = document.createElement(t); for (const n in o) n === 'cls' ? e.className = o[n] : n.startsWith('on') || n in e ? e[n] = o[n] : e.setAttribute(n, o[n]); e.append(...k.filter((x) => x != null && x !== false)); return e; }, $ = (s) => document.querySelector(s);
const TODAY = new Date(); TODAY.setHours(12, 0, 0, 0);
const rnd = (n) => { const x = Math.sin(n * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); };
/* newest last: 365 days that end today */
const DAYS = Array.from({ length: 365 }, (_, i) => { const d = new Date(TODAY); d.setDate(d.getDate() - 364 + i); const kind = i % 14 === 4 ? 'table' : i % 23 === 7 ? 'books' : i % 6 === 2 ? 'walks' : 'photos'; const s = PICS[Math.floor(rnd(Math.floor(i / 5) * 3 + 1) * PICS.length)]; return { i, d, kind, pic: kind === 'table' ? FOOD : kind === 'books' ? READ : kind === 'walks' ? ['peaks', 'snow', 'dusk', 'shore'][Math.floor(rnd(Math.floor(i / 5) * 3 + 2) * 4)] : s, x: 8 + rnd(i * 7) * 84, y: 34 + rnd(i * 5) * 40, z: 1 + rnd(i * 11) * .7 }; });
DAYS[364].kind = 'photos'; DAYS[364].pic = 'lake'; DAYS[364].z = 1; DAYS[364].x = DAYS[364].y = 50; DAYS[363].kind = 'walks'; DAYS[363].pic = 'peaks'; DAYS[363].z = 1; DAYS[363].x = 50;
const KINDS = [['photos', 'Photos'], ['walks', 'Walks'], ['table', 'Table'], ['books', 'Books']];
const long = (d) => d.toLocaleDateString('en-US', { month: 'long', day: 'numeric' }), wday = (d) => d.toLocaleDateString('en-US', { weekday: 'long' });
const src = (p) => 'img/' + p + '.jpg'; const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const arrows = (fn, esc) => addEventListener('keydown', (e) => { if (e.key === 'ArrowLeft') fn(-1); else if (e.key === 'ArrowRight') fn(1); else if (e.key === 'Escape' && esc) esc(); });
/* A finger moves the days sideways */
const swipe = (e, fn) => { let x = null; e.addEventListener('pointerdown', (v) => { x = v.clientX; }); e.addEventListener('pointerup', (v) => { if (x === null) return; const q = v.clientX - x; x = null; if (Math.abs(q) > 50) fn(q < 0 ? 1 : -1); }); };
