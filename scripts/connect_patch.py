"""The website reads what the admin published. The bar of choices is gone from the website; every choice stays in the admin."""
import re
def once(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:110]); return t.replace(a,b)
CSS="""
/* the choices are made in the admin */
#ways#ways{display:none!important}
html.hold #home .box{opacity:0;animation:late9 .3s 3.5s forwards}@keyframes late9{to{opacity:1}}#home .box{transition:opacity .35s}
#pg9{position:fixed;inset:0;z-index:90;width:100%;height:100%;border:0;background:#DCE6E8}
"""
def page(x):
    k=x.index("</style>");return x[:k]+CSS+x[k:]
def site(s):
    s=once(s,"let openPart = () => {}, kept9","let live9 = null, more9 = [], openOwn = () => {}, openPart = () => {}, kept9")
    s=once(s,"if (document.documentElement.dataset.admin !== undefined) { document.body.classList.add('preview'); const set =","{ const inAdmin = document.documentElement.dataset.admin !== undefined, back0 = (m) => { if (inAdmin) parent.postMessage(m, '*'); }; let same0 = ''; if (inAdmin) document.body.classList.add('preview'); const set =")
    s=once(s,"addEventListener('message', (e) => { if (e.source !== parent) return; const m = e.data || {}; if (took) took(m);","const hear = (m) => { if (took) took(m);")
    s=once(s,"parent.postMessage({ home: 'noportrait' }, '*')","back0({ home: 'noportrait' })",2)
    s=once(s,"parent.postMessage({ home: 'portrait' }, '*')","back0({ home: 'portrait' })")
    s=once(s,"getAttribute('aria-pressed') === 'true').click(); } });\nparent.postMessage({ home: 'ready' }, '*'); }","""getAttribute('aria-pressed') === 'true').click(); }
/* his own pages stand in the Library, and the class of this semester in the list by year */
if (m.more || m.course) { if (m.more) more9 = m.more; const k = JSON.stringify([more9.map((p) => [p.id, p.title, p.intro]), course]); if (k !== same0) { same0 = k; if (cvSet) cvSet(cvNow); } } };
if (inAdmin) { addEventListener('message', (e) => { if (e.source === parent) hear(e.data || {}); }); back0({ home: 'ready' }); } else live9 = hear; }""")
    # nothing is remembered from the time of trying things out
    s=once(s,"try { localStorage.setItem('whitney-way5', n); } catch (e) {} fit2();","fit2();")
    s=once(s,"let n0 = 0; try { n0 = +localStorage.getItem('whitney-way5') || 0; } catch (e) {}","let n0 = 0;")
    s=once(s,"store = (k, v) => { if (!admin) try { localStorage.setItem('whitney-' + k, v); } catch (e) {} }, had = (k) => { if (admin) return null; try { return localStorage.getItem('whitney-' + k); } catch (e) { return null; } };","store = () => {}, had = () => null;")
    s=once(s,"if (k === 'find' || k === 'all') try { localStorage.setItem('whitney-sched', k); } catch (e) {} ","")
    s=once(s,"let k = null; try { k = localStorage.getItem('whitney-sched'); } catch (e) {} mode = k || (SET.first ? 'all' : 'find');","mode = SET.first ? 'all' : 'find';")
    s=once(s,"part('main', 'Covid Dashboard', 'Charts he built in Julia', '1 page'))),","part('main', 'Covid Dashboard', 'Charts he built in Julia', '1 page')), ...(more9.length ? [sec('More pages', ...more9.map((p) => { const b = part('', p.title, (p.intro || '').split('\\n')[0].slice(0, 90), 'Open'); b.onclick = () => openOwn(p, b); return b; }))] : [])),")
    i=s.rindex("})();")
    return s[:i]+"""
/* What he published in the admin. The page waits a moment for it the first time, and changes by itself while it is open */
{ let P9 = null, from9 = null, now9 = null; const look9b = () => ({ sky: now9 ? now9.sky : 0, face: now9 ? now9.face : 0, fonts: now9 ? now9.fonts : {}, editing: false }), shut9 = () => { if (!P9) return; P9.remove(); P9 = null; document.body.inert = false; if (from9 && from9.isConnected) from9.focus({ preventScroll: true }); };
openOwn = (p, b) => { from9 = b; P9 = el('iframe', { id: 'pg9', src: 'page.html', title: p.title }); P9.page = p; document.documentElement.append(P9); document.body.inert = true; };
addEventListener('message', (e) => { if (!P9 || e.source !== P9.contentWindow || !e.data) return; if (e.data.home === 'ready') { P9.contentWindow.postMessage({ ...look9b(), page: { ...P9.page, home: 'Back', back: true } }, '*'); P9.focus(); P9.contentWindow.addEventListener('keydown', (x) => { if (x.key === 'Escape') shut9(); }); } if (e.data.go === 'home') shut9(); });
if (live9) { const H = document.documentElement, KEY = 'whitney-live'; let state = null, last = '', photo = 'portrait.jpg', waits = H.classList.contains('hold'), json = '';
const begin = () => { if (!waits) return; waits = false; H.classList.remove('hold'); W.paused = false; };
const show = () => { if (!state) return; let m; try { m = window.Live.of(state, window.Mix.look(state, Date.now())); } catch (e) { console.warn(e); return; } const k = JSON.stringify(m); if (k === last) return; last = k; now9 = m; const n = { ...m }; if (n.portrait === photo) delete n.portrait; else photo = n.portrait; live9(n); };
const take = (j) => { if (typeof j !== 'string' || j === json) return; try { state = JSON.parse(j); json = j; } catch (e) { return; } show(); };
if (waits) W.paused = true; let kept = null; try { kept = localStorage.getItem(KEY); } catch (e) {} if (kept) { take(kept); begin(); } setTimeout(begin, 1800);
(async () => { let db = null; try { db = window.claude && window.claude.use ? await window.claude.use('db') : null; } catch (e) {} if (!db) { begin(); return; }
db.doc('site/home').onSnapshot((s) => { if (s.exists) { const j = s.data().json; take(j); try { localStorage.setItem(KEY, j); } catch (e) {} begin(); } else if (!s.metadata || !s.metadata.fromCache) begin(); }, () => begin()); })();
/* an announcement ends on its day, and a look that changes by itself changes on time */
setInterval(() => { if (tab === 'home' && !dlg.open) show(); }, 60000); } }
"""+s[i:]
