"""The Courses page for visitors: By subject, By year, Library, in one row of words. The Library is a plain list of what he shares beside his courses."""
import json,collections
def once(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:110]); return t.replace(a,b)
def world(w): return w
K=collections.Counter(i[1] for i in json.load(open('/home/claude/one/files/list.json')))
CSS=r"""/* By subject, By year, Library */
body:has(#shelf:not([hidden])) #courses{visibility:hidden}body[data-tab=courses] #ways#ways#ways{display:none!important}
#cvn{position:absolute;left:var(--g);right:var(--g);top:var(--hd);height:58px;display:flex;align-items:end;gap:clamp(20px,2.6vw,50px);border-bottom:1px solid var(--hl);z-index:2}#cvn button{border:0;border-bottom:3px solid #0000;background:none;color:inherit;font:600 clamp(18px,1.3vw,27px)/1.2 var(--fb),Arial,sans-serif;min-height:50px;padding:4px 1px;white-space:nowrap}#cvn button:is(:hover,[aria-pressed=true]){border-color:#E8912A}#cvn button:hover{color:var(--am)}#cvn button:focus-visible{outline:3px solid #E08A1E;outline-offset:-3px}
#courses #cv#cv{top:calc(var(--hd) + 59px)}#courses:has(#out:not([hidden])) #cvn,body[data-tab=courses]:has(#dlg[open]) #cvn{visibility:hidden}
.v9{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 clamp(40px,6vw,130px);align-items:start}.v9 h3{font:400 clamp(24px,min(2vw,4vh),42px)/1.2 var(--fh),Georgia,serif;margin-bottom:6px!important}.v9 section+section h3{margin-top:clamp(20px,4vh,46px)!important}.v9 .cl{min-height:64px;padding:11px 2px;color:inherit;text-decoration:none}.v9 .cl b{font-weight:600;font-size:1.05em}.v9 .cl small{display:block;font-size:.88em;font-weight:400;line-height:1.4;opacity:.86;margin-top:2px;text-wrap:pretty}.v9 .cl span{font-size:.92em}.v9 div.cl:hover{padding-left:2px;background:none;border-color:var(--hl)}
@media(max-width:760px),(max-aspect-ratio:21/20){#cvn{height:52px;gap:22px}#cvn button{font-size:18px;min-height:46px}#courses #cv#cv{top:calc(var(--hd) + 53px)}.v9{grid-template-columns:minmax(0,1fr)}.v9>div+div h3:first-child{margin-top:28px!important}#cv .v9 .cl{flex-direction:row;gap:14px}}
@media(min-aspect-ratio:21/20) and (max-height:520px){#cvn{height:44px}#cvn button{font-size:16px;min-height:42px}#courses #cv#cv{top:calc(var(--hd) + 45px)}}
"""
def page(x):
    k=x.rindex("</style>");x=x[:k]+CSS+x[k:]
    # the old, hidden links to his old website go
    return once(x,'<a class="btn b" href="https://eli.sdsu.edu/java-SDSU/index.html" target="_blank" rel="noopener">Java library</a><a class="btn b" href="https://eli.sdsu.edu/SmalltalkCode/index.html" target="_blank" rel="noopener">Smalltalk library</a>','')
