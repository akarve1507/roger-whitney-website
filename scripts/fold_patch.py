"""The half-open view for every folding device. Imported by patch.py: world(w), site(s), page(x)."""
def once(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:80]); return t.replace(a,b)
def world(w):
    w=once(w,"let mode = 'film',","const bandU = { value: 0 }; let mode = 'film',")
    w=once(w,"base = () => { const as = W / H,","base = () => { if (fold) return bent(); const as = W / H,")
    w=once(w,"const shot = { x: 0,","""/* Half open: the fold is the water's edge. fold is null, { y } for a laptop pose or { x: [cuts] } for a book pose, in page pixels */
const bandNow = () => { bandU.value = fold ? 1 : 0; }; let fold = null; const bent = () => { const as = W / H, tall = .571, w = 3.5 * PW / D; if (fold.y) { const h = 1 - 2 * fold.y / H, side = W / fold.y > 1.3, half = Math.max(tall / (.93 - h), w / as / (side ? .5 : .86)); return { half, ex: side ? Math.min(.56, .93 - w / half / as) : 0, ey: -h }; }
const c = [0, ...fold.x, W], n = c.length > 3 ? 1 : c.length - 2, a = c[n], b = c[n + 1], half = Math.max(.447, w / as / ((b - a) / W * .88)); return { half, ex: (a + b) / W - 1, ey: Math.min(.62, .93 - tall / half < -.62 ? .62 : tall / half - .87) }; };
const shot = { x: 0,""")
    w=once(w,"api.fit = () =>","api.lamp = (ids) => { const s = new Set(ids); pane.forEach((p) => { p.want = s.has(p.i) ? 1 : 0; p.wantDim = 0; }); };\napi.bend = (v) => { fold = v; bandNow(); if (ready) digPond(); };\napi.fit = () =>")
    # a bigger portrait: about 72% of a wide screen's height, and nearly the full width of a phone
    w=once(w,"half = Math.max(.43, .262 / as); const mid","half = Math.max(.36, .235 / as), big = Math.max(.374, .513 / as); const mid")
    w=once(w,"1 - 364 * f.s / H","1 - 344 * f.s / H");w=once(w,"ey: (mid + 7 / D) / keep - .95","ey: (mid + 7 / D) / keep - 1 + 68 * f.s / H")
    w=once(w,"{ half: half * 1.04, ex: .38 * Math.min(1, 2 / as), ey: mid / (half * 1.04) - .17 }","{ half: big, ex: .30 * Math.min(1, 2 / as), ey: mid / big - .20 }")
    w=once(w,"else { phase = null; live = null; shared.sun.value.lerp(SUN,","else { phase = null; live = null; const as = W / H; tmp.copy(SUN); if (sc.y === 4 && (fold || as <= 1.05)) corner(tmp, b, 1); else if (!fold && as > 1.05) tmp.set(Math.min(.335, (.87 - b.ex) * b.half * as), .30, -1).normalize(); shared.sun.value.lerp(tmp,")
    # on upright and half-open screens the moon never sits behind his glass: it climbs the right edge and rests in the top corner
    w=once(w,"const bandNow = ","const corner = (v, b, up) => v.set((1 - 12 / W - b.ex) * b.half * W / H, mix(-.1, (1 - 12 / H + b.ey) * b.half, clamp(up)), -1).normalize(); const bandNow = ")
    i=w.index("shared.moon.value.set(cx - rx * Math.cos(hv.moon)");j=w.index(";",i)+1
    w=w[:j]+" if (fold || W / H <= 1.05) corner(shared.moon.value, b, Math.sin(hv.moon) * 3 + .2);"+w[j:]
    # touching the reflection answers in the glass above
    w=once(w,"ray.setFromCamera(m, cam); const h =","ray.setFromCamera(m, cam); if (fold && ray.ray.direction.y < 0 && water0 === 0) { ray.ray.origin.y *= -1; ray.ray.direction.y *= -1; } const h =")
    i=w.index("fragmentShader: `varying vec3 wP, wN, lN; varying vec2 vU, hot;");j=w.index("` });",i);f=w[i:j]
    m=f.index("void main(){")+len("void main(){");f=f[:m].replace("uniform sampler2D portrait","uniform float band; uniform sampler2D portrait")+" vec2 eg = min(vU, 1. - vU) * vec2(1.6, 1.); float hx = hot.x * mix(1., .05 + .95 * (1. - smoothstep(.045, .10, min(eg.x, eg.y))), band);"+f[m:].replace("hot.x","hx")
    w=w[:i]+f+w[j:]
    k=w.index("uniforms: {",w.rindex("new T.ShaderMaterial",0,i))+len("uniforms: {");w=w[:k]+" band: bandU,"+w[k:]
    return w
