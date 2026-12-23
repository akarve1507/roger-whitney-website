"""The clean home page: no test buttons, a small glass ball, a quick walk with no waiting, ten ways for the photo to arrive and six ways for one picture to become the next."""
def once(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:100]); return t.replace(a,b)
def world(w):
    # the walk is one movement, from inside the glass to the one place where the picture is whole
    w=once(w,"S2, new T.Vector3(1, 4.2, 10), REST.clone().add(EYE)], false, 'centripetal');","S2, new T.Vector3(-1.5, 3.9, 8.6), new T.Vector3(3.6, 3, 5.2), EYE.clone()], false, 'centripetal'), WALK = 5;")
    i=w.index("const s = t - t0; let u = s < 3.4");j=w.index("} else {\nif (mode === 'swoop')",i)
    w=w[:i]+"""const v = clamp((t - t0) / WALK), u = ease(Math.pow(v, .78)); path.getPointAt(clamp(u), o.position); const w = ease5((v + .04) / .86);
shot.x = o.position.x; shot.y = o.position.y; shot.z = o.position.z; shot.half = mix(.40, b.half, w); shot.ex = mix(b.ex ? .95 : 0, b.ex, w); shot.ey = mix(b.ex ? 0 : -.4, b.ey, w); shot.yaw = mix(0, Math.atan2(shot.x, D * 1.1 + shot.z) * .8, w);
if (v > .9 && Math.hypot(shot.x - EYE.x, shot.y - EYE.y, shot.z - EYE.z) < .055) { mode = 'seek'; off.set(shot.x - EYE.x, shot.y - EYE.y, shot.z - EYE.z); goal.set(0, 0, 0); }
"""+w[j:]
    w=once(w,"(first ? 1.25 : 2.4)","(first ? 2.6 : 3)")
    # from picture to picture: starts softly, moves, and settles, so the way the panes turn can be seen
    w=once(w,"off.lerp(goal, 1 - Math.exp(-dt * sp));","if (!jump && !first && (parked || mode === 'seek' || mode === 'swoop')) { const W0 = 3.9, n = Math.max(1, Math.ceil(dt / .02)), h = dt / n; for (let i = 0; i < n; i++) for (const q of ['x', 'y', 'z']) { vel[q] += (W0 * W0 * (goal[q] - off[q]) - 2 * W0 * vel[q]) * h; off[q] += vel[q] * h; } } else { vel.set(0, 0, 0); off.lerp(goal, 1 - Math.exp(-dt * sp)); }")
    w=once(w,"let shotNow = null;","let shotNow = null; const vel = new T.Vector3();")
    w=once(w,"1 - .75 * ease((t - t0 - 4) / 5)","1 - .75 * ease((t - t0 - 1.6) / 3)")
    w=once(w,"ease((style ? clock : t - t0) / 1.6)","ease((style ? clock : t - t0) / .8)")
    # five more ways to arrive
    w=once(w,"const DUR = [10, 8.6, 9.6, 6.4, 7.2];","const DUR = [10, 8.1, 9.1, 6.4, 7.2, 4.1, 5.4, 4.3, 4.9, 4.4], PACE = [1, 1.55, 1.6, 1.25, 1.3, 1, 1.1, 1, 1, 1];")
    w=once(w,"(p) => [...p.home, 0, 0]];","""(p) => [...p.home, 0, 0],
(p, s) => { const u = clamp((s - .1 - p.row * .14 - p.r[0] * .55) / 1.5), e = 1 - Math.pow(1 - u, 3); return [p.home[0], p.home[1] + 11 * (1 - e) * p.k, p.home[2], p.k, (1 - e) * (p.r[2] - .5) * 2.4, (1 - e) * (p.r[3] - .5) * 1.6]; },
(p, s) => { const e = ease5((s - 1.3 - p.i * .017) / 2.3), a = p.i * .385 + s * 1.25, r = 5.4; return [mix(Math.sin(a) * r, p.home[0], e), mix(.9 + p.i * .125, p.home[1], e), mix(-26 + Math.cos(a) * r, p.home[2], e), mix(1.1, p.k, e), 0, (1 - e) * Math.atan2(Math.sin(a), Math.cos(a))]; },
(p, s) => { const n = (13 - p.row) * 7 + p.col, u = clamp((s - .5 - n * .027) / 1), e = ease(u), h = Math.sin(u * Math.PI); return [mix(p.r[0] * .12, p.home[0], e), mix(1.3 + (97 - n) * .016, p.home[1], e) + h * 1.6, mix(-13, p.home[2], e), mix(.72, p.k, e), -(1 - e) * 1.15, h * .5 + (1 - e) * .08 * (p.r[1] - .5)]; },
(p, s) => { const A = 1 - ease(s / 4.7), f = p.col * .62 + p.row * .3 - s * 3.1, z = Math.sin(f) * 2.6 * A; return [p.home[0] + Math.cos(f * .7) * .5 * A * p.k, p.home[1] + Math.cos(f) * 1.1 * A * p.k, p.home[2] + z * p.k, p.k, Math.cos(f) * .75 * A, Math.sin(f) * .7 * A]; },
(p, s) => { const u = clamp((s - .05 - p.r[0] * 1.9) / 2.2), e = 1 - Math.pow(1 - u, 4); return [mix(p.home[0] * .4 + (p.r[1] - .5) * 15, p.home[0], e), mix(EYE.y + 1 + (p.r[2] - .35) * 9, p.home[1], e), mix(6 + p.r[3] * 5, p.home[2], e), mix(.8, p.k, e), (1 - e) * (p.r[2] - .5) * 9, (1 - e) * (p.r[3] - .5) * 9]; }];
/* How one picture becomes the next: which pane goes first, and what it does on the way */
let turnKind = 0; const lateOf = (p, way) => turnKind === 1 ? (Math.abs(way) === 1 ? (way > 0 ? p.col / 6 : 1 - p.col / 6) : (way > 0 ? p.row / 13 : 1 - p.row / 13)) : turnKind === 2 ? Math.min(1, Math.hypot((p.col - 3) / 3.4, (p.row - 6.5) / 7.2)) : turnKind === 3 ? clamp((13 - p.row) / 13 * .85 + p.r[1] * .15) : p.r[1];""")
    w=once(w,"clock = 0; rate = 1;","clock = 0; rate = PACE[style];")
    w=once(w,"u = clamp(sway * 1.75 - p.r[1] * .75)","u = clamp(sway * 1.75 - lateOf(p, way) * .75), blow = turnKind === 4 ? Math.sin(Math.PI * clamp(sway * 1.05)) : 0")
    w=once(w,"dx = o.position.x - EYE.x + q[0] * loose * k,","dx = o.position.x - EYE.x + (q[0] * loose + (p.col - 3) * .75 * blow + q[3] * blow * 2.4) * k,",w.count("dx = o.position.x - EYE.x + q[0] * loose * k,"))
    w=once(w,"dz = o.position.z - EYE.z + q[2] * loose * k","dz = o.position.z - EYE.z + (q[2] * loose + q[4] * blow * 6) * k",w.count("dz = o.position.z - EYE.z + q[2] * loose * k"))
    w=once(w,"a = Math.PI * ease(u) * Math.sign(way)","a = Math.PI * (turnKind === 5 ? 3 : 1) * ease(u) * Math.sign(way)")
    w=once(w,"+ rig.y + (q[1] * loose +","+ rig.y + (q[1] * loose + (p.row - 6.5) * .5 * blow +")
    # only his own photo: nothing beside it, so nothing to slide to
    w=once(w,"sidePic = ['left.jpg', 'right.jpg', 'up.jpg', 'down.jpg'].map((u) => dress(getPic(u))); glass.uniforms.other.value = sidePic[0];","sidePic = []; glass.uniforms.other.value = portrait;")
    w=once(w,"api.side = (n, src) => new Promise(","api.side = () => Promise.resolve(); const sideOff = (n, src) => new Promise(")
    w=once(w,"park(n) { if (","park(n) { if (n) return; if (")
    w=once(w,"if (!down.moved || mode === 'film') return;\nidle = 0;","return;\nidle = 0;")
    w=once(w,"&& mode !== 'film' && down.a > .5)","&& mode !== 'film' && down.a > .5 && api.sides)")
    # a course open under him on a tall screen: the camera steps back, so all of him and every pane stays above it
    w=once(w,": { half: keep, ex: 0, ey:",": api.raised ? (() => { const cap = 64, ph = H * (1 - api.raised) - 10 - cap, half = H / (ph / 14) / 2 / D; return { half, ex: 0, ey: (BOTTOM - EYE.y) / D / half - 1 + 2 * (10 + ph) / H }; })() : { half: keep, ex: 0, ey:")
    w=once(w,"get parked() { return parked; },","under(n) { if ((api.raised || 0) === n) return; api.raised = n; onEvent('size'); },\nget parked() { return parked; },",1)
    w=once(w,"nudge(x, y) { this.step4(x, y); return;","nudge() { return;")
    w=once(w,"step4(x, y) {","step4(x, y) { return 0;")
    w=once(w,"hold(x, y) { if (","hold(x, y) { return; if (")
    w=once(w,"swoop() { if (","swoop() { return; if (")
    w=once(w,"get parked() { return parked; },","get parked() { return parked; },\nturn(n) { turnKind = n; },")
    return w
