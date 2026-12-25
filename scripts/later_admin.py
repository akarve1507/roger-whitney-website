"""Publish later: he picks a day, and the website changes by itself at that time"""
D='/home/claude/admin/'
def once(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:130]); return t.replace(a,b)
a=open(D+'admin.js').read()
a=once(a,"keepLive = () => write('site/home', { json: JSON.stringify(live), by: mine, at: Date.now() });","""keepLive = () => { if (later) { const l = later.state, d = diff(later.base, live); for (const c of d) bringTo(l, c, c.has, c.y); later.state = mend(l); later.base = copy(live); } write('site/home', { json: JSON.stringify(live), by: mine, at: Date.now(), ...(later ? { next: JSON.stringify(later.state), nextAt: later.at } : {}) }); };
/* Planned for later: what the website will show, and when it starts. The website itself looks at the clock, so nobody has to be here */
let later = null, laterT = 0; const dayTime = (t) => new Intl.DateTimeFormat('en-US', { timeZone: 'America/Los_Angeles', weekday: 'long', month: 'long', day: 'numeric', hour: 'numeric', minute: '2-digit' }).format(new Date(t)).replace(/, (\\d+:)/, ' at $1');
const takeLater = (v) => { later = v && v.next && v.nextAt ? { at: v.nextAt, state: mend(JSON.parse(v.next)), base: copy(live) } : null; };
const laterDue = () => { clearTimeout(laterT); if (!later) return false; const w = later.at - Date.now(); if (w > 0) { laterT = setTimeout(() => { if (laterDue()) { everything(); render(); toast('Your planned changes are on your website now'); } }, Math.min(w + 50, 2e9)); return false; } live = later.state; later = null; keepLive(); settle(true); return true; };
""")
# opening and hearing from another window
a=once(a,"live = mend(home ? JSON.parse(home.json) : {});","live = mend(home ? JSON.parse(home.json) : {}); takeLater(home);")
a=once(a,"return on(JSON.parse(v.json))","return on(JSON.parse(v.json), v)",0) if False else once(a,"on(JSON.parse(v.json)).catch","on(JSON.parse(v.json), v).catch")
a=once(a,"watch('site/home', async (next) => { next = mend(next); if (alike(next, live)) return;","watch('site/home', async (next, v) => { next = mend(next); const same = alike(next, live), had = later && later.at; if (same) { takeLater(v); laterDue(); if ((later && later.at) !== had) { status(); render(); } return; }")
a=once(a,"live = next; await freshLog(); calmRender(); });","live = next; takeLater(v); laterDue(); await freshLog(); calmRender(); });")
# publishing now takes the place of the plan
a=once(a,"const before = snap(); if (!e) live = copy(now); else","const before = snap(), plan = later; if (!e) { live = copy(now); later = null; clearTimeout(laterT); } else")
i=a.index("toast(e ? 'Live now: '");j=a.index("bring(before);",i);a=a[:j]+"later = plan; "+a[j:]
a=once(a,"$('state').textContent = store === 'opening'","$('later').hidden = off || (!w && !later); $('later').textContent = later ? 'Planned' : 'Publish later'; $('state').textContent = later && !retry && !off && store !== 'opening' && alike(now, later.state) ? 'Planned for ' + dayTime(later.at) : store === 'opening'")
# the little window
a=once(a,"/* Going from screen to screen */","""/* Publish later */
const laterWin = () => { commit(); const box = el('dialog', { id: 'laterw', aria: { labelledby: 'later-h' } }), shutW = () => { box.close(); }; box.onclose = () => { box.remove(); $('later').hidden ? heading() : $('later').focus(); }; box.onclick = (e) => { if (e.target === box) shutW(); };
const iso = today(), plus = (n) => { const d = new Date(iso + 'T12:00'); d.setDate(d.getDate() + n); return d.toLocaleDateString('en-CA'); }, wd = new Date(iso + 'T12:00').getDay(), mon = plus(((8 - wd) % 7) || 7), at = (d, h) => zoned(d, h), start = later ? sdParts(later.at) : [plus(1), '08:00']; let day = start[0], time = start[1];
const say = el('p', { className: 'lead', role: 'status' }), dayIn = el('input', { type: 'date', id: 'later-d', min: iso, value: day }), timeIn = el('select', { id: 'later-t' }, ...Array.from({ length: 48 }, (_, i) => { const v = String(i >> 1).padStart(2, '0') + (i % 2 ? ':30' : ':00'), h = (i >> 1) % 12 || 12; return el('option', { value: v, textContent: h + (i % 2 ? ':30' : ':00') + (i < 24 ? ' am' : ' pm') }); })); if (![...timeIn.options].some((o) => o.value === time)) timeIn.append(el('option', { value: time, textContent: time })); timeIn.value = time;
const set = () => { const t = dayIn.value ? at(dayIn.value, timeIn.value) : NaN, ok = t > Date.now(); say.textContent = ok ? 'Your website changes on ' + dayTime(t) + ', San Diego time.' : 'Choose a time that is still to come.'; say.className = ok ? 'lead' : 'warn'; go2.disabled = !ok; return ok ? t : 0; };
const go2 = el('button', { className: 'b main big', textContent: later ? 'Keep this day' : 'Publish then', onclick: () => { const t = set(); if (!t) return; const fresh8 = !later || !alike(now, later.state); later = { at: t, state: copy(now), base: copy(live) }; keepLive(); laterDue(); status(); render(); shutW(); toast('Planned for ' + dayTime(t) + (fresh8 ? '. You can close this page.' : ''), null); } });
const quick9 = (t, d, h) => el('button', { type: 'button', className: 'b', textContent: t, onclick: () => { dayIn.value = d; timeIn.value = h; set(); } }); dayIn.oninput = timeIn.onchange = set;
box.append(el('h2', { id: 'later-h', textContent: later ? 'Planned for ' + dayTime(later.at) : 'Publish later' }), ...(later && !alike(now, later.state) ? [el('p', { className: 'lead', textContent: 'You made more changes since. “Keep this day” adds them to the plan.' })] : []), el('div', { className: 'row' }, quick9('Tomorrow at 8 am', plus(1), '08:00'), quick9('Monday at 8 am', mon, '08:00')), el('div', { className: 'two' }, el('label', { className: 'w' }, 'Day', dayIn), el('label', { className: 'w' }, 'Time', timeIn)), say, go2, el('div', { className: 'row' }, later && el('button', { className: 'b red', textContent: 'Cancel the plan', onclick: () => { later = null; clearTimeout(laterT); keepLive(); status(); render(); shutW(); toast('The plan is off. Your changes are still here.'); } }), el('button', { className: 'b', textContent: 'Close', onclick: shutW }))); document.body.append(box); set(); box.showModal(); go2.focus(); };
/* A day and a time in San Diego, wherever he is */
const sdParts = (t) => { const p = {}; new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Los_Angeles', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date(t)).forEach((x) => { p[x.type] = x.value; }); return [p.year + '-' + p.month + '-' + p.day, p.hour + ':' + p.minute]; };
const zoned = (d, h) => { const want = Date.parse(d + 'T' + h + ':00Z'); let t = want; for (let n = 0; n < 3; n++) { const [a, b] = sdParts(t); t += want - Date.parse(a + 'T' + b + ':00Z'); } return t; };
$('later').onclick = laterWin;

/* Going from screen to screen */""")
a=once(a,"['Undo a mistake',","['Publish on a day I choose', 'later schedule plan time date wait monday tomorrow', () => { if ($('later').hidden) toast('Change something first. Then press Publish later at the top.'); else laterWin(); }], ['Undo a mistake',")
i=a.index("for (let n = 0; ; n++) { try { const [d, h, l]");k=a.index("break; } catch",i);a=a[:k]+"laterDue(); "+a[k:]
a=once(a,"w + (w === 1 ? ' change to publish' : ' changes to publish')","w + (w === 1 ? ' change' : ' changes') + (innerWidth < 561 ? '' : ' to publish')")
open(D+'admin.js','w').write(a)
h=open(D+'index.html').read()
h=once(h,'<button type="button" id="publish" disabled>Publish</button>','<button type="button" id="later" hidden>Publish later</button><button type="button" id="publish" disabled>Publish</button>')
n=h.index('</style>');h=h[:n]+"""#laterw{border:0;border-radius:14px;padding:26px 28px 24px;width:min(480px,calc(100vw - 24px));color:#0E2027;background:#F7FAF9;box-shadow:0 24px 70px #0008}#laterw::backdrop{background:#0A171DA6}#laterw h2{margin:0 0 14px;font:400 28px/1.2 Marcellus,Georgia,serif}#laterw .two{display:grid;grid-template-columns:1.3fr 1fr;gap:14px;margin-top:10px}#laterw .big{width:100%;margin:6px 0 12px}#laterw .big:disabled{opacity:.45}#later[hidden]{display:none}
@media(max-width:560px){#top #later{padding:0 10px!important;font-size:14.5px}#top #see{display:none}#state{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;line-height:1.2}#laterw{padding:20px 18px}}
"""+h[n:]
open(D+'index.html','w').write(h)