def site(s):
    s=once(s,"const place = () => { if (!W.frame) return;","const place = () => { if (!W.frame) return; bend();")
    s=once(s,"set('in', innerWidth > 600 ? f.left + 'px' : '20px'); };","""
const ph = Math.max(52, f.unit * 1.05), top = f.bottom - 14 * f.unit; if (upright()) { const least = Math.min(1, (innerWidth - 40) / 362), t = Math.max(f.width / 366, least); set('t', t); set('in', (f.width / 366 >= least || innerWidth > 600 ? f.left : 20) + 'px'); }
else { const short = innerHeight < 520, l = m.off + Math.max(20, (short ? 40 : 58) * m.k); set('wl', l + 'px'); set('t', Math.min((f.bottom + 4 + ph - top) / 612, (f.left - l - (short ? 12 : 26)) / 540)); set('ty', (top + f.bottom + 4 + ph) / 2 - innerHeight / 2 + 'px'); } };""")
    s=once(s,"const name = (i) => { if (i < 0) {","const name = (i) => { if (pose) { if (i >= 0) toYear(C[i][0], i); return; } if (i < 0) {")
    s=once(s,"if (ev === 'open') open(i);","if (ev === 'open') { if (pose && chosen !== i) toYear(C[i][0], i); else open(i); }")
    s=once(s,"if (ev === 'locked') {","if (ev === 'locked') { if (pose) sweep();")
    s=once(s,"const live = W.start(","""
/* Folding screens. The page asks the browser where the fold is; one half holds him, the other becomes the lake he is played from */
let pose = null, hand = null, chosen = -1, yearAt = -1, sweeping = 0; const deck = $('#deck'), ruler = $('#ruler'), YEARS = [...new Set(C.map((c) => c[0]))];
const cols = YEARS.map((y) => { const i = el('i'); for (let n = 0; n < inYear(y); n++) i.append(el('u')); ruler.append(i); return i; });
const foldNow = () => { if (hand) return hand === 'auto' ? (innerHeight > innerWidth ? { y: Math.round(innerHeight / 2) } : { x: [Math.round(innerWidth / 2)] }) : hand; const g = window.viewport && window.viewport.segments; if (!g || g.length < 2) return null; const ys = [...new Set([...g].map((r) => Math.round(r.top)))], xs = [...new Set([...g].map((r) => Math.round(r.left)))]; return ys.length > 1 ? { y: ys.sort((a, b) => a - b)[1] } : xs.length > 1 ? { x: xs.sort((a, b) => a - b).slice(1) } : null; };
const toYear = (y, i = -1) => { const n = Math.max(0, YEARS.indexOf(y)); if (n === yearAt && i === chosen) return; yearAt = n; chosen = i; const list = C.map((c, k) => k).filter((k) => C[k][0] === YEARS[n]); $('#dy').textContent = YEARS[n]; $('#dc').replaceChildren(...list.map((k) => { const b = el('button', { type: 'button', textContent: C[k][3] }); if (k === i) b.className = 'on'; b.onclick = () => open(k); return el('li', {}, b); })); cols.forEach((c, m) => { c.className = m === n ? 'on' : ''; }); ruler.setAttribute('aria-valuenow', n); ruler.setAttribute('aria-valuetext', YEARS[n] + ', ' + list.length + (list.length > 1 ? ' courses' : ' course')); W.lamp(i < 0 ? list : [i]); document.body.classList.add('picked'); clearTimeout(toYear.t); toYear.t = setTimeout(() => document.body.classList.remove('picked'), 9000); };
const sweep = () => { if (sweeping || yearAt >= 0) return; if (matchMedia('(prefers-reduced-motion:reduce)').matches) { toYear(YEARS[YEARS.length - 1]); return; } const t0 = performance.now() + 2600; sweeping = 1; const step = (t) => { if (!sweeping || !pose) { sweeping = 0; return; } const n = Math.floor((t - t0) / 95); if (n >= 0) toYear(YEARS[Math.min(n, YEARS.length - 1)]); if (n < YEARS.length - 1) requestAnimationFrame(step); else { sweeping = 0; document.body.classList.remove('picked'); } }; requestAnimationFrame(step); };
const box = $('#home .box'), rect = (n, l, t, w, h) => { const r = document.documentElement.style; r.setProperty(`--${n}l`, l + 'px'); r.setProperty(`--${n}t`, t + 'px'); r.setProperty(`--${n}w`, w + 'px'); r.setProperty(`--${n}h`, h + 'px'); };
const bend = () => { const was = pose, B = document.body.classList; pose = foldNow(); if (JSON.stringify(was) !== JSON.stringify(pose)) W.bend(pose); B.toggle('fold', !!pose); if (!pose) { if (was) { sweeping = 0; yearAt = chosen = -1; W.mark(null); B.remove('picked'); } return; }
const w = innerWidth, h = innerHeight, f = W.frame(), lap = !!pose.y, side = lap && w / pose.y > 1.3, c = pose.x || [], three = c.length > 1, lim = (a, b, x) => Math.max(a, Math.min(b, x)); let u, m;
if (lap) { u = side ? lim(.62, 2.4, Math.min((f.left - 34) / 318, pose.y / 372)) : lim(.8, 1.6, Math.min(w / 412, (h - pose.y) / 420)); m = Math.round(20 * Math.max(1, u * .9)); if (side) { rect('b', m, 0, f.left - m * 1.4, pose.y); rect('d', m, pose.y + m * .8, w - 2 * m, h - pose.y - m * 1.6); } else rect('b', m, pose.y + 12 * u, w - 2 * m, 0); rect('g', 0, pose.y, w, h - pose.y); }
else { const p = c[0]; u = lim(.7, 2.4, Math.min(p / 440, h / (three ? 560 : 680))); m = Math.round(20 * Math.max(1, u * .9)); if (three) { rect('b', m, 0, p - 1.6 * m, h); rect('d', c[1] + m, h * .41, w - c[1] - 2 * m, h * .59 - m); rect('g', c[1], 0, w - c[1], h); } else { rect('b', m, m, p - 2 * m, 0); rect('g', 0, 0, p, h); } }
document.documentElement.style.setProperty('--u', u); B.toggle('lap', lap); B.toggle('beside', side); B.toggle('book', !lap && !three); B.toggle('three', three);
if ((lap && !side) || (!lap && !three)) { const q = lap ? pose.y + 62 * u : box.getBoundingClientRect().bottom + 12 * u; rect('d', m, q, (lap ? w : c[0]) - 2 * m, h - q - m * .8); }
if (home.classList.contains('whole')) sweep(); };
{ let on = false; const at = (e) => { const r = ruler.getBoundingClientRect(); sweeping = 0; toYear(YEARS[Math.max(0, Math.min(YEARS.length - 1, Math.floor((e.clientX - r.left) / r.width * YEARS.length)))]); };
ruler.addEventListener('pointerdown', (e) => { on = true; ruler.setPointerCapture(e.pointerId); at(e); }); ruler.addEventListener('pointermove', (e) => { if (on) at(e); }); ['pointerup', 'pointercancel'].forEach((n) => ruler.addEventListener(n, () => { on = false; }));
ruler.setAttribute('aria-valuemax', YEARS.length - 1); ruler.addEventListener('keydown', (e) => { const n = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[e.key], t = e.key === 'Home' ? 0 : e.key === 'End' ? YEARS.length - 1 : n ? yearAt + n : null; if (t == null) return; e.preventDefault(); e.stopPropagation(); sweeping = 0; toYear(YEARS[Math.max(0, Math.min(YEARS.length - 1, t))]); }); }
/* iPhone Duo hides its fold from web pages unless a setting is on, so its owner gets a button instead */
{ const b = $('#bend'), duo = () => /iPhone/.test(navigator.userAgent) && Math.abs(Math.min(screen.width, screen.height) - 669) < 4 && Math.abs(Math.max(screen.width, screen.height) - 951) < 4 && Math.min(innerWidth, innerHeight) > 480; const show = () => { b.hidden = !(duo() && (!pose || hand)); b.textContent = hand ? 'Flat view' : 'Half-open view'; }; b.onclick = () => { hand = hand ? null : 'auto'; place(); show(); }; addEventListener('resize', show); show(); }
if (navigator.devicePosture) navigator.devicePosture.addEventListener('change', () => { place(); setTimeout(place, 300); });
const live = W.start(""")
    s=once(s,"if (m.sky != null)","if ('fold' in m) { hand = m.fold; place(); } if (m.sky != null)")
    return s
