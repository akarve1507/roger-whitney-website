"""The Courses page: every course stands on the water in its year, and the search lights the ones that match."""
import re
def once(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:90]); return t.replace(a,b)
def world(w):
    w=once(w,"courses: (p) => [(p.i % 14 - 6.5) * 3.3, 7 + Math.floor(p.i / 14) * 3, -34 - p.r[0] * 14, 1.9],","courses: (p) => { const g = town.g; return [g.x(p.yr), g.y(p.yr) + (p.lv + .5) * g.h * 1.04 + .05, -Z, g.s]; },")
    w=once(w,"const FORM = {","""/* Courses: one column for each year, standing on the water. Upright screens get three shorter shores, one behind the other */
const YR = [...new Set(C.map((c) => c[0]))], Z = 30; { const n = {}; pane.forEach((p) => { p.yr = YR.indexOf(C[p.i][0]); p.lv = n[p.yr] = (n[p.yr] ?? -1) + 1; }); }
const town = { g: null, set(as) { const half = Math.max(.43, .2 / as), up = as <= 1.05, rows = up ? 3 : 1, cols = Math.ceil(YR.length / rows), full = 2 * Z * half, wide = Math.min(full * as * .92, up ? 1e9 : 62), pitch = wide / cols, s = pitch / PW / 1.07, h = Math.min(up ? (.43 * full / rows - 1) / 5.2 : .062 * full, PW * s * 1.75), ey = (up ? .70 : .50) - 2.1 / Z / half, step = 5.2 * h + 1; this.g = { half, ey, s, h, rows, cols, pitch, as, x: (y) => (y % cols - (cols - 1) / 2) * pitch, y: (y) => (rows - 1 - Math.floor(y / cols)) * step }; } }; town.set(1.75); let tall = 1;
const FORM = {""")
    w=once(w,"} else { const k = jump ? 1 : 1 - Math.exp(-dt * 2.4), c = TABCAM[tab];","} else { const k = jump ? 1 : 1 - Math.exp(-dt * 2.4); town.set(W / H); const c = tab === 'courses' ? [0, town.g.ey] : TABCAM[tab];")
    w=once(w,"order.sort((a, b) => a.cur[2] - b.cur[2]);","tall = mix(tall, tab === 'courses' ? town.g.h / town.g.s : 1, jump ? 1 : 1 - Math.exp(-dt * 3)); order.sort((a, b) => a.cur[2] - b.cur[2]);")
    w=once(w,"o.scale.set(PW * c[3] * .985, c[3] * .976, .05 * Math.sqrt(c[3]));","o.scale.set(PW * c[3] * .985, c[3] * .976 * tall, .05 * Math.sqrt(c[3]));")
    w=once(w,"tab === 'students' ? 0 : 1, kk)","tab === 'students' || tab === 'courses' ? 0 : 1, kk)")
    w=once(w,"z = tab === 'search' ? p.hot * 7 : 0","z = tab === 'search' ? p.hot * 7 : tab === 'courses' ? p.hot * .08 : 0")
    w=once(w,"stage.addEventListener('pointerdown', (e) => { if (tab !== 'home') return;","stage.addEventListener('pointerdown', (e) => { if (tab === 'courses') { const h = hit(e); if (h >= 0) onEvent('open', h); return; } if (tab !== 'home') return;")
    w=once(w,"if (e.pointerType === 'mouse' && tab === 'home' && mode !== 'film') {","if (e.pointerType === 'mouse' && (tab === 'courses' || (tab === 'home' && mode !== 'film'))) {")
    w=once(w,"api.even = () =>","api.town = () => { town.set(W / H); const g = town.g, k = Z * g.half; return { w: g.pitch / k / g.as / 2 * W, at: YR.map((y, i) => [y, (g.x(i) / k / g.as + 1) / 2 * W, (1 - ((g.y(i) - 2.1) / k - g.ey)) / 2 * H]), top: (1 - ((g.y(0) + 5.2 * g.h - 2.1) / k - g.ey)) / 2 * H, base: (1 - (-2.1 / k - g.ey)) / 2 * H }; }; api.even = () =>")
    w=once(w,"courses: .2, research","courses: .52, research")
    return w
