"""Admin: a speed for each animation, the six new lights, how a course opens, and the three page buttons."""
D='/home/claude/admin/'
def once(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:120]); return t.replace(a,b)
a=open(D+'admin.js').read()
a=once(a,"['Eclipse', 'Darkness, a burning ring, then light']]","['Eclipse', 'Darkness, a burning ring, then light'], ['Aurora', 'Northern lights over the water'], ['Rainbow', 'A rainbow draws itself across the sky'], ['Prism', 'White light goes through the glass and leaves as colors'], ['Comets', 'Shooting stars land on the panes and light them'], ['Lanterns', 'Paper lanterns rise from the water'], ['Golden ring', 'A ring of gold closes around your photo and opens out']], OPENS = [['Beside him', 'Your photo stays, the course opens on the left'], ['On his photo', 'The course opens on the photo itself'], ['Flying tiles', 'The lectures fly out of the tile as panes'], ['Projector', 'The tile throws the course onto a screen of light'], ['Out of the water', 'A sheet of glass rises from the water']], NAV = [['Boxes', 'Three plain boxes'], ['Glass panes', 'Cut like the panes of your photo'], ['In the water', 'Words with their reflection'], ['Medallions', 'A round picture above each word'], ['Small pictures', 'Engraved with lines, like your photo'], ['Rising sun', 'A small sun on each line rises when you point at it']], SPEEDS = ['Very slow', 'Slow', 'Normal', 'Fast', 'Very fast']")
a=once(a,"Object.assign(FIRST, { turn: 0,","Object.assign(FIRST, { way: 0, nav: 0, pace: { film: {}, light: {}, way: {} }, turn: 0,")
a=once(a,"film: o.film, again: s.again !== false,","film: o.film, way: s.way || 0, nav: s.nav || 0, pace: s.pace || {}, again: s.again !== false,")
a=once(a,"['water', 'water', WATER, 'Reflection']].forEach(([id, key, list, what]) => choices(","['water', 'water', WATER, 'Reflection'], ['way', 'way', OPENS, 'When a tile is clicked'], ['nav', 'nav', NAV, 'Page buttons']].forEach(([id, key, list, what]) => choices(")
a=once(a,"else if (now.mix.parts[key]) {","else if (now.mix.parts[key] && key !== 'way' && key !== 'nav') {")
a=once(a,"if (now.mix.how === 1) { now.mix.on = false;","if (key === 'way' || key === 'nav') { /* these two never change by themselves */ } else if (now.mix.how === 1) { now.mix.on = false;")
a=once(a,"if (key !== 'sky' && key !== 'water') tellDraft","if (key !== 'sky' && key !== 'water' && key !== 'nav') tellDraft")
a=once(a,"const LOOKS = ['mix', 'sky', 'film', 'light', 'water', 'fonts']","const LOOKS = ['mix', 'sky', 'film', 'light', 'water', 'way', 'nav', 'fonts']")
a=once(a,"press($('water'), now.water);","press($('water'), now.water); press($('way'), now.way || 0); press($('nav'), now.nav || 0); speeds();")
a=once(a,"const marksHome = () => {","""/* One speed for each animation. Five steps, two big buttons, and it plays at once */
const speeds = () => [['film', FILM, 'Opening film'], ['light', LIGHT, 'The light'], ['way', OPENS, 'When a tile is clicked']].forEach(([k, list, what]) => { const at = k === 'way' ? now.way || 0 : seen()[k], v = ((now.pace || {})[k] || {})[at] ?? 2, box = $('sp-' + k), was = [...box.querySelectorAll('button')].indexOf(document.activeElement), set = (d) => { apart(); const p = now.pace || {}; now.pace = { film: {}, light: {}, way: {}, ...p, [k]: { ...p[k], [at]: Math.max(0, Math.min(4, v + d)) } }; everything(); tellDraft({ play: k }); changed('Speed of ' + list[at][0]); marksHome(); }; box.replaceChildren(el('p', { className: 'lab', textContent: 'Speed of ' + list[at][0] }), el('div', { className: 'spd', role: 'group', aria: { label: 'Speed of ' + list[at][0] } }, el('button', { className: 'b', textContent: 'Slower', disabled: v === 0, onclick: () => set(-1) }), el('b', { textContent: SPEEDS[v], aria: { live: 'polite' } }), el('button', { className: 'b', textContent: 'Faster', disabled: v === 4, onclick: () => set(1) }))); if (was >= 0) { const b = box.querySelectorAll('button')[was]; (b.disabled ? box.querySelectorAll('button')[1 - was] : b).focus({ preventScroll: true }); } });
const marksHome = () => { speeds();""")
a=once(a,"{ const o = seen(); for (const [k, l] of [['sky', SKY]","set('way', OPENS[now.way || 0][0]); set('nav', NAV[now.nav || 0][0]); { const o = seen(); for (const [k, l] of [['sky', SKY]")
a=once(a,"const LISTS = { turn: TURN,","const LISTS = { way: OPENS, nav: NAV, turn: TURN,")
a=once(a,"if (c.p[0] === 'loop')","if (c.p[0] === 'pace') return SPEEDS[v] || 'Normal'; if (c.p[0] === 'loop')")
a=once(a,"if (!has || v === '' || v == null) return 'Empty';","if (c.p[0] === 'pace' && (!has || v == null)) return 'Normal'; if (!has || v === '' || v == null) return 'Empty';")
a=once(a,"['Reflection', 'water'], ['Fonts', 'fonts'],","['Reflection', 'water'], ['When a tile is clicked', 'way'], ['Page buttons', 'nav'], ['Speeds', 'pace'], ['Fonts', 'fonts'],")
a=once(a,"/^(Sky|Opening film|The light|Reflection|","/^(Sky|Opening film|The light|Reflection|When a tile is clicked|Page buttons|Speed of .*|")
a=once(a,"['Add a page', 'new","['Make an animation slower or faster', 'speed slow fast film light tile', () => jump('film')], ['Change the three page buttons', 'courses about schedule style', () => jump('nav')], ['Add a page', 'new")
open(D+'admin.js','w').write(a)
h=open(D+'index.html').read()
h=once(h,'<div class="list" id="film" role="group" aria-label="Opening film"></div>','<div class="sp" id="sp-film"></div><div class="list" id="film" role="group" aria-label="Opening film"></div>')
h=once(h,'<div class="list" id="flash"','<div class="sp" id="sp-light"></div><div class="list" id="flash"')
w='<details class="sec l" id="s-water">';i=h.index(w);j=h.index('</details>',i)+10
h=h[:j]+'<details class="sec l" id="s-way"><summary><b>When a tile is clicked</b><span></span></summary><div class="si"><div class="sp" id="sp-way"></div><div class="list" id="way" role="group" aria-label="When a tile is clicked"></div></div></details><details class="sec l" id="s-nav"><summary><b>Page buttons</b><span></span></summary><div class="si"><div class="list" id="nav" role="group" aria-label="Page buttons"></div></div></details>'+h[j:]
k=h.index('</style>')
h=h[:k]+'.sp{margin-bottom:16px}.sp .lab{margin-top:0!important}.spd{display:grid;grid-template-columns:minmax(0,1fr) 108px minmax(0,1fr);gap:8px;align-items:center;text-align:center}.spd .b{min-height:52px;font-size:17px;font-weight:600;justify-content:center;text-align:center}.spd .b:disabled{opacity:.45}.spd>b{font-size:18px}\n'+h[k:]
open(D+'index.html','w').write(h)
