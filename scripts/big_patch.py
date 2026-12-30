# Big screens: his photo keeps its soft tones, a course fills the screen, and a class in the year list shows what is in it when pointed at
import sys
R=sys.argv[1] if len(sys.argv)>1 else '/home/claude/one/'
def rw(f,g):
    t=open(R+f).read(); n=g(t); open(R+f,'w').write(n)
def sub(t,a,b,n=1):
    if b in t: return t
    assert t.count(a)==n,(t.count(a),a[:80]); return t.replace(a,b)
rw('world.js',lambda t:sub(t,'clamp(wd * 1.5 - .25, 0., .75)','clamp(wd * 1.5 - .25, .56, .75)',2))
CSS='''/*big9*/
@media not all and (max-aspect-ratio:21/20){@media(min-width:1200px) and (min-height:521px){
body.lft:not(.fold) #dlg#dlg[data-way="1"]{width:calc(100vw - 2*max(20px,58px*var(--k)) - 2*var(--off,0px))}
body.lft:not(.fold) #dlg#dlg[data-way="1"] #cd#cd#cd{padding:clamp(22px,3.2vh,44px) 0 clamp(22px,3.6vh,46px) 14px;gap:clamp(12px,2vh,26px)!important}
#dlg[data-way="1"] .lec.fit a{min-height:var(--rh);padding:0 6px;align-items:center;font-size:var(--rf);border-top:1px solid #0E202738}
#dlg[data-way="1"] .lec.fit a i{font-size:calc(var(--rf)*1.2)}#dlg[data-way="1"] .lec.fit a b{overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
}@media(min-width:1800px) and (min-height:900px){#dlg[data-way="1"] #cd#cd h2{font-size:clamp(54px,3vw,96px)}#dlg[data-way="1"] :is(#cw,#yt,#cx,#cm){font-size:clamp(20px,.95vw,30px)}#dlg#dlg[data-way="1"] #also :is(.prev,.next){font-size:19px}#dlg[data-way="1"] #kinds :is(a,button){font-size:21px;min-height:58px;padding-inline:22px}#dlg[data-way="1"] #files .pt+.pt{margin-top:0}}}
.clw{position:relative}.clw>.cl{width:100%}.qk{display:none}
@media(hover:hover) and (min-width:1100px){.clw>.qk{position:absolute;right:5.6em;top:0;bottom:0;display:flex;gap:9px;align-items:center;opacity:0;visibility:hidden;transition:opacity .16s}.clw:is(:hover,:focus-within)>.qk{opacity:1;visibility:visible}.clw:is(:hover,:focus-within)>.cl>b{text-decoration:underline;text-decoration-color:#E8912A;text-decoration-thickness:2px;text-underline-offset:6px}
#cv .qk button{border:1px solid #0E202766;border-radius:4px;background:#ffffffb3;padding:0 14px;min-height:40px;font-weight:600;font-size:.86em;white-space:nowrap}#cv .qk button i{font-style:normal;font-weight:500;opacity:.75;margin-left:7px}#cv .qk button:hover{background:#0E2027;color:#fff}}
</style>'''
rw('index.html',lambda t:t if '/*big9*/' in t else t[:t.rfind('</style>')]+CSS+t[t.rfind('</style>')+8:])
JS='''
/* A course fills a wide screen: the rows share the height that is there */
const fill9 = () => { const F = $('#files'), wide = dlg.open && dlg.dataset.way === '1' && innerWidth >= 1200 && innerHeight > 520 && innerWidth > innerHeight * 1.05; F.querySelectorAll('.pt:not(.past) .lec').forEach((l) => { const n = l.children.length; if (!wide || !n) { l.classList.remove('fit'); l.style.columns = ''; return; } if (l.hidden) return; const H = F.clientHeight - 6; let c = 2; if (innerWidth > 1800 && Math.ceil(n / 2) * 46 > H) c = 3; const r = Math.ceil(n / c), h = Math.max(46, Math.min(104, Math.floor(H / r))); l.classList.add('fit'); l.style.columns = c; l.style.setProperty('--rh', h + 'px'); l.style.setProperty('--rf', Math.max(17, Math.min(innerWidth > 1800 ? 27 : 21, h * .34)) + 'px'); }); };
{ let t9 = 0; const soon9 = () => { cancelAnimationFrame(t9); t9 = requestAnimationFrame(fill9); }; new MutationObserver(soon9).observe($('#files'), { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden'] }); new ResizeObserver(soon9).observe($('#files')); new MutationObserver(soon9).observe(dlg, { attributes: true, attributeFilter: ['open', 'data-way'] }); }
/* What is in a class, ready beside its name */
const quick9 = (b, i) => { const w = el('div', { className: 'clw' }), q = el('div', { className: 'qk' }), ds = byC[i].map((n) => DOCS[n]).filter((d) => !LEFT.test(d[1])), num = (k) => ds.filter((d) => d[3] === k).length, add = (t, n, go) => { const x = el('button', { type: 'button', textContent: t }); if (n) x.append(el('i', { textContent: n })); x.onclick = go; q.append(x); }; if (num(0)) add('Lectures', num(0), () => { shown = 'Lectures'; open(i); }); if (num(2)) add('Assignments', num(2), () => { shown = 'Assignments'; open(i); }); if (num(1)) add('Syllabus', 0, () => { open(i); const a = [...document.querySelectorAll('#kinds a')].find((x) => /syllabus/i.test(x.textContent)); if (a) a.click(); }); w.append(b); if (q.children.length) w.append(q); return w; };
'''
def js(t):
    if 'const fill9' in t: return t
    t=sub(t,"/* The Courses page, two ways */",JS.strip('\n')+"\n/* The Courses page, two ways */")
    return sub(t,"put(C[i][0], line(C[i][3], C[i][1] === 's' ? 'Spring' : 'Fall', i))","put(C[i][0], quick9(line(C[i][3], C[i][1] === 's' ? 'Spring' : 'Fall', i), i))")
rw('site.js',js)
