"""Library has its own button on Home and its own page; Courses keeps By subject and By year."""
import re
def once(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:110]); return t.replace(a,b)
def world(w): return w
CSS="""/* the Library page: the Courses page without its row */
body.lib #cvn{display:none}body.lib #courses #cv#cv{top:var(--hd)}
"""
def page(x):
    a='<button type="button" data-page="courses"><span data-t="Courses">Courses</span></button>'
    x=once(x,a,a+'<button type="button" data-page="library"><span data-t="Library">Library</span></button>')
    assert '*100%/2' in x; x=x.replace('*100%/2','*100%/3')
    k=x.rindex("</style>");return x[:k]+CSS+x[k:]
def site(s):
    s=once(s,"['By subject', 'By year', 'Library'].forEach((t, i) => N9","['By subject', 'By year'].forEach((t, i) => N9")
    s=once(s,"PG = ['courses', 'schedule', 'files']","PG = ['courses', 'library', 'schedule', 'files']")
    s=once(s,"open4 = () => tab === 'courses' ? 'courses' :","isLib = () => document.body.classList.contains('lib'), open4 = () => tab === 'courses' ? (isLib() ? 'library' : 'courses') :")
    s=once(s,"if (n === 'courses') go('courses', false); else if","if (n === 'courses' || n === 'library') { const l = n === 'library', q = $('#q'); if (l !== isLib()) { if (dlg.open) dlg.close(); if (q.value) { q.value = ''; q.dispatchEvent(new Event('input', { bubbles: true })); } } document.body.classList.toggle('lib', l); $('#ask h2 label').textContent = l ? 'Library' : 'Courses'; $('#courses').setAttribute('aria-label', l ? 'Library' : 'Courses'); if (cvNow !== 2) kept9 = cvNow; cvNow = l ? 2 : kept9; if (cvSet) cvSet(cvNow); go('courses', false); } else if")
    s=once(s,"let openPart = () => {}, cvSet,","let openPart = () => {}, kept9 = 0, cvSet,")
    s=once(s,"if (here() === 'courses') turn(here()); }","if (here() === 'courses' || here() === 'library') turn(here()); }")
    s=once(s,"{ took.cv = m.cv; cvSet(m.cv); }","{ took.cv = kept9 = m.cv; if (cvNow !== 2) cvSet(m.cv); }")
    s=once(s,"attributeFilter: ['data-tab'] }); cvSet(0); if (tab","attributeFilter: ['data-tab'] }); cvSet(cvNow); if (tab")
    return s
