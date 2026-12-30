# The class he teaches now as a full page, and a pin for the reading controls
import sys
R=sys.argv[1] if len(sys.argv)>1 else '/home/claude/one/'
def rw(f,g):
    t=open(R+f).read(); n=g(t); open(R+f,'w').write(n)
def sub(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:90]); return t.replace(a,b)
CSS='''/*pro9*/
#dlg.n9 h2{text-wrap:balance}
#dlg.n9 #cf#cf{grid-template-columns:repeat(4,auto);justify-content:space-between;gap:0 clamp(16px,2vw,48px);margin:clamp(10px,2vh,26px) 0 0;padding:clamp(12px,1.8vh,22px) 0;border-block:1px solid #0E202740}#dlg.n9 #cf .fx{display:grid;gap:3px;align-content:start}#dlg.n9 #cf dt{font-size:clamp(14.5px,.75vw,20px)}#dlg.n9 #cf dd{font-size:clamp(17px,.95vw,26px);font-weight:600;line-height:1.3}
#dlg.n9 .soon{max-width:none;font-size:clamp(17px,.92vw,24px);margin:0 0 clamp(14px,2.4vh,30px)!important}
.y9{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:8px}.y9 h3{font:400 clamp(24px,1.35vw,36px)/1.15 var(--fh,Marcellus),Georgia,serif;margin:0 auto 0 0}#dlg .y9 button{min-height:44px;padding:0 16px;border:1.5px solid #0E2027;border-radius:4px;background:#ffffffb0;color:#0E2027;font-weight:600;font-size:16px}#dlg .y9 button[aria-pressed=true]{background:#0E2027;color:#fff}#dlg .y9 button:hover:not([aria-pressed=true]){background:#fff}
#dlg.n9 .t9{columns:2 240px;column-gap:clamp(20px,2vw,44px)}#dlg.n9 .t9 a{break-inside:avoid}
@media(max-width:700px){#dlg.n9 #cf#cf{grid-template-columns:1fr 1fr;gap:12px 16px}#dlg.n9 .t9{columns:1}}
@media(max-aspect-ratio:21/20){body:not(.fold) #dlg#dlg.n9{inset:0;height:100dvh;box-shadow:none}}
#dlg#dlg .y9 h3{font:400 clamp(23px,1.35vw,36px)/1.15 var(--fh,Marcellus),Georgia,serif;margin:0 auto 0 0}
@media(min-width:1900px) and (min-height:900px){#shelf:not(.read) :is(#sh,#sl>*){zoom:1.3}#shelf:not(.read) #sp{zoom:1.18}}
@media(max-aspect-ratio:21/20) and (pointer:fine){#courses#courses #cv{box-sizing:border-box;border-bottom:64px solid transparent;background-clip:padding-box;-webkit-mask-image:none;mask-image:none;clip-path:inset(0 0 64px 0)}#courses#courses #cvud{display:flex;flex-direction:row;gap:8px;bottom:10px;top:auto;height:44px}}
#shelf.nav #rk,#shelf.read #rk{display:inline-block}#rk[aria-pressed=true]::before{content:"";display:inline-block;width:8px;height:8px;border-radius:50%;background:#F6B25F;margin-right:7px;vertical-align:1px}
#shelf.read.pin9 #sl#sl{top:var(--hh,60px);bottom:var(--ha,56px);padding-block:10px 14px}#shelf.read.pin9 #tab9{display:none!important}
@media(max-width:1000px),(max-aspect-ratio:21/20){#shelf.read #rk{position:absolute;right:10px;top:8px;height:42px}#shelf.nav #rk{right:100px}}
@media(max-height:520px){#shelf.read #rk#rk{top:5px;right:10px}#shelf.nav #rk#rk{right:100px}#shelf.read #sh#sh#sh{padding-right:178px}#shelf.read #sb#sb{font-size:0;width:46px;padding:0}#shelf.read #sb#sb::before{left:19px}#shelf.read #sh#sh#sh{padding-left:66px}}
</style>'''
def html(t):
    t=sub(t,'body.lft:not(.fold) #dlg#dlg[data-way="1"]{width:calc(100vw - 2*max(20px,58px*var(--k)) - 2*var(--off,0px))}\n','')
    t=t[:t.rfind('</style>')]+CSS+t[t.rfind('</style>')+8:]
    return sub(t,'<button type="button" id="rx">','<button type="button" id="rk"></button><button type="button" id="rx">')
