"""Five pictures in the same panes. He is in the middle; left, right, up and down each turn the tiles over to another one, and it stays in loose, tilted pieces.
Places: 0 middle, -1 left, 1 right, 2 up, -2 down. Picture numbers: 0 left, 1 right, 2 up, 3 down."""
def once(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:90]); return t.replace(a,b)
def world(w):
    w=once(w,"const FORM = {\n","""/* Where he can stand. The picture travels with him as he goes, and comes loose: every tile tilts, drifts and turns over */
const SPOT = { 0: [0, 0, 0], [-1]: [-12, 0, 4.6], 1: [12, 0, 4.6], 2: [0, 4.4, 3], [-2]: [0, -.2, 10] }, NUM = { [-1]: 0, 1: 1, 2: 2, [-2]: 3 }, rig = { x: 0, y: 0, z: 0, c: 1, n: 0 };
let loose = 0, sway = 0, way = -1, parked = 0, rest2 = 0, turnU = 0;
const FORM = {
""")
    w=once(w,"uniforms: { band: bandU,","uniforms: { other: { value: null }, band: bandU,")
    w=once(w,"uniform sampler2D portrait, letters; uniform float ink, etch,","uniform sampler2D portrait, letters, other; uniform float ink, etch,")
    # the back of a tile carries the other picture, the right way round
    w=once(w,"vec2 uv = vU; if (lN.z < 0.) uv.x = 1. - uv.x;","float back2 = abs(id - i); vec2 uv = vU; if (back2 > .12) { if (id < i) uv = 1. - uv; } else if (lN.z < 0.) uv.x = 1. - uv.x;")
    w=once(w,"float tone = texture2D(portrait, P).r, dk","vec3 pic = back2 > .12 ? texture2D(other, P).rgb : texture2D(portrait, P).rgb; float tone = pic.r, dk")
    w=once(w,"vec3 body3 = texture2D(portrait, P).rgb;","vec3 body3 = pic;")
    w=once(w,"mesh = new T.InstancedMesh(g, glass, N);","""const getPic = (u, ok, no) => new T.TextureLoader().load(u, ok, undefined, no), dress = (x) => { x.minFilter = T.LinearMipmapLinearFilter; x.anisotropy = 8; x.colorSpace = T.NoColorSpace; return x; }, sidePic = ['left.jpg', 'right.jpg', 'up.jpg', 'down.jpg'].map((u) => dress(getPic(u))); glass.uniforms.other.value = sidePic[0];
api.side = (n, src) => new Promise((ok, no) => getPic(src, (x) => { const old = sidePic[n]; sidePic[n] = dress(x); if (NUM[way] === n) glass.uniforms.other.value = x; old.dispose(); ok(); }, no));
mesh = new T.InstancedMesh(g, glass, N);""")
    w=once(w,"const o = new T.Object3D(), order = [...pane];","const o = new T.Object3D(), order = [...pane], U0 = glass.uniforms;")
    # which way he leans, and how far: 0 in the middle, 1 at the other place. Going round from one place to the next passes through him
    w=once(w,"for (const p of pane) {\nif (posed)","""turnU = mode === 'film' || first || tab !== 'home' ? 0 : 1; if (turnU) { const x = shot.x, y = shot.y - EYE.y, z = shot.z - EYE.z, sx = clamp(Math.abs(x) / 12), sy = y > .3 ? clamp(y / 4.4) : clamp((z - Math.abs(x) * .383) / 10); sway = clamp(Math.max(sx, sy) - Math.min(sx, sy) * .9); if (sway > .02) { const v = sx >= sy ? Math.sign(x) : y > .3 ? 2 : -2; if (v !== way) { way = v; U0.other.value = sidePic[NUM[v]]; } }
rig.x = x; rig.y = y; rig.z = z; rig.c = Math.cos(shot.yaw); rig.n = Math.sin(shot.yaw); loose = ease(sway * 1.15); } else sway = loose = 0;
if (api.onlean) { const lx = turnU ? clamp(shot.x / 12, -1, 1) : 0, ly = turnU && Math.abs(way) === 2 ? sway * way / 2 : 0, k = lx.toFixed(3) + ' ' + ly.toFixed(3); if (k !== api.said) { api.said = k; api.onlean(lx, ly); } }
{ const s = SPOT[parked], there = turnU && parked && Math.hypot(shot.x - EYE.x - s[0], shot.y - EYE.y - s[1], shot.z - EYE.z - s[2]) < .12; if (there && rest2 !== parked) { rest2 = parked; onEvent('side', parked); } if (rest2 && !there && (sway < .93 || parked !== rest2)) { rest2 = 0; onEvent('side', 0); } }
for (const p of pane) {
if (posed)""")
    w=once(w,"tab === 'home' ? clamp(Math.hypot(shot.x - EYE.x, shot.y - EYE.y, shot.z - EYE.z) / 9) : 0, F = FORM[tab];","tab === 'home' && (mode === 'film' || first) ? clamp(Math.hypot(shot.x - EYE.x, shot.y - EYE.y, shot.z - EYE.z) / 9) : 0, F = FORM[tab];")
    w=once(w,"else o.rotation.set((p.r[2] - .5) * .5 * err, (p.r[3] - .5) * 1.5 * err, 0);","""else o.rotation.set((p.r[2] - .5) * .5 * err, (p.r[3] - .5) * 1.5 * err, 0); p.side = 0;
if (turnU && !p.pose) { const k = c[3], q = p.odd, flat = Math.abs(way) === 1, u = clamp(sway * 1.75 - p.r[1] * .75), wave = jump ? 0 : loose, a = Math.PI * ease(u) * Math.sign(way), dx = o.position.x - EYE.x + q[0] * loose * k, dz = o.position.z - EYE.z + q[2] * loose * k; p.side = u > .5 ? (flat ? .25 : -.25) : 0;
o.position.set(EYE.x + rig.x + dx * rig.c + dz * rig.n, o.position.y + rig.y + (q[1] * loose + Math.sin(t * .7 + p.r[0] * 6.3) * wave * .035) * k, EYE.z + rig.z - dx * rig.n + dz * rig.c); o.rotation.order = 'YXZ';
o.rotation.set((q[3] + Math.sin(t * .5 + p.r[2] * 6.3) * wave * .05) * loose - (flat ? 0 : a), shot.yaw + (flat ? a : 0) + (q[4] + Math.sin(t * .4 + p.r[3] * 6.3) * wave * .08) * loose, q[5] * loose); } else o.rotation.order = 'XYZ';""")
    w=once(w,"aId.array[n] = p.i;","aId.array[n] = p.i + (p.side || 0);")
    w=once(w,"const lead = pane[9];","pane.forEach((p) => { const v = () => (rnd() - .5) * 2; p.odd = [v() * .13, v() * .09, v() * .9, v() * .30, v() * .44, v() * .035]; }); const lead = pane[9];")
    # lit when it rests, exactly as in the middle
    w=once(w,"U.lit.value = mix(U.lit.value, L >= (flash","U.lit.value = mix(U.lit.value, rest2 ? 1 : L >= (flash")
    w=once(w,"tab === 'home' ? (L >= 0 ? 0 :","tab === 'home' ? (L >= 0 || turnU ? 0 :")
    w=once(w,"shot.yaw = mix(shot.yaw, Math.atan2(shot.x, D * 1.1 + shot.z) * .8, locked || e < .05 ?","shot.yaw = mix(shot.yaw, Math.atan2(shot.x, D * 1.1 + shot.z) * .8, locked || parked || e < .05 ?")
    # the sun goes with him, and stands in the lamp of the lighthouse and at the end of the walk
    w=once(w,"shared.sun.value.lerp(tmp, jump ? 1 : 1 - Math.exp(-dt * 3)).normalize(); }\nif (N5)","if (turnU && !fold) { const q = parked && api.sunAt[NUM[parked]], c = Math.cos(shot.yaw), n = Math.sin(shot.yaw), x = q ? (q[0] * 7 - 3.5) * PW : tmp.x, y = q ? BOTTOM + q[1] * 14 - EYE.y : tmp.y, z = q ? -D : tmp.z; tmp.set(x * c + z * n, y, -x * n + z * c).normalize(); } shared.sun.value.lerp(tmp, jump ? 1 : 1 - Math.exp(-dt * 3)).normalize(); }\nif (N5)")
    w=once(w,"paused: false,","paused: false, sun0: [null, [430 / 960, 1 - 572 / 1200], [600 / 960, 1 - 312 / 1200], null], sunAt: [null, [430 / 960, 1 - 572 / 1200], [600 / 960, 1 - 312 / 1200], null],")
    # stay there until he is asked back
    w=once(w,"if (mode === 'free') { idle += dt;","if (parked && mode !== 'swoop') { goal.set(...SPOT[parked]); idle = 0; }\nif (mode === 'free' && !parked) { idle += dt;")
    w=once(w,"if (mode === 'swoop') { const u = (t - swoopAt) / 4.2; if (u >= 1) { goal.set(0, 0, 0); mode = 'seek'; } else { const a = Math.sin(u * Math.PI), q = Math.sin(u * Math.PI * 2); goal.set(q * 10, a * 2.6, a * 6); } }","if (mode === 'swoop') { const u = t - swoopAt; parked = [-1, 2, 1, -2][Math.floor(u / 4.6)] || 0; if (parked) { goal.set(...SPOT[parked]); if (locked) { locked = false; onEvent('unlocked'); } } else { goal.set(0, 0, 0); mode = 'seek'; } }")
    w=once(w,"const sp = jump ? 99 : mode === 'seek' ? (first ? 1.25 : 2.4) : mode === 'swoop' ? 3 : 5;","const sp = jump ? 99 : mode === 'seek' ? (first ? 1.25 : 2.4) : mode === 'swoop' ? 2.1 : parked ? 3 : 5;")
    # the ball, the keys and dragging
    w=once(w,"hold(x, y) { if (!ready || tab !== 'home' || mode === 'film') return; mode = locked ? 'locked' : 'hold'; idle = 0; goal.set(x * 12, y > 0 ? y * 5 : y * .3, Math.abs(x) * 4.6 + Math.max(0, -y) * 9);","hold(x, y) { if (!ready || tab !== 'home' || mode === 'film') return; mode = locked ? 'locked' : 'hold'; idle = 0; const over = Math.abs(x) >= Math.abs(y), a = over ? Math.abs(x) : Math.abs(y), s = SPOT[over ? Math.sign(x) : Math.sign(y) * 2] || SPOT[0]; parked = a > .86 ? (over ? Math.sign(x) : Math.sign(y) * 2) : 0; const k = parked ? 1 : a; goal.set(s[0] * k, s[1] * k, s[2] * k);")
    w=once(w,"release() { if (mode === 'film' || mode === 'locked')","release() { if (parked) { mode = 'free'; return; } if (mode === 'film' || mode === 'locked')")
    w=once(w,"nudge(x, y) {","park(n) { if (!ready || tab !== 'home' || (mode === 'film' && style)) return; if (n === 0) { parked = 0; goal.set(0, 0, 0); mode = 'seek'; return; } if (mode === 'film') { off.set(shot.x, shot.y - EYE.y, shot.z); first = false; } parked = n; mode = 'free'; goal.set(...SPOT[n]); if (locked) { locked = false; onEvent('unlocked'); } },\nget parked() { return parked; },\n/* one step: from the middle out, from a place back to the middle, or across to another */\nstep4(x, y) { const to = x ? Math.sign(x) : Math.sign(y) * 2; this.park(parked === -to ? 0 : to); return parked; },\nnudge(x, y) { this.step4(x, y); return;")
    w=once(w,"replay() { if (!ready || calm.matches) return;","replay() { if (!ready || calm.matches) return; parked = 0; first = true;")
    w=once(w,"swoop() { if (!ready || calm.matches || tab !== 'home' || mode === 'film') return; if (style) { this.replay(); return; }","swoop() { if (!ready || tab !== 'home' || mode === 'film') return; if (parked || calm.matches) { this.park(parked ? 0 : -1); return; }")
    w=once(w,"go(name) { if (tab === name) return;","go(name) { if (tab === name) return; parked = 0;")
    w=once(w,"idle = 0; if (mode === 'seek') { mode = 'free'; down.g.copy(off); }","idle = 0; if (parked) { down.g.set(...SPOT[parked]); parked = 0; if (mode === 'swoop') down.g.copy(off); } if (mode === 'seek' || mode === 'swoop') { mode = 'free'; down.g.copy(off); }")
    w=once(w,"goal.set(clamp(down.g.x - dx * s, -13, 13), clamp(down.g.y + dy * s * .6, -.3, 6), 0); goal.z = Math.abs(goal.x) * .42; if (goal.length() < .8 && !locked) goal.set(0, 0, 0); });","{ const v = down.g.z - Math.abs(down.g.x) * .383, gy = (down.g.y > .3 ? down.g.y / 4.4 : -v / 10) + dy * s / 9, gx = down.g.x / 12 - dx * s / 9, over = Math.abs(gx) >= Math.abs(gy), a = clamp(over ? Math.abs(gx) : Math.abs(gy)), q = SPOT[over ? Math.sign(gx) : Math.sign(gy) * 2] || SPOT[0]; down.a = a; down.to = over ? Math.sign(gx) : Math.sign(gy) * 2; goal.set(q[0] * a, q[1] * a, q[2] * a); } if (goal.length() < .8 && !locked) goal.set(0, 0, 0); });")
    w=once(w,"const up = (e) => {","const up = (e) => { if (down && down.moved && tab === 'home' && mode !== 'film' && down.a > .5) { const n = down.to; down = null; api.park(n); return; }")
    return w