LIB='''(v) => { const part = (p, t, d, n) => { const b = el('button', { type: 'button', className: 'cl' }), q = el('b', { textContent: t }); q.append(el('small', { textContent: d })); b.append(q, el('span', { textContent: n })); b.onclick = () => openPart(p, b); return b; }, paper = (t, j, u) => { const b = u ? el('a', { className: 'cl', href: u, target: '_blank', rel: 'noopener' }) : el('div', { className: 'cl' }), q = el('b', { textContent: t }); q.append(el('small', { textContent: j })); b.append(q); if (u) b.append(el('span', { textContent: 'Read' })); return b; }, sec = (h, ...l) => { const q = el('section'); q.append(el('h3', { textContent: h }), ...l); return q; }, col = (...l) => { const d = el('div'); d.append(...l); return d; };
v.append(col(sec('For his students', part('art', 'The Art of Programming', 'Short videos on writing better code', '%ART% videos'), part('course', 'Code and data', 'Sample code and data from his courses', '%COURSE% files'), part('manuals', 'Reference manuals', 'Manuals he kept close at hand for his students', '%MANUALS% pages')), sec('Software he shares', part('java', 'Java Library', 'Tools for forms, servers, tables and files', '%JAVA% files'), part('smalltalk', 'Smalltalk Library', 'Smalltalk code written, looked after or shared by SDSU', '%SMALLTALK% files')), sec('Made with public data', part('main', 'Covid Dashboard', 'Charts he built in Julia', '1 page'))),
col(sec('His papers', paper('Correlation Structure of Landscapes of NP-Complete Optimization Problems at Finite Temperatures', 'Open Systems & Information Dynamics, 2004', 'https://researchr.org/publication/GehringSWS04'), paper('Multiplying Schur Functions', 'Journal of Algorithms, 1984. It gave the Remmel-Whitney rule its name.'), paper('A Bijective Proof of the Generating Function for the Number of Reverse Plane Partitions via Lattice Paths', 'Linear and Multilinear Algebra, 1984', 'https://doi.org/10.1080/03081088408817610'), paper('Tableaux and Matrix Correspondences', 'Journal of Combinatorial Theory, Series A, 1983', 'https://doi.org/10.1016/0097-3165(83)90017-1'), paper('A Bijective Proof of the Hook Formula for the Number of Column Strict Tableaux with Bounded Entries', 'European Journal of Combinatorics, 1983', 'https://doi.org/10.1016/S0195-6698(83)80008-0')))); }];'''
for k in K: LIB=LIB.replace('%'+k.upper()+'%',str(K[k]))
def site(s):
    s=once(s,"mark, { passive: true }); mark(); }];","mark, { passive: true }); mark(); },\n"+LIB)
    s=once(s,"Math.max(0, Math.min(1, n | 0)); const v = el('div', { className: 'v v' + [5, 7][cvNow] });","Math.max(0, Math.min(2, n | 0)); [...N9.children].forEach((b, i) => b.setAttribute('aria-pressed', i === cvNow)); const v = el('div', { className: 'v v' + [5, 7, 9][cvNow] });")
    s=once(s,"UD = el('div', { id: 'cvud', hidden: true }); SEC.append(V, UD);","UD = el('div', { id: 'cvud', hidden: true }), N9 = el('div', { id: 'cvn' }); N9.setAttribute('role', 'group'); N9.setAttribute('aria-label', 'Show'); ['By subject', 'By year', 'Library'].forEach((t, i) => N9.append(el('button', { type: 'button', textContent: t, onclick: () => cvSet(i) }))); SEC.append(N9, V, UD);")
    s=once(s,"let cvSet, cvNow = 0,","let openPart = () => {}, cvSet, cvNow = 0,")
    s=once(s,"row(5, ['Contents page', 'Year by year'],","row(5, ['By subject', 'By year'],")
    s=once(s,"if (m.cv != null && m.cv !== cvNow) cvSet(m.cv);","if (m.cv != null && m.cv !== took.cv) { took.cv = m.cv; cvSet(m.cv); }")
    # the shelf gives the focus back to the line it was opened from
    s=once(s,"else $('#tofiles').focus({ preventScroll: true }); };","else (ret9 && ret9.isConnected ? ret9 : $('#tofiles')).focus({ preventScroll: true }); ret9 = null; };")
    s=once(s,"$('#tofiles').onclick = () => show2();","let ret9 = null; openPart = (p, b) => { ret9 = b; $('#sf').value = ''; show2(p); }; $('#tofiles').onclick = () => show2();")
    return s