def site(s):
    # one page for courses and search
    s=once(s,"const TABS = ['home', 'story', 'courses', 'search', 'research', 'students'];","const TABS = ['home', 'story', 'courses', 'research', 'students'];")
    s=once(s,"const go = (n, push = true) => {","const go = (n, push = true) => { if (n === 'search') n = 'courses';")
    s=once(s,"if (n === 'search') { load(); if (matchMedia('(hover:hover)').matches) $('#q').focus({ preventScroll: true }); draw(); }","if (n === 'courses') { load(); shore(); if (matchMedia('(hover:hover)').matches) $('#q').focus({ preventScroll: true }); rest(); }")
    i=s.index("/* Courses */\n");j=s.index("/* Story */")
    s=s[:i]+"""/* Courses: the panes stand in their years. Point at one to read it, press it to open it. Years, subjects and the search light the ones that match */
const read = (i) => { $('#peek').textContent = i < 0 ? 'Every pane is a course. ' + (matchMedia('(hover:hover)').matches ? 'Point at one.' : 'Tap one.') : `${C[i][3]}, ${term(C[i])}`; };
const side = (title, ids) => { $('#ht').textContent = title; $('#kind').hidden = true; found = ids; page = 0; mark(ids); fill(); }, mark = (ids) => { W.mark(ids); $$('#years button').forEach((b) => b.classList.toggle('lit', !!ids && ids.some((i) => C[i][0] === +b.dataset.y))); };
let mode = '', subject = -1, year = 0; const off = () => { subject = -1; year = 0; $$('#subs button').forEach((b) => b.setAttribute('aria-pressed', false)); $$('#years button').forEach((b) => b.setAttribute('aria-pressed', false)); };
const newest = (ids) => [...ids].sort((a, b) => C[b][0] - C[a][0] || (C[b][1] === 'f' ? 1 : 0) - (C[a][1] === 'f' ? 1 : 0));
const rest = () => { mode = ''; off(); $('#q').value = ''; $('#out').hidden = true; mark(null); read(-1); $('#clear').hidden = true; };
const pickSub = (n) => { if (subject === n) return rest(); off(); $('#q').value = ''; $('#clear').hidden = true; subject = n; $$('#subs button')[n].setAttribute('aria-pressed', true); mode = 'courses'; side(SUB[n], newest(C.map((c, i) => i).filter((i) => C[i][4] === n))); };
const pickYear = (y) => { if (year === y) return rest(); off(); $('#q').value = ''; $('#clear').hidden = true; year = y; $$('#years button').forEach((b) => b.setAttribute('aria-pressed', +b.dataset.y === y)); mode = 'courses'; side(String(y), C.map((c, i) => i).filter((i) => C[i][0] === y)); };
SUB.forEach((t, n) => { const b = el('button', { type: 'button', textContent: t, onclick: () => pickSub(n) }); b.setAttribute('aria-pressed', false); $('#subs').append(b); });
[...new Set(C.map((c) => c[0]))].forEach((y) => { const b = el('button', { type: 'button', onclick: () => pickYear(y) }); b.dataset.y = y; b.setAttribute('aria-label', 'Courses of ' + y); b.setAttribute('aria-pressed', false); $('#years').append(b); });
const shore = () => { if (!W.town) return; const t = W.town(), short = t.w < 41, r = document.documentElement.style; $$('#years button').forEach((b, i) => { const [y, x, base] = t.at[i]; b.textContent = short ? '’' + String(y).slice(2) : y; b.style.left = x + 'px'; b.style.top = base + 'px'; b.style.width = t.w + 'px'; }); r.setProperty('--town', t.top + 'px'); r.setProperty('--shore', t.base + 'px'); };

"""+s[j:]
    s=once(s,"if (tab === 'search') look(); }));","if (tab === 'courses' && $('#q').value.trim()) look(); }));")
    s=once(s,"const look = () => { const raw =","const look = () => { if (!$('#q').value.trim()) { rest(); return; } off(); mode = 'files'; $('#clear').hidden = false; $('#kind').hidden = false; const raw =")
    s=once(s,"W.mark(raw ? [...new Set(","mark(raw ? [...new Set(")
    i=s.index("const per = () =>");j=s.index("let deb; $('#q')")
    s=s[:i]+"""const per = () => Math.max(2, Math.floor(($('#hits').clientHeight + 1) / 62));
const fill = () => { $('#out').hidden = false; const box = $('#hits'), pg = $('#pg'); box.textContent = pg.textContent = ''; const n = per(), go2 = (d) => { page += d; fill(); const b = $('#pg button:not(:disabled)'); if (b) b.focus(); };
if (mode === 'files') { $('#ht').textContent = found.length ? `${found.total.toLocaleString('en-US')} ${found.total === 1 ? 'file' : 'files'}` : IX ? 'Nothing matches yet' : 'Opening his files'; if (!found.length) { if (IX) box.append(el('li', { className: 'say', textContent: 'Try one word, such as recursion, Android or threads.' })); return; }
found.slice(page * n, page * n + n).forEach((f) => { const d = DOCS[f.list[0]], c = C[d[2]], more = f.list.length - 1; box.append(el('li', {}, el('a', { href: url(d[0]), target: '_blank', rel: 'noopener' }, el('b', { textContent: d[1] }), el('i', { textContent: d[4] === 'p' ? 'PDF' : 'Page' }), el('span', { textContent: c ? `${c[3]}, ${term(c)}${more ? `, and ${more} more` : ''}` : 'SDSU course files' })))); }); }
else found.slice(page * n, page * n + n).forEach((i) => { const b = el('button', { type: 'button', onclick: () => open(i) }, el('b', { textContent: C[i][3] }), el('span', { textContent: `${C[i][2]}, ${term(C[i])}` })); b.onmouseenter = b.onfocus = () => { W.mark([i]); }; b.onmouseleave = b.onblur = () => W.mark(found); box.append(el('li', {}, b)); });
const pages = Math.ceil(found.length / n); if (pages < 2) return; const a = el('button', { type: 'button', textContent: 'Back', disabled: !page, onclick: () => go2(-1) }), b = el('button', { type: 'button', textContent: 'More', disabled: page >= pages - 1, onclick: () => go2(1) }); pg.append(a, el('span', { textContent: `${page + 1} of ${pages}` }), b); }, draw = fill;
"""+s[j:]
    s=once(s,"addEventListener('resize', () => { if (tab === 'search') draw(); });","addEventListener('resize', () => { if (tab === 'courses') { shore(); if (mode) { page = 0; fill(); } } });")
    i=s.index("['Recursion', 'Visitor pattern'");j=s.index("\n",i)
    s=s[:i]+"$('#clear').onclick = () => { rest(); $('#q').focus(); }; $('#q').addEventListener('keydown', (e) => { if (e.key === 'Escape') { e.preventDefault(); rest(); } });"+s[j:]
    s=once(s,"if (ev === 'hover') name(i);","if (tab === 'courses') { if (ev === 'hover') { read(i); stage.classList.toggle('open', i >= 0); } if (ev === 'open') open(i); if (ev === 'size') shore(); if (ev !== 'size') return; }\nif (ev === 'hover') name(i);")
    return s
