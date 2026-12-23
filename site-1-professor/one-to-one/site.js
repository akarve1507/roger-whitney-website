(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], C = window.COURSES, DOCS = window.DOCS, W = window.World;
const el = (t, p = {}, ...k) => { const e = Object.assign(document.createElement(t), p); e.append(...k); return e; };
const SUB = ['Object-oriented design', 'Mobile', 'Networks and new technology', 'Data and language models', 'Programming languages', 'Algorithms'], KIND = ['Lecture notes', 'Syllabus', 'Assignments', 'Other files'];
const term = (c) => (c[1] === 's' ? 'Spring ' : 'Fall ') + c[0], url = (p) => 'https://eli.sdsu.edu/' + p.split('/').map(encodeURIComponent).join('/');
const stage = $('#stage'), say = $('#say'), home = $('#home'), ball = $('#ball'), dlg = $('#dlg');

/* Tabs */
const TABS = ['home', 'story', 'courses', 'search', 'research', 'students']; let tab = 'home';
const go = (n, push = true) => { if (!TABS.includes(n)) n = 'home'; if (dlg.open) dlg.close(); if (n === tab) return; tab = n; document.body.dataset.tab = n; $$('.tab').forEach((t) => t.classList.toggle('on', t.id === n)); $$('nav button').forEach((b) => b.dataset.go === n ? b.setAttribute('aria-current', 'page') : b.removeAttribute('aria-current')); W.go(n); if (push) try { history.pushState(null, '', '#' + n); } catch (e) {} if (n === 'search') { load(); if (matchMedia('(hover:hover)').matches) $('#q').focus({ preventScroll: true }); draw(); } if (n === 'story') tell(at); };
document.addEventListener('click', (e) => { const b = e.target.closest('[data-go]'); if (b) go(b.dataset.go); });
let sky0 = 0, nowLine = '';
const mood = (m) => { ['mist', 'sunset', 'dusk', 'night'].forEach((k) => document.body.classList.toggle(k, k === m)); document.body.classList.toggle('dark', !!m && m !== 'mist'); };
const skies = [...document.querySelectorAll('#skies button')]; skies.forEach((b, n) => { b.onclick = () => { skies.forEach((x, m) => x.setAttribute('aria-pressed', m === n)); sky0 = n; nowLine = ''; mood(['', 'mist', 'sunset', 'dusk', 'night', '', ''][n]); if (home.classList.contains('whole')) speak(hint()); W.sky(n); }; });
const waters = [...document.querySelectorAll('#waters button')]; waters.forEach((b, n) => { b.onclick = () => { waters.forEach((x, m) => x.setAttribute('aria-pressed', m === n)); W.water(n); document.body.classList.toggle('rings', n === 3); if (n === 3) home.classList.remove('born'); }; });
const WHEN = ['.22s', '.45s', '1.35s', '1.75s', '2.86s'], lights = [...document.querySelectorAll('#lights button')]; lights.forEach((b, n) => { b.onclick = () => { lights.forEach((x, m) => x.setAttribute('aria-pressed', m === n)); home.style.setProperty('--when', WHEN[n]); home.classList.toggle('eclipse', n === 4); W.light(n); }; });
const films = [...document.querySelectorAll('#films button')]; films.forEach((b, n) => { b.onclick = () => { films.forEach((x, m) => x.setAttribute('aria-pressed', m === n)); W.film(n); }; });
addEventListener('keydown', (e) => { if (dlg.open || /INPUT|SELECT/.test(e.target.tagName)) return; const d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1] }[e.key]; if (!d) return; if (tab === 'home') { W.nudge(d[0] * 2, d[1] * .8); e.preventDefault(); } if (tab === 'story' && d[0]) { tell(at + d[0]); e.preventDefault(); } });