def site(s):
    i=s.index("/* His words are on a sheet of glass too");j=s.index("ball.setAttribute('aria-label'",i);s=s[:i]+s[j:]
    # play the opening again: a small button in the corner of the white box, and by itself if he wants
    s=once(s,"if (ev === 'hover') name(i);","if (ev === 'locked') runAgain();\nif (ev === 'hover') name(i);")
    s=once(s,"let sided = 0, parkNow = 0;",'''let loopFor = 0, loopT = 0, busyAt = 0; const again = el('button', { id: 'again', type: 'button', title: 'Play again', innerHTML: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18.7 8.2A7.6 7.6 0 1 0 19.6 12.6"/><path d="M19.4 3.9v4.7h-4.7"/><path class="tri" d="M10 8.9v6.2l5-3.1z"/></svg>' }); again.setAttribute('aria-label', 'Play the opening again'); $('#home').append(again); again.onclick = () => W.replay(); addEventListener('pointermove', () => { busyAt = Date.now(); }, { passive: true });
/* By itself it waits until nobody is pointing at a course or reading one */
const runAgain = () => { clearTimeout(loopT); if (loopFor) loopT = setTimeout(() => { if (tab !== 'home' || dlg.open || document.hidden || say.classList.contains('lit') || Date.now() - busyAt < 6000) { loopT = setTimeout(runAgain, 4000); return; } W.replay(); }, loopFor * 1000); };
let sided = 0, parkNow = 0;''')
    s=once(s,"if (m.light != null) set(lights, m.light);","if (m.light != null) set(lights, m.light); if (m.again != null) document.body.classList.toggle('noagain', !m.again); if (m.loop != null && m.loop !== loopFor) { loopFor = m.loop; runAgain(); }")
    s=once(s,"teach({}); face(0);","ball.remove(); teach({}); face(0);")
    return once(s,"if (m.light != null) set(lights, m.light);","if (m.light != null) set(lights, m.light); if (m.turn != null) W.turn(m.turn);").replace("if (m.play === 'film') {","if (m.play === 'turn') W.park(W.parked ? 0 : -1); if (m.play === 'film') {")