def page(x):
    i=x.index('<section class="tab" id="courses"');j=x.index('<section class="tab" id="research"')
    x=x[:i]+"""<section class="tab" id="courses" aria-label="Courses">
<div id="ask"><button type="button" class="homeward" data-go="home">Roger Whitney</button><h2><label for="q">Courses</label></h2>
<div id="qb"><input id="q" type="search" autocomplete="off" spellcheck="false" enterkeyhint="search" placeholder="Search his course files"><button type="button" id="clear" hidden>Clear</button></div>
<div id="subs" role="group" aria-label="Subject"></div></div>
<div id="out" hidden><div id="oh"><h3 id="ht" role="status"></h3><select id="kind" aria-label="Kind of file"><option value="">All files</option><option value="0">Lecture notes</option><option value="2">Assignments</option><option value="1">Syllabus</option></select></div><ol id="hits"></ol><div id="pg"></div></div>
<div id="years" role="group" aria-label="Year"></div><p id="peek" aria-live="polite"></p></section>

"""+x[j:]
    # old wall and search looks go away
    a=x.index("#courses{--v:");b=x.index("\n",x.index("#hits b{"));x=x[:a]+x[b+1:]
    k=x.index("@media(prefers-reduced-motion:reduce)")
    x=x[:k]+"""/* Courses */
#courses{pointer-events:none;display:block;padding:0}#courses::before{display:none}#courses>*{pointer-events:auto}
#ask{position:absolute;left:max(4%,24px);top:clamp(18px,4.4vh,48px);width:min(43%,640px)}.homeward{min-height:44px;font-weight:500;font-size:clamp(16px,1.2vw,22px)}.homeward:hover{text-decoration:underline;text-underline-offset:5px}#ask h2{font-size:clamp(40px,min(6vw,11vh),120px);margin:.02em 0 .22em}
#qb{position:relative}#q{width:100%;height:clamp(52px,7.4vh,84px);padding:0 96px 0 18px;font-size:clamp(18px,1.55vw,30px);font-weight:500;background:#FFFFFFE8;color:#0E2027;border:0;box-shadow:inset 0 0 0 1px #0E202766;border-radius:3px;-webkit-appearance:none}#q::placeholder{color:#50636A;opacity:1}#q::-webkit-search-cancel-button{display:none}#clear{position:absolute;right:6px;top:50%;translate:0 -50%;min-height:44px;padding:0 14px;color:#0E2027;font-weight:500;border-radius:3px}#clear:hover{background:#0E202714}
#subs{display:flex;flex-wrap:wrap;gap:0 clamp(16px,1.6vw,30px);margin-top:10px;font-size:clamp(16px,1.12vw,22px)}#subs button{min-height:44px;font-weight:500;border-bottom:2px solid transparent}#subs button:hover{border-color:currentColor}#subs [aria-pressed=true]{border-color:currentColor}
#out{position:absolute;right:max(4%,24px);top:clamp(18px,4.4vh,48px);width:min(45%,720px);height:calc(var(--town) - clamp(18px,4.4vh,48px) - 22px);display:grid;grid-template-rows:auto minmax(0,1fr) auto;background:#F4F7F6E6;color:#0E2027;border-radius:4px;box-shadow:inset 0 0 0 1px #FFFFFFB0;padding:12px 22px 8px;font-size:17px}#oh{display:flex;align-items:center;justify-content:space-between;gap:14px;min-height:48px}#ht{font-size:20px}#kind{min-height:44px;border:1px solid #0E202766;border-radius:3px;background:#fff;padding:0 10px;color:#0E2027}
#hits{overflow:hidden}#hits li{border-top:1px solid #0E202733;height:62px}#hits .say{border:0}#hits :is(a,button){width:100%;height:100%;display:grid;grid-template-columns:minmax(0,1fr) auto;align-content:center;gap:0 18px;text-decoration:none;text-align:left}#hits :is(b,span){white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#hits b{font-weight:600;font-size:17.5px}#hits i{font-style:normal;color:#33484F;font-size:15px}#hits span{grid-column:1/-1;color:#33484F;font-size:15.5px}#hits :is(a,button):hover b{color:#1F6A66;text-decoration:underline;text-underline-offset:3px}
#pg{display:flex;align-items:center;justify-content:end;gap:14px;border-top:1px solid #0E202733}#pg:empty{display:none}#pg button{min-height:46px;padding:0 10px;font-weight:600}#pg button:disabled{opacity:.35;cursor:default}
#years button{position:absolute;translate:-50% 0;min-height:44px;text-align:center;font-size:clamp(12.5px,.92vw,19px);font-weight:500;font-variant-numeric:tabular-nums;display:flex;align-items:start;justify-content:center;padding-top:7px}#years button:is(:hover,.lit,[aria-pressed=true]){font-weight:700}#years [aria-pressed=true]{text-decoration:underline;text-underline-offset:4px}
#peek{position:absolute;left:0;right:0;top:calc(var(--shore) + 46px);text-align:center;padding:0 24px;font-size:clamp(17px,1.5vw,28px);font-weight:500;pointer-events:none!important;text-wrap:balance}#peek{left:50%;right:auto;translate:-50% 0;width:max-content;max-width:94vw;padding:8px 20px;border-radius:4px;background:#F4F7F6C9}body.dark #peek{background:#0A1620D9}body.dark #years button{text-shadow:0 0 3px #0A1620,0 0 7px #0A1620,0 0 12px #0A1620}
#out[hidden],#clear[hidden],#kind[hidden]{display:none}body.dark #courses{color:#F5F2EC}body.dark #courses :is(#out,#qb){color:#0E2027}
@media(max-aspect-ratio:21/20){#ask{left:20px;right:20px;width:auto;top:max(12px,env(safe-area-inset-top))}#ask h2{font-size:clamp(34px,11vw,92px)}.homeward{min-height:40px}#subs{gap:0 16px;margin-top:6px;font-size:clamp(15px,3.7vw,22px)}#subs button{min-height:38px}#out{left:12px;right:12px;width:auto;top:calc(var(--town) - 10px);height:calc(100dvh - var(--town) - 6px);background:#F4F7F6FA}#courses:has(#out:not([hidden])) :is(#years,#peek){visibility:hidden}#years button{font-size:clamp(11.5px,3vw,19px);padding-top:4px;min-height:26px}#peek{top:calc(var(--shore) + 28px)}}
@media(max-height:520px) and (min-aspect-ratio:21/20){#ask h2{font-size:30px;margin:0 0 4px}.homeward{min-height:30px;font-size:14px}#q{height:44px;font-size:17px}#subs{font-size:14px;gap:0 12px;margin-top:2px}#subs button{min-height:28px}#out{padding:4px 14px 2px}#oh{min-height:40px}#kind{min-height:36px}#peek{font-size:14px;top:calc(var(--shore) + 24px)}#years button{padding-top:3px;min-height:26px}}
"""+x[k:]
    return x