/* The film */
const HINT = matchMedia('(hover:hover)').matches ? 'Every pane is a course. Point at one.' : 'Every pane is a course. Tap one.';
const hint = () => sky0 === 6 && nowLine ? nowLine : document.body.classList.contains('night') ? (innerWidth > 820 ? 'Every pane is a course, every bright star a year at SDSU.' : HINT) : document.body.classList.contains('dusk') ? (matchMedia('(hover:hover)').matches ? 'Every pane is a course, every peak a year. Point at a pane.' : 'Every pane is a course, every peak a year.') : HINT;
let line = say.textContent; const speak = (x) => { line = x; say.classList.remove('lit'); say.textContent = x; };
const inYear = (y) => C.filter((c) => c[0] === y).length;
const name = (i) => { if (i < 0) { speak(line); W.glow(-1); return; } const c = C[i]; say.classList.add('lit'); say.replaceChildren(el('b', { textContent: c[3] }), el('span', { textContent: c[2] + ', ' + term(c) + (inYear(c[0]) > 1 ? `. One of his ${inYear(c[0])} courses in ${c[0]}.` : '') })); W.glow(i); };
const place = () => { if (!W.frame) return; const f = W.frame(), r = document.documentElement.style; r.setProperty('--pl', f.left + 'px'); r.setProperty('--pw', f.width + 'px'); r.setProperty('--pt', f.bottom + 4 + 'px'); r.setProperty('--ph', Math.max(52, f.unit * 1.05) + 'px'); };
const live = W.start(stage, (ev, i, e) => {
if (ev === 'size') { place(); const q = $('#home .box').getBoundingClientRect(); W.words = innerWidth > 820 ? [q.left / innerWidth * 2 - 1, 1 - q.top / innerHeight * 2, q.right / innerWidth * 2 - 1, 1 - q.bottom / innerHeight * 2] : [9, 9, 9, 9]; }
if (ev === 'now') { nowLine = 'Every pane is a course. San Diego, ' + new Date(i).toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit', timeZone: 'America/Los_Angeles' }) + '.'; if (home.classList.contains('whole') && !say.classList.contains('lit')) speak(hint()); }
if (ev === 'hour') { mood({ day: '', gold: 'sunset', night: 'night' }[i]); if (home.classList.contains('whole') && !say.classList.contains('lit')) speak(hint()); }
if (ev === 'film' || ev === 'free' || ev === 'unlocked') home.classList.remove('whole');
if (ev === 'film') home.classList.remove('ready');
if (ev === 'relight') { home.classList.remove('born', 'whole', 'ready'); void home.offsetWidth; }
if (ev === 'locked') { speak(hint()); home.classList.toggle('born', i === true); home.classList.add('whole', 'ready'); }
if (ev === 'hover') name(i);
if (ev === 'open') open(i);
if (ev === 'hover' || ev === 'move') stage.classList.toggle('open', i >= 0);
});
if (live) place(); else { say.remove(); ball.remove(); }

/* The glass ball: push it to walk around the portrait, let go and he comes back together */
{ let from = null, moved = false; const cap = (v) => Math.max(-1, Math.min(1, v)), lean = (x, y) => { ball.style.setProperty('--x', x); ball.style.setProperty('--y', y); };
ball.addEventListener('pointerdown', (e) => { from = [e.clientX, e.clientY]; moved = false; ball.setPointerCapture(e.pointerId); ball.classList.add('held'); });
ball.addEventListener('pointermove', (e) => { if (!from) return; let x = (e.clientX - from[0]) / 90, y = (e.clientY - from[1]) / 90; const l = Math.hypot(x, y); if (l > 1) { x /= l; y /= l; } if (l > .06) moved = true; if (moved) { lean(x, y); W.hold(cap(x), cap(-y)); } });
const end = () => { if (!from) return; from = null; ball.classList.remove('held'); lean(0, 0); if (moved) W.release(); }; ball.addEventListener('pointerup', end); ball.addEventListener('pointercancel', end);
ball.addEventListener('click', () => { if (moved) { moved = false; return; } W.swoop(); });
const K = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1] };
ball.addEventListener('keydown', (e) => { const d = K[e.key]; if (!d) return; e.preventDefault(); e.stopPropagation(); lean(d[0], -d[1]); W.hold(d[0] * .8, d[1] * .8); }); ball.addEventListener('keyup', (e) => { if (K[e.key]) { lean(0, 0); W.release(); } }); }

