import re
c,first,fonts,lines,board,paint=open('/tmp/parts.txt').read().split('\n#####\n')
def r(t,a,b):
    assert a in t,a[:70]; return t.replace(a,b)
fonts=r(fonts,"const usedBy = (k) => now.fonts[k] ? now.fonts[k][0] : k === 'all' ?","const usedBy = (k) => now.fonts[k] ? now.fonts[k][0] : k === 'pages' ? 'Same as the whole website' : k === 'all' ?")
fonts=r(fonts,"WHERE.map(","HOMEW.map(")
fonts=re.sub(r"\$\('pt'\)\.textContent = .*?; \$\('pick'\)\.hidden = false;","$('pt').textContent = 'Font for ' + whereName(k).replace(/^(The|This|All|Position|Education|Contact|Teaching)/, (x) => x.toLowerCase()).replace(/^His/, 'his'); $('pick').hidden = false;",fonts)
fonts=r(fonts,"const b = $('fonts').children[WHERE.findIndex((w) => w[0] === opener)];","const b = $('fonts').children[HOMEW.findIndex((w) => w[0] === opener)] || document.querySelector('[data-font=\"' + CSS.escape(opener) + '\"].b');")
fonts=r(fonts,"fontRows(); changed(); };","fontRows(); changed('Font for ' + whereName(where).replace(/^(The|This|All)/, (x) => x.toLowerCase()).replace(/^His/, 'his')); marksHome(); };")
fonts=r(fonts,"const setFont = (v) => {","const setFont = (v) => { apart();")
fonts=r(fonts,"onclick: () => { now.face = n; setFont(null); }","onclick: () => { apart(); now.face = n; delete now.fonts.all; setFont(null); }")
fonts=fonts.replace('tell({ face: now.face, fonts: now.fonts })','tellDraft({ face: now.face, fonts: now.fonts })');assert 'tellDraft' in fonts
i=fonts.index("const PAIR");j=fonts.index("\n",i);pair=fonts[i:j];fonts=fonts[:i]+fonts[j+1:]
paint=paint.replace('now.edit','edit');board=board.replace('now.edit','edit')
paint=r(paint,"b.onpointerdown = (e) => {","b.onpointerdown = (e) => { if (!edit) return;")
a=open('/tmp/a1.js').read().replace('//CONSTS',c.strip()+'\n'+pair).replace('//FIRST',first)
b=open('/tmp/a2.js').read()
for k,v in (('//FONTS',fonts),('//LINES',lines),('//BOARD',board),('//PAINT',paint)): b=r(b,k,v.strip())
t=a+b
assert t.count("$('all').inert = true;")==1 and t.count("$('pick').hidden = true; $('all').inert = false;")==1
t=t.replace("$('all').inert = true;","['all', 'rail', 'foot'].forEach((x) => { $(x).inert = true; });").replace("$('pick').hidden = true; $('all').inert = false;","$('pick').hidden = true; ['all', 'rail', 'foot'].forEach((x) => { $(x).inert = false; });")
open('/home/claude/admin/admin.js','w').write(t)
