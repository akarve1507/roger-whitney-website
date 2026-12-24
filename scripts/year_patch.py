"""Each year shows only its own files. The class he teaches now shows what is new, and earlier years are named as earlier years."""
def once(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:110]); return t.replace(a,b)
def world(w): return w
def page(x):
    k=x.rindex("</style>");return x[:k]+"""/* earlier years */
.soon{font-size:1.12em;line-height:1.5;max-width:34em;margin:0 0 6px!important}#files .pt.past{margin-top:22px}#files .pt.past h3{margin-bottom:4px}#files .past .lec{columns:1!important;display:block!important}
"""+x[k:]
def site(s):
    s=once(s,"else if (i >= 0) $('#cm').textContent = 'The material below is from ' + term(C[i]) + '.'; $('#yrs').hidden = true; added();","""if (i >= 0) { const m9 = /^([A-Z][a-z]+ \\d+)/.exec(course.dates || ''), y9 = /\\d{4}/.exec(course.term || ''), d9 = m9 && y9 ? new Date(m9[1] + ', ' + y9[0]) : null, past = newest(C.map((c, n) => n).filter((n) => C[n][3] === C[i][3] && byC[n].length)); const p9 = el('p', { className: 'soon', textContent: (d9 && d9 > new Date() ? 'Class starts ' + m9[1] + '. ' : '') + 'He teaches something new every year. This year’s lectures, assignments and files will be here.' }), b9 = part('Earlier years', 0, 'lec', past.map((n) => { const k = byC[n].filter((x) => DOCS[x][3] === 0 && !LEFT.test(DOCS[x][1])).length, a = row('#', term(C[n]), 0, k + ' lectures'); a.removeAttribute('target'); a.onclick = (e) => { e.preventDefault(); open(n); }; return a; })); b9.classList.add('past'); $('#kinds').replaceChildren(); dlg.classList.remove('shut'); $('#files').replaceChildren(...(extra.length ? [] : [p9]), b9); } $('#yrs').hidden = true; added();""")
    s=once(s,"if (old.length) box.append(el('h2', { className: 'old', textContent: 'From the last time he taught it' }), ...old);","if (old.length) box.append(...old);")
    return once(s,"parts = [part('Notes from related courses', 0,","$('#cm').textContent = 'The files for this class are not on his website.'; parts = [part('Related courses that have files', 0,")