/* One course */
const byC = C.map(() => []); DOCS.forEach((d, n) => { if (d[2] >= 0) byC[d[2]].push(n); });
let cur = 0;
const files = (k) => { $$('#ck button').forEach((b) => b.setAttribute('aria-pressed', b.dataset.k === String(k))); const box = $('#files'); box.textContent = ''; box.scrollTop = 0; byC[cur].filter((n) => DOCS[n][3] === k).forEach((n) => { const d = DOCS[n]; box.append(el('a', { href: url(d[0]), target: '_blank', rel: 'noopener' }, d[1], el('span', { textContent: d[4] === 'p' ? 'PDF' : 'Page' }))); }); };
const open = (i) => { cur = i; const c = C[i], ks = [...new Set(byC[i].map((n) => DOCS[n][3]))].sort(); $('#cw').textContent = c[2] + ', ' + term(c); $('#ct').textContent = c[3]; $('#cm').textContent = SUB[c[4]];
const k = $('#ck'); k.textContent = ''; ks.forEach((n) => { const b = el('button', { type: 'button', textContent: KIND[n] + ' (' + byC[i].filter((m) => DOCS[m][3] === n).length + ')' }); b.dataset.k = n; b.onclick = () => files(n); k.append(b); }); $('#files').textContent = ''; if (ks.length) files(ks[0]);
else { const near = C.map((x, n) => n).filter((n) => n !== i && C[n][4] === c[4] && byC[n].length).slice(-4); $('#files').append(el('h3', { textContent: 'Notes from related courses' })); near.reverse().forEach((n) => { const a = el('a', { href: '#' }, C[n][3], el('span', { textContent: term(C[n]) })); a.onclick = (e) => { e.preventDefault(); open(n); }; $('#files').append(a); }); }
const also = $('#also'); also.textContent = ''; const same = C.map((x, n) => n).filter((n) => n !== i && C[n][2] === c[2] && C[n][4] === c[4]); same.forEach((n) => { const b = el('button', { type: 'button', textContent: term(C[n]) }); b.onclick = () => open(n); also.append(b); }); also.parentElement.hidden = !same.length;
if (!dlg.open) dlg.showModal(); $('#cx').focus(); };
$('#cx').onclick = () => dlg.close(); dlg.addEventListener('click', (e) => { if (e.target === dlg) dlg.close(); });

/* Courses */
{ const wall = $('#wall'), years = new Map(); C.forEach((c, i) => years.set(c[0], [...(years.get(c[0]) || []), i])); const tiles = [];
years.forEach((list, y) => { const col = el('div', { className: 'yr' }, el('span', { textContent: innerWidth > 820 && innerWidth < 1500 ? '’' + String(y).slice(2) : y })); col.firstChild.title = y; list.forEach((i) => { const c = C[i], b = el('button', { type: 'button', className: 's' + c[4] }, c[2].slice(3), el('em', { textContent: c[3] })); b.setAttribute('aria-label', `${c[2]}, ${c[3]}, ${term(c)}`); const show = () => { $('#peek').textContent = `${c[3]}, ${term(c)}`; }; b.onmouseenter = b.onfocus = show; b.onclick = () => open(i); tiles[i] = b; col.append(b); }); wall.append(col); });
let on = -1; const chips = $('.chips'); SUB.forEach((s, n) => { const b = el('button', { type: 'button', className: 's' + n, textContent: s + ' ' + C.filter((c) => c[4] === n).length }); b.setAttribute('aria-pressed', false); b.onclick = () => { on = on === n ? -1 : n; $$('button', chips).forEach((x, m) => x.setAttribute('aria-pressed', m === on)); tiles.forEach((t, i) => t.classList.toggle('no', on >= 0 && C[i][4] !== on)); W.mark(on < 0 ? null : C.map((c, i) => i).filter((i) => C[i][4] === on)); }; chips.append(b); }); }