def site(s):
    s=once(s,"if (ev === 'hover') name(i);\nif (ev === 'open')","if (ev === 'side') { if (i) { sided = i; home.classList.add('whole'); home.classList.remove('born'); speak(ASIDE[NUM[i]]); lean0(i); } else { sided = 0; home.classList.remove('whole'); } }\nif (ev === 'hover') name(i);\nif (ev === 'open')")
    s=once(s,"if (m.portrait) { const u =","if (m.sides) m.sides.forEach((x, n) => { ASIDE[n] = x.say; W.sunAt[n] = x.own ? null : W.sun0[n]; if (x.src !== sideNow[n]) { sideNow[n] = x.src; const u = typeof x.src === 'string' ? x.src : URL.createObjectURL(x.src); W.side(n, u).catch(() => parent.postMessage({ home: 'noportrait' }, '*')); } if (sided && NUM[sided] === n) speak(x.say); }); if (m.park != null && m.park !== parkNow) { parkNow = m.park; W.park(m.park); } if (m.play) parkNow = null;\nif (m.portrait) { const u =")
    # files open only from a safe address, and the admin opens the sheet without taking the cursor
    s=once(s,"if (m.files) { extra = m.files;","if (m.files) { extra = m.files.filter((f) => /^(https?:\\/\\/|\\/_blob\\/)/i.test(f.url || ''));")
    s=s.replace("if (!dlg.open) dlg.showModal();","showDlg();").replace("if (!dlg.open) dlg.showModal()","showDlg()").replace("$('#cx').focus();","if (!quiet) $('#cx').focus();")
    s=once(s,"let extra = [];","let quiet = false, extra = []; const showDlg = () => { if (dlg.open) return; dlg.classList.toggle('quiet', quiet); if (quiet) dlg.setAttribute('open', ''); else dlg.showModal(); };")
    s=once(s,"if (m.parts) {","quiet = true; if (m.parts) {")
    s=once(s,"if (m.play === 'light')","quiet = false; if (m.play === 'light')")
    s=once(s,"if (ev === 'locked') { if (pose) sweep();","if (ev === 'locked') { lean0(0); if (pose) sweep();")
    s=once(s,"/* The glass ball: push it to walk around the portrait, let go and he comes back together */","""/* His words are on a sheet of glass too: it turns with the camera */
W.onlean = (x, y) => { home.style.setProperty('--lean', x.toFixed(3)); home.style.setProperty('--rise', y.toFixed(3)); }; ball.setAttribute('aria-label', 'Turn the glass. Left, right, up and down each show another picture. Press to see them all.'); ball.append(el('u'), el('u'));
/* The glass ball: push it any way to turn the tiles over; press it to see every picture, or to come back */""")
    s=once(s,"const live = W.start(stage,","let sided = 0, parkNow = 0; const NUM = { [-1]: 0, 1: 1, 2: 2, [-2]: 3 }, sideNow = ['left.jpg', 'right.jpg', 'up.jpg', 'down.jpg'], ASIDE = ['San Diego State University', 'The walk to class', 'San Diego', 'What he does'], AT = { 0: [0, 0], [-1]: [-1, 0], 1: [1, 0], 2: [0, -1], [-2]: [0, 1] }, lean0 = (n) => { const [x, y] = AT[n] || AT[0]; ball.style.setProperty('--x', x); ball.style.setProperty('--y', y); };\nconst live = W.start(stage,")
    s=once(s,"ball.addEventListener('pointerdown', (e) => { from = [e.clientX, e.clientY];","ball.addEventListener('pointerdown', (e) => { const a = AT[W.parked || 0]; from = [e.clientX - a[0] * 90, e.clientY - a[1] * 90, e.clientX, e.clientY];")
    s=once(s,"if (l > .06) moved = true;","if (Math.hypot(e.clientX - from[2], e.clientY - from[3]) > 6) moved = true;")
    s=once(s,"ball.classList.remove('held'); lean(0, 0); if (moved) W.release(); };","ball.classList.remove('held'); if (moved) W.release(); lean0(W.parked || 0); };")
    s=once(s,"lean(d[0], -d[1]); W.hold(d[0] * .8, d[1] * .8); });","if (!e.repeat) lean0(W.step4(d[0], d[1])); });")
    s=once(s," ball.addEventListener('keyup', (e) => { if (K[e.key]) { lean(0, 0); W.release(); } });","")
    s=once(s,"if (tab === 'home') { W.nudge(d[0] * 2, d[1] * .8); e.preventDefault(); }","if (tab === 'home') { if (!e.repeat) lean0(W.step4(d[0], d[1]) || 0); e.preventDefault(); }")
    return s
