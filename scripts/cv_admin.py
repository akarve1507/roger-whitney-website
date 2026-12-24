"""Admin: the Courses page and the Schedule page, each with its own place in the menu."""
D='/home/claude/admin/'
def once(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]); return t.replace(a,b)
a=open(D+'admin.js').read()
a=once(a,", OPENS = [['Beside him'",", COURSES5 = [['Contents page', 'Every course on one page, by subject'], ['Year by year', 'Every year, with the courses you taught in it']], OPENS = [['Beside him'")
a=once(a,"Object.assign(FIRST, { way: 0,","Object.assign(FIRST, { cv: 0, cedit: {}, sch: { spring: true, fall: true, all: true, first: 0, plan: true, rooms: true, cal: true, his: true, note: '', lists: {} }, way: 0,")
a=once(a,"has: ['home', 'files', 'look']","has: ['home', 'cpage', 'splan', 'files', 'look']")
a=once(a,"for (const k in o.sites) if (o.sites[k].has.includes('home') && !o.sites[k].has.includes('look'))","for (const k in o.sites) if (o.sites[k].has.includes('home') && !o.sites[k].has.includes('cpage')) { const h = o.sites[k].has.slice(); h.splice(h.indexOf('home') + 1, 0, 'cpage', 'splan'); o.sites[k].has = h; } o.cedit = { ...s.cedit }; o.sch = { ...FIRST.sch, ...s.sch, lists: { ...(s.sch || {}).lists } }; for (const k in o.sites) if (o.sites[k].has.includes('home') && !o.sites[k].has.includes('look'))")
a=once(a,"icons: s.icons || 0, pace","icons: s.icons || 0, cv: s.cv < 2 ? s.cv : 0, cedit: s.cedit || {}, sch: s.sch || FIRST.sch, at: screen === 'cpage' ? 'courses' : screen === 'splan' ? 'schedule' : '', pace")
a=once(a,"icons: ICONS5, turn: TURN,","icons: ICONS5, cv: COURSES5, turn: TURN,")
a=once(a,"|Contact icons|","|Contact icons|Courses page, the design|")
a=once(a,"['Change the page buttons'","['Change the Courses page', 'courses list name rename hide design contents year', () => go('cpage')], ['Put in a new class schedule', 'schedule page csv file list semester update classes', () => go('splan')], ['Change the page buttons'")
a=once(a,"files: ['Course files', () => go('files')],","cpage: ['Courses page', () => go('cpage')], splan: ['Schedule page', () => go('splan')], files: ['Course files', () => go('files')],")
a=once(a,"inSite = ['home', 'files',","inSite = ['home', 'cpage', 'splan', 'files',")
a=once(a,"files: filesScreen, history","files: filesScreen, cpage: () => coursesScreen(), splan: () => scheduleScreen(), history")
a=once(a,"look: 1, files: 2,","look: 1, files: 2, cpage: 2, splan: 2,")
a=once(a,"if (screen === 'files') addFiles(l);","if (screen === 'files') addFiles(l); if (screen === 'splan' && l[0]) takeList(l[0]);")
a=once(a,"const files = screen === 'files' ? $('dropfiles')","const files = screen === 'files' || screen === 'splan' ? $('dropfiles')")
a=once(a,"/* History */\n",open('/tmp/pages_admin.js').read()+"\n/* History */\n")
a=once(a,"if (c.p[0] === 'pace' && (!has || v == null)) return 'Normal';","if (c.p[0] === 'pace' && (!has || v == null)) return 'Normal'; if (c.p[0] === 'sch' && typeof v === 'boolean') return v ? 'On' : 'Off'; if (c.p[0] === 'sch' && c.p[1] === 'first') return v ? 'All classes' : 'Find a class'; if (c.p[0] === 'cedit' && !has) return 'Shown, with its first name';")
open(D+'admin.js','w').write(a)
h=open(D+'index.html').read()
h=once(h,'<div id="files" hidden></div>','<div id="files" hidden></div><div id="cpage" hidden></div><div id="splan" hidden></div>')
h=once(h,'<script src="mix.js">','<script src="data.js"></script><script src="mix.js">')
k=h.index('</style>');h=h[:k]+""".chg{list-style:none;margin:6px 0 14px}.chg li{padding:9px 0;border-top:1px solid var(--line)}.chg b{display:block;font-weight:600}#cpage h2,#splan h2{margin-top:24px}#cpage .rows .off .rt{opacity:.6}
"""+h[k:]
open(D+'index.html','w').write(h)