/* Story */
const idx = (y, s, no) => C.findIndex((c) => c[0] === y && c[1] === s && c[2] === no);
const STORY = [
['1982', 'A doctorate in matching things exactly', 'After a bachelor’s degree at North Dakota State University, he earned his Ph.D. in mathematics at UC San Diego with Adriano Garsia. His subject: proving that two collections match, one to one.', 'research', 'See the mathematics'],
['1984', 'A rule that carries his name', 'With Jeffrey Remmel he published a rule for multiplying Schur functions. Mathematicians call it the Remmel–Whitney rule and still use it.', 'research', 'Try the rule'],
['1995', 'Java, in its first month', 'In May 1995 his lecture on future trends introduced students to a new language called Java. Within a year he was teaching a whole course with it.', idx(1996, 's', 'CS 596'), 'Open the Java course'],
['2008', 'Cloud and Android in one semester', 'On October 7 he gave a lecture on cloud computing. On November 13 he gave one on Android.', idx(2008, 'f', 'CS 683'), 'Open that course'],
['2009', 'He puts the phone in the classroom', 'He began teaching Android development in fall 2009 and iPhone development a year later. That work grew into SDSU’s web and mobile program.', idx(2009, 'f', 'CS 696'), 'Open the first mobile course'],
['2014', 'A new way to think about programs', 'He taught a full course on functional programming and design.', idx(2014, 'f', 'CS 596'), 'Open that course'],
['2016', 'Big data', 'His new course on big data tools and methods became a regular part of his teaching.', idx(2016, 'f', 'CS 696'), 'Open that course'],
['2022', 'Rust joins the languages', 'His course on advanced programming languages took in Rust.', idx(2022, 'f', 'CS 420'), 'Open that course'],
['2026', 'Students build language models', 'He teaches Applied Large Language Models, and advises master’s students in Computer Science and in Artificial Intelligence and Technology.', idx(2026, 's', 'CS 668'), 'Open that course']];
let at = 0; const rail = $('#rail'); STORY.forEach((s, n) => { const b = el('button', { type: 'button', textContent: s[0] }); b.onclick = () => tell(n); rail.append(b); });
const tell = (n) => { at = (n + STORY.length) % STORY.length; const s = STORY[at], box = $('#story .now'); $('.y', box).textContent = s[0]; $('h2', box).textContent = s[1]; $('.t', box).textContent = s[2]; const r = $('.row', box); r.textContent = ''; const b = el('button', { type: 'button', className: 'btn', textContent: s[4] }); b.onclick = () => typeof s[3] === 'number' ? open(s[3]) : go(s[3]); r.append(b); const nx = el('button', { type: 'button', className: 'btn b', textContent: at === STORY.length - 1 ? 'Start again' : 'Next' }); nx.onclick = () => { tell(at + 1); $('#story .row .b').focus(); }; r.append(nx);
$$('button', rail).forEach((x, m) => m === at ? x.setAttribute('aria-current', 'true') : x.removeAttribute('aria-current')); const a = rail.children[at]; rail.scrollLeft = a.offsetLeft - rail.clientWidth / 2 + 32; if (tab === 'story') { const y = +s[0]; W.mark(y >= 1994 ? C.map((c, i) => i).filter((i) => C[i][0] === y) : null); } };

/* Research */
{ const O = [[1], [2], [1, 1], [3], [2, 1], [1, 1, 1], [2, 2]], pick = [4, 4], shape = (s, cells) => { const d = el('div', { className: 'sh' }); s.forEach((len, r) => { for (let c = 0; c < len; c++) { const i = el('i'); i.style.gridArea = `${r + 1}/${c + 1}`; const k = cells ? cells.findIndex((p) => p[0] === r && p[1] === c) : -1; if (k >= 0) { i.className = 'n'; i.textContent = k + 1; i.style.setProperty('--k', k); } d.append(i); } }); return d; };
const show = () => { const t = $('#terms'), R = window.expand(O[pick[0]], O[pick[1]]); t.textContent = ''; R.forEach((r) => { const s = shape(r.shape, r.cells); s.setAttribute('role', 'img'); s.setAttribute('aria-label', 'Shape with rows ' + r.shape.join(', ')); t.append(s); }); };
['First shape', 'Second shape'].forEach((n, w) => { const lab = el('span', { textContent: n }), row = el('div'); row.setAttribute('role', 'group'); row.setAttribute('aria-label', n); O.forEach((s, k) => { const b = el('button', { type: 'button' }, shape(s)); b.setAttribute('aria-label', 'Rows ' + s.join(', ')); b.setAttribute('aria-pressed', k === pick[w]); b.onclick = () => { pick[w] = k; $$('button', row).forEach((x, m) => x.setAttribute('aria-pressed', m === k)); show(); }; row.append(b); }); $('#picks').append(lab, row); }); show(); }

