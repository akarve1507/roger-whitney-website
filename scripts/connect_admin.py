"""The admin lives inside the website, at #admin, and shares one saved place with it."""
import re,shutil,os
D='/home/claude/admin/';O='/home/claude/one/'
def once(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:110]); return t.replace(a,b)
a=open(D+'admin.js').read()
i=a.index("tell({ ...look, boxes: ");j=a.index("at: screen === 'cpage'",i);k=a.index("pace: s.pace || {}, again:",j);l=a.index("sheet: screen === 'files'",k)
a=a[:i]+"tell({ ...look, ...window.Live.of(s, o), "+a[j:k]+a[l:]
a=once(a,"const use = async (n) => { try { return window.claude && window.claude.use ? await window.claude.use(n) : null; } catch (e) { return null; } };","""const home0 = (() => { try { if (parent !== window && parent.claude && parent.claude.use) return parent.claude; } catch (e) {} return window.claude || null; })(), use = async (n) => { try { return home0 && home0.use ? await home0.use(n) : null; } catch (e) { return null; } };
/* Someone who may not change the website sees one line and the way back */
const guest = () => { clearTimeout(opening); store = 'off'; const d = $('door'); d.replaceChildren(el('h1', { textContent: 'This page is for ' + FIRST.words.name }), el('button', { type: 'button', textContent: 'Open the website', onclick: openSite }), el('button', { type: 'button', className: 'again', textContent: 'Try again', onclick: () => location.reload() })); d.hidden = false; for (const k of ['top', 'work', 'start', 'side', 'photos', 'history', 'check', 'help']) $(k).inert = true; document.body.classList.add('out', 'guest'); };""")
a=once(a,"if (!db) { clearTimeout(opening); store = 'off'; unlock(); status(); render(); return; }","if (home0 && (!db || !assets)) { guest(); return; } if (!db) { clearTimeout(opening); store = 'off'; unlock(); status(); render(); return; }")
a=once(a,"$('menub').onclick = () =>","$('tosite').onclick = () => openSite(); $('menub').onclick = () =>")
a=once(a,"let toastTimer = 0,","/* The website itself, as visitors see it */\nconst openSite = async () => { commit(); for (let n = 0; n < 40 && store === 'on' && (jobs.size || writing); n++) await new Promise((r) => setTimeout(r, 150)); if (parent !== window) { parent.postMessage({ open: 'website' }, '*'); return; } location.href = 'index.html'; };\nlet toastTimer = 0,")
a=once(a,"Their order here is their order in the menu.","Your visitors find them in the Library, in this order.")
a=once(a,"toast(e ? 'Live now: ' + e.what : 'Everything is live',","toast(e ? 'On your website now: ' + e.what : 'Your website has your changes now',")
# what is saved or uploaded is made by the website's own page, or the store refuses it
a=once(a,"await db.doc(path).set(data)","await db.doc(path).set(plainData(data))")
a=once(a,"assets.upload(blob))","assets.upload(ownBlob(blob)))")
a=once(a,"let db = null, assets = null,","const up0 = (() => { try { return parent !== window && parent.claude && parent.claude.use ? parent : window; } catch (e) { return window; } })(), plainData = (d) => up0.JSON.parse(JSON.stringify(d)), ownBlob = (b) => up0 === window ? b : new up0.Blob([b], { type: b.type });\nlet db = null, assets = null,")
# the hidden preview rests on the screens that do not show it, also when it loads later than the screen
R="try { const w = frame.contentWindow.World; if (w && lobby !== !!w.resting) { w.resting = lobby; w.paused = lobby; } } catch (e) {}"
a=once(a,R,"restNow(lobby);")
a=once(a,"/* The website itself, as visitors see it */","/* The preview does not draw while it is hidden */\nlet lobbyNow = true; const restNow = (v = lobbyNow) => { lobbyNow = v; try { const w = frame.contentWindow.World; if (w && v !== !!w.resting) { w.resting = v; w.paused = v; } } catch (e) {} };\n/* The website itself, as visitors see it */")
a=once(a,"if (m.home === 'ready') { awake = true;","if (m.home === 'ready') { awake = true; restNow();")
open(D+'admin.js','w').write(a)
h=open(D+'index.html').read()
h=once(h,'<script src="mix.js">','<script src="live.js"></script><script src="mix.js">')
m=re.search(r'<button[^>]*id="logout"[^>]*>|<button[^>]*id="larger"[^>]*>',h);assert m,'side buttons'
h=h[:m.start()]+'<button type="button" id="tosite">Open the website</button>'+h[m.start():]
n=h.index('</style>');h=h[:n]+"#links{scrollbar-width:thin}#links .web *{overflow-wrap:normal!important;word-break:normal!important}#feet #tosite{grid-column:1/-1;flex:1 0 100%;text-align:left}\nbody.guest :is(#side,#top,#start,#work){visibility:hidden!important}body.guest #door#door{align-content:center;gap:16px;color:#0E2027;text-shadow:none}body.guest #door h1{font-size:clamp(32px,4.4vw,64px);max-width:16em;margin-bottom:14px}body.guest #door button{min-height:52px;padding:0 28px;border:1px solid #0E2027;border-radius:4px;background:#0E2027;color:#fff;font:600 18px Mona,Arial,sans-serif}body.guest #door .again{background:#fff;color:#0E2027}\n"+h[n:]
open(D+'index.html','w').write(h)
shutil.copy('/tmp/live.js',D+'live.js')
g=open(D+'page.js').read()
if 'm.page.back' not in g:
    g=once(g,"at = 0; page = m.page; }","at = 0; page = m.page; document.body.classList.toggle('site', !!m.page.back); }");open(D+'page.js','w').write(g)
    g=open(D+'page.html').read();g=once(g,'</style>','.site #back#back{min-height:48px;padding:0 22px;border-radius:3px;background:#0E2027;color:#fff;margin-bottom:10px}\n</style>');open(D+'page.html','w').write(g)