rw('index.html',html)
def js(t):
    t=sub(t,"f.replaceChildren(...rows.flatMap(([a, v]) => [el('dt', { textContent: a }), el('dd', { textContent: v })])); f.hidden = !rows.length;","f.replaceChildren(...rows.map(([a, v]) => { const d = el('div', { className: 'fx' }); d.append(el('dt', { textContent: a }), el('dd', { textContent: v })); return d; })); f.hidden = !rows.length; dlg.classList.toggle('n9', !!isNow);")
    a=t.index("const p9 = el('p', { className: 'soon'"); b=t.index("$('#kinds').replaceChildren(); dlg.classList.remove('shut');",a)
    t=t[:a]+'''const p9 = el('p', { className: 'soon', textContent: (d9 && d9 > new Date() ? 'Class starts ' + m9[1] + '. ' : '') + 'This semester’s lectures and assignments will appear here.' }), b9 = el('div', { className: 'pt' }), h9 = el('div', { className: 'y9' }), l9 = el('div', { className: 'lec num t9' }), t9 = el('h3'), show9 = (n) => { t9.textContent = 'Earlier lectures'; h9.querySelectorAll('[aria-pressed]').forEach((x) => x.setAttribute('aria-pressed', x.n9 === n)); l9.replaceChildren(...byC[n].map((x) => DOCS[x]).filter((x) => x[3] === 0 && !LEFT.test(x[1])).map((x, k) => row(url(x[0]), neat(x[1]), k + 1))); all9.onclick = () => open(n); all9.textContent = 'Open this class'; all9.setAttribute('aria-label', 'Open the ' + term(C[n]) + ' class'); }, all9 = el('button', { type: 'button' }); h9.append(t9, ...(past.length > 1 ? past.slice(0, 4).map((n) => { const x = el('button', { type: 'button', textContent: term(C[n]), onclick: () => show9(n) }); x.setAttribute('aria-pressed', 'false'); x.n9 = n; return x; }) : []), all9); if (past.length) show9(past[0]); b9.append(h9, l9); '''+t[b:]
    t=sub(t,"$('#cw').textContent = c[2] + ', ' + term(c);","dlg.classList.remove('n9'); $('#cw').textContent = c[2] + ', ' + term(c);")
    t=sub(t,"const set = (c, on) => S.classList.toggle(c, on),","const K = $('#rk'), pin = (on, keep) => { S.classList.toggle('pin9', on); K.textContent = on ? 'Unpin' : 'Pin'; K.setAttribute('aria-pressed', on); K.title = on ? 'Hide the controls while reading' : 'Keep the controls in view'; if (on) S.classList.remove('hid9'); if (keep) try { localStorage.setItem('reader-pin', on ? '1' : ''); } catch {} }; let was = false; try { was = !!localStorage.getItem('reader-pin'); } catch {} pin(was); K.onclick = () => pin(!S.classList.contains('pin9'), true); const set = (c, on) => S.classList.toggle(c, on && !(c === 'hid9' && S.classList.contains('pin9'))),")
    t=sub(t,"sec('Made with public data', part('main', 'Covid Dashboard', 'Charts he built in Julia', '1 page')), ","")
    t=sub(t,", main: ['Covid Dashboard', 'Charts he built in Julia from public health data.']","")
    t=sub(t,"LEFT = / fn$|","LEFT = / fn$|^ding!$|^about the rss|^screencasts$|")
    t=sub(t,"of = (k) => all.filter((d) => d[3] === k)","of = (k) => { const l = all.filter((d) => d[3] === k); return k === 2 ? l.sort((a, b) => neat(a[1]).localeCompare(neat(b[1]), 'en', { numeric: true })) : l; }")
    t=sub(t,"const l = all.filter((x) => x[3] === k); if (!l.length) return;","const l = all.filter((x) => x[3] === k); if (!l.length) return; if (k === 2) l.sort((a, b) => neat(a[1]).localeCompare(neat(b[1]), 'en', { numeric: true }));")
    t=sub(t,"if (b.dataset.p === part) b.setAttribute('aria-current', 'true');","if (b.dataset.p === part) { b.setAttribute('aria-current', 'true'); const P = $('#sp'); if (P.scrollWidth > P.clientWidth + 4) P.scrollLeft += b.getBoundingClientRect().left - P.getBoundingClientRect().left - 12; }")
    return t
