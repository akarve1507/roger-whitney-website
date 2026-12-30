"""All classes: College, Subject and Level start closed. Old addresses of a class open that class."""
import sys
def one(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:70]); return t.replace(a,b)
def js(t):
    t=one(t,"const drawA = () => { LA = pickA();","let told8 = () => {}; const OPEN8 = new Set(), drawA = () => { told8(); LA = pickA();")
    t=one(t,"""rest = [el('h3', { textContent: 'College' }), el('div', {}, ...COL9.map(([k, n]) => tick(n, F9.col, k, subBox))), el('h3', { textContent: 'Subject' }), subs, el('h3', { textContent: 'Level' }), el('div', {}, ...LEV9.map((x, i) => tick(x[0], F9.lev, i)))];""",
"""some8 = (l) => !l.length ? 'All' : l.length < 3 ? l.join(', ') : l.length + ' chosen', part8 = (name, box, say) => { const now = el('span', { className: 'now8' }), d = el('details', { className: 'grp8', open: OPEN8.has(name) }, el('summary', {}, el('h3', { textContent: name }), now), box); d.tell = () => { now.textContent = say(); }; d.ontoggle = () => { if (d.open) OPEN8.add(name); else OPEN8.delete(name); ud9(); }; return d; },
    rest = [part8('College', el('div', {}, ...COL9.map(([k, n]) => tick(n, F9.col, k, subBox))), () => F9.col.size ? some8(COL9.filter(([k]) => F9.col.has(k)).map((x) => x[1])) : 'None chosen'), part8('Subject', subs, () => some8([...F9.sub].sort())), part8('Level', el('div', {}, ...LEV9.map((x, i) => tick(x[0], F9.lev, i))), () => some8([...F9.lev].sort().map((i) => LEV9[i][0].split(',')[0])))];
  told8 = () => rest.forEach((d) => d.tell());""")
    t=one(t,"P9.querySelector('details') && P9.querySelector('details').open","P9.querySelector('.s-more') && P9.querySelector('.s-more').open")
    t=one(t,"if (small) P9.querySelector('details').ontoggle = ud9;","if (small) P9.querySelector('.s-more').ontoggle = ud9;")
    t=one(t,"const open = (i) => { cur = i","window.openClass = (i) => open(i); const open = (i) => { cur = i")
    return t.rstrip()+"""
/* His old address sends people here with ?class=spring26/cs668. Open that class */
{ const q = new URLSearchParams(location.search).get('class');
  if (q && !document.documentElement.hasAttribute('data-admin')) {
    const k = 'courses/' + q.replace(/^\\/+|\\/+$/g, '') + '/', d = window.DOCS.find((x) => x[0].startsWith(k)), i = d ? d[2] : window.COURSES.findIndex((c) => (c[5] || '').includes('/' + k));
    history.replaceState(null, '', location.pathname); location.hash = 'courses';
    if (i >= 0) setTimeout(() => window.openClass(i), 700);
  } }
"""
CSS="""/*drop8*/.grp8{border-bottom:1px solid var(--hl)}.grp8 summary{display:flex;align-items:center;gap:14px;min-height:56px;cursor:pointer;list-style:none}.grp8 summary::-webkit-details-marker{display:none}#plan#plan #s-pane .grp8 h3{margin:0!important}.grp8 .now8{flex:1;min-width:0;text-align:right;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.grp8 summary::after{content:"";flex:none;width:9px;height:9px;margin:-5px 6px 0 2px;border:solid currentColor;border-width:0 2px 2px 0;transform:rotate(45deg);transition:transform .2s}.grp8[open] summary::after{transform:rotate(-135deg);margin-top:5px}.grp8[open]{padding-bottom:12px}.s-more>summary{text-decoration:none!important;justify-content:space-between}.s-more>summary::after{content:"";width:9px;height:9px;margin:-5px 6px 0 2px;border:solid currentColor;border-width:0 2px 2px 0;transform:rotate(45deg);transition:transform .2s}.s-more[open]>summary::after{transform:rotate(-135deg);margin-top:5px}.s-more .grp8 summary{text-decoration:none}.grp8 summary:hover h3{text-decoration:underline;text-underline-offset:5px;text-decoration-thickness:1px}
"""
def html(t):
    k=t.index('</style>'); return t[:k]+CSS+t[k:]
if __name__=='__main__':
    P=sys.argv[1]
    for f,g in(('site.js',js),('index.html',html)):
        t=open(P+f,encoding='utf8').read()
        if '/*drop8*/' in t or 'part8' in t: print('already',f);continue
        open(P+f,'w',encoding='utf8').write(g(t))