# the website: its own scripts, or the admin when the address ends in #admin
w=open(O+'index.html').read()
w=once(w,'<script src="data.js"></script><script src="rule.js"></script><script src="three.min.js"></script><script src="world.js"></script><script src="site.js"></script>',"""<script>
{ const admin = () => location.hash === '#admin', at = admin(); addEventListener('hashchange', () => { if (admin() !== at) location.reload(); });
if (at) { document.title = 'Whitney website admin'; const f = document.createElement('iframe'); f.src = 'admin.html'; f.title = 'Admin'; f.id = 'pg9'; document.body.replaceChildren(f); addEventListener('message', (e) => { if (e.source === f.contentWindow && e.data && e.data.open === 'website') location.hash = 'home'; }); document.documentElement.className = ''; }
else for (const s of ['data.js', 'rule.js', 'three.min.js', 'kit.js', 'live.js', 'mix.js', 'world.js', 'site.js']) { const e = document.createElement('script'); e.src = s; e.async = false; document.body.append(e); } }
</script>""")
w=once(w,'<style>',"<script>if (location.hash !== '#admin') document.documentElement.className = 'hold';</script>\n<style>",w.count('<style>')) if w.count('<style>')==1 else w.replace('<style>',"<script>if (location.hash !== '#admin') document.documentElement.className = 'hold';</script>\n<style>",1)
open(O+'index.html','w').write(w)
for f in ['kit.js','admin.js','home.html','photo.js','fonts.js','mix.js','live.js','edit.js','page.html','page.js','cut-data.js','selfie_segmentation.js','selfie_segmentation_solution_simd_wasm_bin.js','mediapipe-LICENSE.txt']: shutil.copy(D+f,O+f)
shutil.copy(D+'index.html',O+'admin.html');shutil.copytree(D+'sky',O+'sky',dirs_exist_ok=True)