def page(x):
    i=x.index("/* His words turn with the camera, like the tiles */");j=x.index("#ball u{",i);x=x[:i]+x[j:]
    x=once(x,'aria-pressed="false">5 Light</button>','aria-pressed="false">5 Light</button>'+''.join(f'<button type="button" aria-pressed="false">{n} {t}</button>' for n,t in enumerate(['Rain','Spiral','Cards','Wave','Flight'],6)))
    k=x.rindex("</style>")
    return x[:k]+"""/* The look is chosen in the admin, so the page itself shows no buttons for it */
header,.pick{display:none!important}
#say{padding-right:54px!important}.noagain #say{padding-right:12px!important}
#again{position:fixed;z-index:4;left:calc(var(--pl,50%) + var(--pw,40%) - 47px);top:calc(var(--pt,80%) + var(--ph,56px)/2 - 22px);width:44px;height:44px;padding:9px;border:0;border-radius:50%;background:none;color:#0E2027;cursor:pointer;pointer-events:auto;opacity:0;visibility:hidden;transition:opacity .5s,visibility 0s .5s}#again svg{display:block;width:26px;height:26px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;transition:transform .5s cubic-bezier(.2,.8,.2,1)}#again .tri{fill:currentColor;stroke:none}.ready #again{opacity:.82;visibility:visible;transition:opacity .9s .6s,visibility 0s}#again:hover{opacity:1}#again:hover svg{transform:rotate(40deg)}#again:focus-visible{outline:3px solid #0E2027;outline-offset:-3px;opacity:1}body:is(.night,.sunset,.dusk) #again{color:#F7F2E9}body:is(.night,.sunset,.dusk) #again:focus-visible{outline-color:#F7F2E9}body.fold #again{left:calc(var(--dl) + var(--dw) - 54px);top:calc(var(--dt) + 4px)}body.fold.lap:not(.beside) #again{top:calc(var(--bt) - 2px)}body.fold.book #again{top:calc(var(--bt) + 4px)}@media(max-aspect-ratio:21/20) and (max-height:530px){#again{left:calc(100vw - 67px)}}.noagain #again{display:none}@media(prefers-reduced-motion:reduce){#again{display:none}}
/* A small glass ball. The ring around it that takes a finger is bigger than what shows */
#ball{box-sizing:border-box;border:9px solid transparent;background-clip:padding-box!important;box-shadow:none!important}#ball i{inset:4px!important}
@media not all and (max-aspect-ratio:21/20){body:not(.fold) #ball{width:48px;height:48px;left:calc(var(--pl,50%) + var(--pw,40%)/2 - 24px);top:calc(var(--pt,80%) + var(--ph,56px) + 6px)}#ball::before{left:-10px}#ball::after{right:-10px}#ball::before,#ball::after,#ball u{width:5px;height:5px;border-width:1.5px 0 0 1.5px}#ball u:first-of-type{top:-6px}#ball u:last-of-type{bottom:-6px}}
"""+x[k:]