def page(x):
    x=once(x,"</section>\n\n<section class=\"tab\" id=\"story\"","""<div id="deck"><div id="dt"><b id="dy"></b><ul id="dc"></ul></div><div id="ruler" role="slider" tabindex="0" aria-label="Slide through his years of courses" aria-valuemin="0" aria-valuemax="30" aria-valuenow="0"></div></div>
<button id="bend" type="button" hidden>Half-open view</button>
</section>

<section class="tab" id="story\"""")
    k=x.index("@media(prefers-reduced-motion:reduce)")
    return x[:k]+"""@media(max-aspect-ratio:21/20) and (max-height:530px){#say{left:20px;width:calc(100vw - 40px)}#ball{left:calc(100vw - 80px)}}
/* The words are sized from his photo: beside him they match its height, under him his name matches its width */
@media not all and (max-aspect-ratio:21/20){#home{padding-block:0;padding-left:var(--wl)}#home .box{max-width:none;translate:0 var(--ty)}h1{width:min-content;font-size:calc(118px*var(--t))}.who{font-size:max(12px,27px*var(--t));margin-top:calc(28px*var(--t));line-height:1.42}.edu,.con{font-size:max(11.5px,23.5px*var(--t));margin-top:calc(25px*var(--t));line-height:1.48}}
@media(max-aspect-ratio:21/20){h1{font-size:calc(50px*var(--t));white-space:nowrap}.who{font-size:calc(17px*var(--t))}.edu,.con{font-size:calc(15.8px*var(--t))}.who,.edu,.con{margin-top:calc(8px*var(--t))}}
@media(max-width:480px) and (min-aspect-ratio:21/20){#home{padding-left:14px;padding-right:8px}#home .box{translate:none;max-width:calc(var(--pl) - 22px)}h1{font-size:25px;width:min-content}.who{font-size:11.5px;margin-top:8px}.edu{display:none}.con{font-size:12px;margin-top:8px}#say{font-size:11px;padding:3px 40px 3px 7px}#say b{font-size:12px}#ball{left:calc(var(--pl) + var(--pw) - 38px);width:36px;height:36px;top:calc(var(--pt) + var(--ph)/2 - 18px)}}
/* Half open. One half is his, the other is the lake */
#deck{display:none}#bend{position:fixed;right:14px;bottom:calc(14px + env(safe-area-inset-bottom));min-height:44px;padding:0 16px;border-radius:3px;background:#EEF3F3D9;color:#0E2027;font-weight:500;pointer-events:auto}#bend[hidden]{display:none}
body.fold #home .box{translate:none}body.fold #home{padding:0;overflow:hidden}body.fold #say{display:none}
body.fold #home::before{content:"";position:absolute;z-index:-1;opacity:1;inset:var(--gt) auto auto var(--gl);width:var(--gw);height:var(--gh);background:linear-gradient(90deg,#DDE4E4B8 0,#DDE4E494 45%,#DDE4E420);-webkit-mask:linear-gradient(#0000,#000 22%);mask:linear-gradient(#0000,#000 22%)}body.fold.dark #home::before{background:linear-gradient(90deg,#0A1620B8 0,#0A162094 45%,#0A162030)}body.fold.lap:not(.beside) #home::before{background:#DDE4E4B8}body.fold.lap:not(.beside).dark #home::before{background:#0A1620B8}
body.fold:is(.book,.three) #home::before{background:none!important}
body.fold #home .box{position:fixed;left:var(--bl);top:var(--bt);width:var(--bw);max-width:none;min-height:var(--bh);display:flex;flex-direction:column;justify-content:center}
body.fold.book #home .box,body.fold.lap:not(.beside) #home .box{justify-content:start}
body.fold h1{font-size:calc(50px*var(--u));width:min-content;line-height:.95}body.fold.lap:not(.beside) h1{width:auto;font-size:calc(42px*var(--u));white-space:nowrap}
body.fold .who{margin-top:calc(12px*var(--u));font-size:max(12.5px,16px*var(--u));line-height:1.35}body.fold .edu,body.fold .con{display:block;margin-top:calc(10px*var(--u));font-size:max(12.5px,15px*var(--u));line-height:1.35}
body.fold.lap:not(.beside) .con,body.fold.book .con{display:flex;flex-wrap:wrap;gap:0 calc(14px*var(--u))}body.fold.lap:not(.beside) :is(.who,.edu,.con){margin-top:calc(6px*var(--u))}
body.fold #deck{position:fixed;left:var(--dl);top:var(--dt);width:var(--dw);height:var(--dh);display:flex;flex-direction:column;justify-content:space-between;gap:calc(8px*var(--u));opacity:0;transition:opacity .9s}body.fold .ready #deck{opacity:1}
#dt{display:flex;align-items:start;gap:calc(20px*var(--u));padding-right:calc(84px*var(--u));min-height:0}#dy{font-size:calc(56px*var(--u));line-height:.95;font-weight:600;letter-spacing:-.03em;font-variant-numeric:tabular-nums;min-width:2.35em}
#dc{list-style:none;margin:0;padding:0;font-size:max(13px,17px*var(--u));line-height:1.25;font-weight:500}#dc button{pointer-events:auto;padding:calc(3.5px*var(--u)) 0}#dc button:hover,#dc .on{text-decoration:underline;text-underline-offset:4px}
#ruler{pointer-events:auto;touch-action:none;cursor:ew-resize;display:flex;align-items:end;height:clamp(52px,96px*var(--u),30vh);flex:none;-webkit-user-select:none;user-select:none}#ruler i{flex:1;height:100%;display:flex;flex-direction:column-reverse;gap:2px;padding:0 1px;transition:translate .25s cubic-bezier(.2,.8,.2,1)}
#ruler u{height:calc(20% - 2px);background:#ffffff80;box-shadow:inset 0 0 0 1px #0E202740;transition:background .25s}body.dark #ruler u{background:#C9DBFF2E;box-shadow:inset 0 0 0 1px #C9DBFF70}#ruler .on{translate:0 -5px}#ruler .on u,body.dark #ruler .on u{background:#E8963A;box-shadow:inset 0 0 0 1px #FFD79A}
body.fold #ball{scale:none;left:calc(var(--dl) + var(--dw) - 72px*var(--u));top:calc(var(--dt) + 2px);width:calc(68px*var(--u));height:calc(68px*var(--u))}body.fold.lap:not(.beside) #ball{top:calc(var(--bt) - 4px);width:calc(52px*var(--u));height:calc(52px*var(--u));left:calc(var(--dl) + var(--dw) - 52px*var(--u))}body.fold.book #ball{top:calc(var(--bt) + 4px)}body.fold.lap:not(.beside) :is(.who,.edu,.con),body.fold.lap:not(.beside) #dt{transition:opacity .35s}body.fold.lap:not(.beside) #dt{opacity:0;visibility:hidden}body.fold.lap:not(.beside).picked #dt{opacity:1;visibility:visible}body.fold.lap:not(.beside).picked :is(.who,.edu,.con){opacity:0;visibility:hidden}body.fold #ball::before,body.fold #ball::after{display:none}
body.fold.lap:not(.beside) #dt,body.fold:is(.book,.three) #dt{padding-right:0}body.fold.book #dt{gap:calc(14px*var(--u))}body.fold:is(.book,.lap:not(.beside)) #dc{font-size:max(12.5px,15px*var(--u))}body.fold.three #dt{flex-direction:column;gap:calc(10px*var(--u));padding-right:0}
body.fold dialog{position:fixed;left:var(--gl);top:var(--gt);width:var(--gw);height:var(--gh);margin:0}body.fold.lap #cd{gap:10px;padding:10px 20px}body.fold.lap #cd>div:last-child{display:none}body.fold #cd h2{font-size:24px}body.fold #cd .k{margin-top:8px}
"""+x[k:]