/* Search: the whole index runs in the page */
let IX = null, loading = null, page = 0, found = [];
const load = () => loading || (loading = (async () => { await new Promise((ok, no) => { const s = el('script', { src: 'index-data.js', onload: ok, onerror: no }); document.head.append(s); }); const bin = Uint8Array.from(atob(window.INDEX), (c) => c.charCodeAt(0)); window.INDEX = null; const buf = new Uint8Array(await new Response(new Blob([bin]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()); const vl = new DataView(buf.buffer).getUint32(0, true), words = new TextDecoder().decode(buf.subarray(4, 4 + vl)).split('\n'), pos = new Uint32Array(words.length + 1), len = new Float32Array(DOCS.length); let p = 4 + vl; const vi = () => { let r = 0, s = 0, b; do { b = buf[p++]; r |= (b & 127) << s; s += 7; } while (b & 128); return r; };
words.forEach((w, i) => { pos[i] = p; const n = vi(); let d = 0; for (let k = 0; k < n; k++) { d += vi(); len[d] += vi(); } }); const avg = len.reduce((a, b) => a + b, 0) / len.length; IX = { words, len, avg, read: (i) => { p = pos[i]; const n = vi(), o = []; let d = 0; for (let k = 0; k < n; k++) { d += vi(); o.push([d, vi()]); } return o; } }; })().catch((e) => { console.warn(e); loading = null; }).finally(() => { if (tab === 'search') look(); }));
const TOK = /[a-z][a-z0-9]*(?:\+\+|#)?|\d{2,4}/g, low = (a, w) => { let l = 0, h = a.length; while (l < h) { const m = (l + h) >> 1; if (a[m] < w) l = m + 1; else h = m; } return l; };
const look = () => { const raw = $('#q').value.toLowerCase().trim(), kind = $('#kind').value, ts = raw.match(TOK) || []; page = 0; found = []; if (raw) { const sc = new Map(); ts.forEach((w, n) => { const m = new Map(); if (IX) { let i = low(IX.words, w), left = 40; const forms = []; while (i < IX.words.length && IX.words[i].startsWith(w) && left-- > 0) { const x = IX.words[i]; if (x === w || x === w + 's' || (n === ts.length - 1 && w.length > 2)) forms.push(i); i++; } if (w.endsWith('s') && w.length > 3) { const k = low(IX.words, w.slice(0, -1)); if (IX.words[k] === w.slice(0, -1)) forms.push(k); } forms.forEach((f) => { const P = IX.read(f), g = IX.words[f] === w ? 1 : .55, idf = Math.log(1 + (DOCS.length - P.length + .5) / (P.length + .5)); P.forEach(([d, c]) => m.set(d, Math.max(m.get(d) || 0, g * idf * c * 2.2 / (c + 1.2 * (.25 + .75 * IX.len[d] / IX.avg))))); }); }
const st = w.length > 3 ? w.replace(/s$/, '') : w; DOCS.forEach((d, k) => { const c = C[d[2]]; if (d[1].toLowerCase().includes(st)) m.set(k, (m.get(k) || 0) + 9); else if (c && (c[2] + ' ' + c[3] + ' ' + term(c)).toLowerCase().includes(w)) m.set(k, (m.get(k) || 0) + 2.5); }); m.forEach((v, d) => { const o = sc.get(d) || [0, 0]; o[0] += v; o[1]++; sc.set(d, o); }); });
const g = new Map(); [...sc].filter(([d, o]) => o[1] === ts.length && (kind === '' || DOCS[d][3] === +kind)).sort((a, b) => b[1][0] - a[1][0]).forEach(([d]) => { const c = C[DOCS[d][2]], k = (c ? c[2] : '') + DOCS[d][1].toLowerCase().replace(/[^a-z0-9]/g, ''); if (!g.has(k)) { g.set(k, { list: [] }); found.push(g.get(k)); } g.get(k).list.push(d); }); found.total = found.reduce((a, f) => a + f.list.length, 0); found.forEach((f) => f.list.sort((a, b) => DOCS[b][2] - DOCS[a][2])); }
W.mark(raw ? [...new Set(found.flatMap((f) => f.list.map((d) => DOCS[d][2])))].filter((i) => i >= 0) : null); draw(); };
const per = () => innerWidth <= 820 ? 10 : Math.max(3, Math.floor($('#hits').clientHeight / 72));
const draw = () => { const box = $('#hits'), pg = $('#pg'), raw = $('#q').value.trim(), n = per(); box.textContent = ''; pg.textContent = ''; if (!raw) { box.append(el('li', { style: 'border:0', className: 'soft', textContent: `${DOCS.length.toLocaleString('en-US')} files, from his lecture notes, assignments and course pages.` })); return; }
if (!found.length) { box.append(el('li', { style: 'border:0', textContent: IX ? 'Nothing matches that yet. Try one word, such as recursion, Android or threads.' : 'Opening the full index.' })); return; }
found.slice(page * n, page * n + n).forEach((f) => { const d = DOCS[f.list[0]], c = C[d[2]], more = f.list.length - 1; box.append(el('li', {}, el('a', { href: url(d[0]), target: '_blank', rel: 'noopener' }, el('b', { textContent: d[1] }), el('i', { textContent: d[4] === 'p' ? 'PDF' : 'Page' }), el('span', { textContent: c ? `${c[3]}, ${term(c)}${more ? `, and ${more} more` : ''}` : 'SDSU course files' })))); });
const pages = Math.ceil(found.length / n), a = el('button', { type: 'button', textContent: 'Back', disabled: !page }), b = el('button', { type: 'button', textContent: 'More', disabled: page >= pages - 1 }); a.onclick = () => { page--; draw(); }; b.onclick = () => { page++; draw(); }; pg.append(el('span', { textContent: `${found.total.toLocaleString('en-US')} files`, style: 'margin-right:auto' })); if (pages > 1) pg.append(a, el('span', { className: 'soft', textContent: `${page + 1} of ${pages}` }), b); };
let deb; $('#q').addEventListener('input', () => { clearTimeout(deb); deb = setTimeout(look, 140); }); $('#kind').addEventListener('change', look); addEventListener('resize', () => { if (tab === 'search') draw(); });
['Recursion', 'Visitor pattern', 'Android', 'Sockets', 'Transformer'].forEach((t) => { const b = el('button', { type: 'button', textContent: t }); b.onclick = () => { $('#q').value = t; look(); }; $('.try').append(b); });
tell(0); 
window.__open = open;

/* Inside the admin page, the choices arrive as messages */
if (document.documentElement.dataset.admin !== undefined) { document.body.classList.add('preview'); const set = (list, n) => { if (list[n] && list[n].getAttribute('aria-pressed') !== 'true') list[n].click(); }, lines = (box, v) => { box.replaceChildren(...v.split('\n').map((x) => x.trim()).filter(Boolean).map((x) => el('li', { textContent: x }))); };
addEventListener('message', (e) => { if (e.source !== parent) return; const m = e.data || {}; if (m.sky != null) set(skies, m.sky); if (m.water != null) set(waters, m.water); if (m.light != null) set(lights, m.light); if (m.film != null) set(films, m.film);
if (m.words) { const w = m.words; $('#home h1').textContent = w.name; lines($('#home .who'), w.who); lines($('#home .edu'), w.edu); const c = $('#home .con'), a = (h, t) => el('li', {}, el('a', { href: h, textContent: t })); c.replaceChildren(); if (w.email) c.append(a('mailto:' + w.email, w.email)); if (w.phone) c.append(a('tel:+1' + w.phone.replace(/\D/g, ''), w.phone)); if (w.office) c.append(el('li', { textContent: w.office })); }
if (m.portrait) { const u = typeof m.portrait === 'string' ? m.portrait : URL.createObjectURL(m.portrait); W.portrait(u).then(() => parent.postMessage({ home: 'portrait' }, '*'), () => parent.postMessage({ home: 'noportrait' }, '*')); }
if (m.play === 'light') { const on = lights.find((b) => b.getAttribute('aria-pressed') === 'true'); on.click(); } if (m.play === 'film') { films.find((b) => b.getAttribute('aria-pressed') === 'true').click(); } });
parent.postMessage({ home: 'ready' }, '*'); }
})();