rw('site.js',js)
import json
# Titles as a reader would want them: the file name says what the first page got wrong
T={'cs596_3/notes/winsock/lect11.html':'Windows Sockets','cs596_1/notes/NewXform/Xforms.html':'XForms, Part 2','cs596/notes/java/apiTables.html':'Java API Tables','cs596/notes/java/basic.html':'Java Basics','cs596/notes/java/basicTypeClass.html':'Java Basic Type Classes','cs596/notes/java/classes.html':'Java Classes','cs596/notes/java/control.html':'Java Control Structures','cs596/notes/java/inheritance.html':'Java Inheritance','cs596/notes/jdbc/jdbc.html':'JDBC','appletExamples/imageScaleFlicker/index.html':'Scaling an Image without Flicker','cs683/notes/types/types.pdf':'Squeak Types','cs535/assignments/exercise1/exercise1.html':'Exercise 1','cs635/notes/coupling/couplingLec.pdf':'Coupling, Lecture Slides','cs580/notes/Store/Store.pdf':'Store','spring07/cs580/notes/States2.pdf':'States, Part 2','ObjectCoupling.pdf':None,'cs635/notes/Template.pdf':'Template Method','cs535/notes/OOProgram.pdf':'Object-Oriented Programs','cs535/notes/Relationships.pdf':'Class Relationships','cs696/notes/Android15Graphics.pdf':'Graphics','cs635/notes/D11Cohesion.pdf':'Cohesion','fall16/cs696/notes/D07NestingTestingData.pdf':'Nesting, Testing, Data','courses/fall05/cs683/courseOverview/index.html':'Course Overview','spring25/cs696/notes/D13 Fine Tuning 1.pdf':'Fine-Tuning 1','spring25/cs696/notes/D14 Fine Tuning 2.pdf':'Fine-Tuning 2','spring25/cs696/notes/D18 News, Activation Steering, Performance Issues.pdf':'News, Activation Steering, Performance Issues','spring25/cs696/notes/D19 Prompt Engineering.pdf':'Prompt Engineering','spring25/cs696/notes/D20 News, LangChain.pdf':'News, LangChain','cs660/notes/redBlack/redBlack.html':'Red-Black Trees, B-Trees'}
W={'D05 pandaDataStructures slides':'Pandas Data Structures','D06 dataFrame':'Data Frames','D07 DataManipulation':'Data Manipulation','Fonts and WebView (Preliminary copy)':'Fonts and WebView','Creational Patterns -Factory Method, Prototype, Abstract Factory':'Creational Patterns: Factory Method, Prototype, Abstract Factory','Errata HelloServer, Client Remotes, LocalRegistry, Serialization':'Errata: HelloServer, Client Remotes, LocalRegistry, Serialization','Schedule By Time':'Schedule by Time'}
def data(t):
    i=t.find('window.DOCS=')+12;j=t.rindex(']')+1;D=json.loads(t[i:j]);used=set()
    for r in D:
        for k,v in T.items():
            if v and r[0].endswith(k) and '/'+k.split('/')[0] in '/'+r[0]: r[1]=v;used.add(k)
        r[1]=W.get(r[1],r[1])
        if r[3]==2 and '/notes/' in r[0] and r[2] in (79,91,93,94,95) and re.fullmatch(r'Assignment \d',r[1]): r[1]+=', Class Notes'
    print('titles not matched',[k for k,v in T.items() if v and k not in used])
    return t[:i]+json.dumps(D,ensure_ascii=False,separators=(',',':'))+t[j:]
import re
rw('data.js',data)
rw('files/list.json',lambda t:json.dumps([r for r in json.loads(t) if r[1]!='main'],ensure_ascii=False))