def page(x):
    k=x.index("@media(prefers-reduced-motion:reduce)")
    return x[:k]+"""dialog.quiet{z-index:70;box-shadow:0 0 0 200vmax #0E202780}
@media(max-height:620px){dialog{overflow:auto}#cd{height:auto;min-height:100%;grid-template-rows:none;align-content:start}#files,#also{overflow:visible;max-height:none}}body.fold.lap dialog{overflow:auto}body.fold.lap #cd{height:auto;min-height:100%;grid-template-rows:none;align-content:start}body.fold.lap #files{overflow:visible;max-height:none}
@media(max-aspect-ratio:21/20){#now{margin-top:.5em}}@media(max-width:360px){#now{min-height:44px}}
/* His words turn with the camera, like the tiles */
#home .box{transform-origin:50% 50%;transform:perspective(1100px) rotateX(calc(var(--rise,0)*-16deg)) rotateY(calc(var(--lean,0)*-24deg)) translateX(calc(var(--lean,0)*-10px))}@media(max-aspect-ratio:21/20){#home .box{transform:perspective(900px) rotateX(calc(var(--rise,0)*-10deg)) rotateY(calc(var(--lean,0)*-15deg))}}
#ball u{position:absolute;left:50%;width:6px;height:6px;border:solid var(--ink);border-width:2px 0 0 2px;pointer-events:none;transition:opacity .3s;transform:translateX(-50%) rotate(45deg)}#ball u:first-of-type{top:-7px}#ball u:last-of-type{bottom:-7px;transform:translateX(-50%) rotate(225deg)}#ball.held u{opacity:.25}
"""+x[k:]
