import sys;sys.path[:0]=['/tmp','/home/claude/roger-whitney-website/scripts']
import sem_patch, fold_patch, course_patch, side_patch, swift_patch, way_patch, shelf_patch, page_patch, extra_patch, noabout_patch, plan_patch, cv_patch, find_patch, year_patch, sched_patch, left_patch, lib_patch, books_patch, connect_patch, kit_patch
import re
w=open('/tmp/world.pre-day.js').read();s=open('/tmp/site.pre-day.js').read();x=open('/tmp/index.pre-day.html').read()
def R(a,b,n=1):
    global w
    assert w.count(a)==n,(w.count(a),a[:90]); w=w.replace(a,b)
# ---------- the whole day ----------
R("uniform vec2 peak; uniform vec3 wipe;","uniform vec2 peak; uniform vec3 wipe, moon, hour, luna; uniform float veil;")
R(" + vec3(.62,.70,.88) * y.b * .085 * lit;",";")
R("vec3 dawn(vec3 d);\n","""vec3 dawn(vec3 d);
/* The moon as it is today: luna.x is its angle from the sun, luna.yz the way it travels */
vec3 orb(vec3 c, vec3 d, float nf){ float m = dot(d, moon), full = .5 - .5 * cos(luna.x); c += vec3(.50,.63,.86) * (pow(max(m, 0.), 16.) * .055 + pow(max(m, 0.), 180.) * .24) * full * nf * (1. - .6 * veil); if (m < .99 || d.z > -.05) return c;
vec2 q = (d.xy / -d.z - moon.xy / -moon.z) / .034; float l = length(q); if (l > 1.06) return c; vec3 n = vec3(q, sqrt(max(0., 1. - l * l)));
float side = luna.x < 3.14159 ? 1. : -1., li = smoothstep(-.05, .16, dot(n, vec3(luna.yz * side * abs(sin(luna.x)), -cos(luna.x)))), sea = smoothstep(.40, .66, ns(q * .085 + .37) * .7 + ns(q * .24 + .11) * .3), pit = ns(q * .9);
vec3 face = vec3(1.95,1.93,1.80) * mix(1., .50, sea) * (.80 + .32 * pit) * (.72 + .28 * n.z) * (1. - .72 * veil); vec3 lit = mix(max(c, vec3(1.12,1.13,1.12) * mix(1., .80, sea)), face, nf), dark = mix(c, min(c, vec3(.040,.058,.095)) * .62 + vec3(.004,.006,.010) * (1. - sea), nf); return mix(c, mix(dark, lit, li), smoothstep(1.03, .97, l)); }
vec3 day(vec3 d, float e, float mu){ float al = hour.x, nf = hour.y, up = smoothstep(.15 - hour.z, .47 - hour.z, al), az = atan(d.x, -d.z), near = exp(-pow((az - atan(sun.x, -sun.z)) / .36, 2.)), dim = mix(1., .30, smoothstep(.02, -.36, al));
vec3 lo = mix(mix(vec3(.40,.23,.24), vec3(1.30,.60,.22), near), vec3(.20,.18,.27), smoothstep(0., .21, e)); lo = mix(lo, vec3(.040,.062,.135), smoothstep(.10, .56, e)) * dim * .80;
vec3 hi = mix(vec3(.74,.82,.84), vec3(.37,.57,.70), smoothstep(0., .24, e)); hi = mix(hi, vec3(.12,.31,.51), smoothstep(.15, .74, e)); vec3 c = mix(lo, hi, up);
vec2 q = d.xz / (d.y + .14); float w = ns(q * vec2(.035,.11) + time * .0016) * .6 + ns(q * vec2(.09,.31) - time * .0021) * .4, cl = smoothstep(.49, .74, w) * smoothstep(.02, .20, e) * (1. - .45 * smoothstep(.55, 1., e));
c = mix(c, mix(mix(vec3(.30,.20,.26), vec3(1.35,.62,.34), near * smoothstep(.62, .05, e)) * dim, vec3(1.02,1.03,1.02), up), cl * .55);
vec3 sc = mix(vec3(1.45,.56,.17), vec3(1.,.93,.80), up); c += sc * (pow(mu, 7.) * mix(.34, .16, up) + pow(mu, 60.) * .55 + pow(mu, 900.) * 2.) * smoothstep(-.22, .03, al) + sc * smoothstep(.0305, .0270, d.z < -.05 ? length(d.xy / -d.z - sun.xy / -sun.z) : 1.) * mix(7., 18., up);
if (nf > .001) c = mix(c, night(d, e, 0.), nf); c = orb(c, d, nf); float hill = .008 + .034 * ridge(az, .24, .5), hs1 = smoothstep(.0014, -.0014, d.y - hill);
return mix(c, mix(mix(vec3(.050,.038,.045), vec3(.44,.54,.56), up), vec3(.0025,.005,.009), nf), hs1); }
""")
R("return peaks(d, e, mu); return night(d, e, mu); }","return peaks(d, e, mu); if (id < 4.5) return night(d, e, mu); return day(d, e, mu); }")
R("wipe: { value: new T.Vector3(-.25, .1, 0) } };","""wipe: { value: new T.Vector3(-.25, .1, 0) }, moon: { value: new T.Vector3(.3, -.3, -1).normalize() }, hour: { value: new T.Vector3(1, 0, 0) }, luna: { value: new T.Vector3(3.14, 1, 0) }, veil: { value: 0 } }; const SUN = shared.sun.value.clone(), gold = TINT[2].map((v) => new T.Vector3(...v)), blue = TINT[4].map((v) => new T.Vector3(...v)), tmp = new T.Vector3(); let day0 = null, live = null, told = false, phase = null, ink = false;
/* Where the sun and moon really are for San Diego, good to about half a degree */
const RAD = Math.PI / 180, LAT = 32.7757 * RAD, LON = -117.0719, wrap = (a) => ((a % 360) + 360) % 360;
const arc = (lam, bet, d) => { const l = lam * RAD, b = bet * RAD, e = 23.4393 * RAD, dec = Math.asin(Math.sin(b) * Math.cos(e) + Math.cos(b) * Math.sin(e) * Math.sin(l)), ra = Math.atan2(Math.sin(l) * Math.cos(e) - Math.tan(b) * Math.sin(e), Math.cos(l)) / RAD, h = wrap(280.46061837 + 360.98564736629 * d + LON - ra), H0 = Math.acos((Math.sin(-.833 * RAD) - Math.sin(LAT) * Math.sin(dec)) / (Math.cos(LAT) * Math.cos(dec))) / RAD, H = h > 180 ? h - 360 : h; return Math.abs(H) < H0 ? Math.PI * (H + H0) / (2 * H0) : Math.PI + Math.PI * wrap(H - H0) / (360 - 2 * H0); };
const heavens = (ms) => { const d = ms / 864e5 + 2440587.5 - 2451545, g = (357.529 + .98560028 * d) * RAD, ls = 280.459 + .98564736 * d + 1.915 * Math.sin(g) + .020 * Math.sin(2 * g), L = 218.316 + 13.176396 * d, M = (134.963 + 13.064993 * d) * RAD, F = (93.272 + 13.229350 * d) * RAD, D2 = 2 * (297.850 + 12.190749 * d) * RAD, lm = L + 6.289 * Math.sin(M) + 1.274 * Math.sin(D2 - M) + .658 * Math.sin(D2) - .186 * Math.sin(g), bm = 5.128 * Math.sin(F); return { sun: arc(ls, 0, d), moon: arc(lm, bm, d), age: wrap(lm - ls) * RAD }; };
const edge = (ms) => { const up = Math.sin(heavens(ms).sun) > 0; let t = ms; for (let n = 0; n < 200 && Math.sin(heavens(t).sun) > 0 === up; n++) t -= 6e5; return t; };""")
R("[.003, .008, .016]].map","[.003, .008, .016], [.10, .22, .27]].map")
# panes turn from day to night one by one
R("if (noct > .001) { float m =","float nt = noct <= 0. ? 0. : clamp((noct * 1.35 - (P.x * .75 + (1. - P.y) * .25)) / .35, 0., 1.); nt = nt * nt * (3. - 2. * nt); if (nt > .001) { float m =")
R("col = mix(col, g * mix(ga, 1., nk), noct); a = mix(a, mix(ga, 1., nk), noct); }","col = mix(col, g * mix(ga, 1., nk), nt); a = mix(a, mix(ga, 1., nk), nt); }")
a=w.index("const sc = shared.scene.value; if (sc.z < 1)");b=w.index("if (sc.y === 1) { const v = shared.wipe.value;")
w=w[:a]+"""const sc = shared.scene.value; if (sc.z < 1) sc.z = jump ? 1 : Math.min(1, sc.z + dt / 1.6); const N5 = sc.y === 5; let al = 1, dusk5 = 0;
/* One whole day: the sun takes its half circle over the portrait, then the moon takes the same path */
if (N5) { const real = api.date || Date.now(); if (live === null) { live = liveSky; told = false; day0 = live ? edge(real) - 6e5 : (() => { let t = real; if (Math.sin(heavens(t).sun) <= 0) t = edge(t) - 36e5; return edge(t) - 9e5; })(); liveAt = 0; }
let ms; if (calm.matches) ms = real; else if (live) { liveAt += dt; const u = clamp(liveAt / 9); ms = mix(day0, real, 1 - Math.pow(1 - ease(u), 1.6)); if (u >= 1 && !told) { told = true; onEvent('now', real, .5 - .5 * Math.cos(heavens(real).age)); } } else ms = day0 += dt * 144e4 * (.50 + .95 * Math.min(1, Math.abs(shared.hour.value.x)));
const hv = heavens(ms), th = hv.sun, as = W / H, Lf = b.half * as * (1 + b.ex) - .042, Rt = b.half * as * (1 - b.ex) - .042, cx = (Rt - Lf) / 2, rx = (Rt + Lf) / 2, ry = Math.min(.66, b.half * (1 + b.ey) - .050); al = Math.sin(th); dusk5 = ease((-al - .02) / .32); const rising = Math.cos(th) > 0; shared.hour.value.set(al, dusk5, rising ? .15 * (1 - ease((al - .75) / .25)) : 0); tmp.set(cx - rx * Math.cos(th), ry * al, -1).normalize(); shared.sun.value.lerp(tmp, jump ? 1 : 1 - Math.exp(-dt * (sc.z < 1 ? 5 : 14))).normalize(); shared.moon.value.set(cx - rx * Math.cos(hv.moon), ry * Math.sin(hv.moon), -1).normalize(); { const tx = rx * Math.sin(hv.moon), ty = ry * Math.cos(hv.moon), tl = Math.hypot(tx, ty); shared.luna.value.set(hv.age, tx / tl, ty / tl); const px = (cx - rx * Math.cos(hv.moon)) / (b.half * as) + b.ex, my = ry * Math.sin(hv.moon) / b.half - b.ey, bx = api.words || [9, 9, 9, 9], over = clamp((Math.min(px - bx[0], bx[2] - px) + .06) / .07) * clamp((Math.min(my - bx[3], bx[1] - my) + .09) / .09); shared.veil.value = mix(shared.veil.value, over, jump ? 1 : 1 - Math.exp(-dt * 2)); } ink = al > (rising ? .17 : .29); const ph = al < -.13 ? 'night' : al > (rising ? .045 : .29) ? 'day' : 'gold'; if (ph !== phase) { phase = ph; onEvent('hour', ph); } }
else { phase = null; live = null; shared.sun.value.lerp(SUN, jump ? 1 : 1 - Math.exp(-dt * 3)).normalize(); }
if (N5) tmp.copy(DEEP[2]).lerp(DEEP[5], ease((al - .1) / .4)).lerp(DEEP[4], dusk5); else tmp.copy(DEEP[sc.y]); shared.deep.value.lerp(tmp, jump ? 1 : 1 - Math.exp(-dt * 3));
const lamp = N5 ? !ink : !!TINT[sc.y], nv = glass.uniforms.noct; nv.value = jump ? +lamp : N5 ? clamp(nv.value + (lamp ? 1 : -1) * dt / 2.2) : mix(nv.value, lamp ? 1 : 0, 1 - Math.exp(-dt * 3)); if (!lamp && nv.value < .002) nv.value = 0;
if (lamp) glass.uniforms.hue.value.forEach((v, n) => { if (N5) tmp.copy(gold[n]).lerp(blue[n], dusk5); else tmp.set(...TINT[sc.y][n]); v.lerp(tmp, jump || nv.value < .05 ? 1 : 1 - Math.exp(-dt * 3)); });
"""+w[b:]
R("shared.trail.value = sc.y !== 4 ? 0 :","shared.trail.value = N5 ? clamp((-al - .10) / .5) * 1.12 : sc.y !== 4 ? 0 :")
# ---------- the eclipse ----------
a=w.index("if (bt >= 0. && bk == 4) {");b=w.index("a = film(a * (.80 + white * 1.6) * fade);")
w=w[:a]+"""if (bt >= 0. && bk == 4) { vec2 gem = vec2(box.z - .004, box.w - .055), dm = (v - gem) * vec2(asp, 1.); float dl = length(dm), R = 2.5 * smoothstep(0., 1., clamp((bt - 2.72) / 1.75, 0., 1.)), veil = bt < 2.72 ? 1. : smoothstep(R - .62, R, dl), dk = smoothstep(0., 1.05, bt) * veil, live = smoothstep(.35, 2.2, bt) * (1. - smoothstep(2.9, 4.0, bt));
vec2 ins = min(v - box.xy, box.zw - v); float inside = step(0., min(ins.x, ins.y)), sea = smoothstep(hz + .003, hz - .003, v.y); { float bright = K.w > 1.5 ? 2.4 : .9; vec3 dim = min(a, vec3(bright)); float g = dot(dim, vec3(.3,.5,.2)); a = mix(a, mix(dim, vec3(g), .55) * mix(cD, cI, inside), dk); }
a += cH * dk * exp(-abs(v.y - hz) * mix(11., 20., sea)) * .34 * (1. - inside) * (.7 + .6 * texture2D(noise, vec2(v.x * .21, .4)).r);
{ vec2 g = v * vec2(asp, 1.) * 64., id = floor(g), f = fract(g) - .5; float k = h(id * .0173 + .11); a += vec3(.80,.88,1.) * step(.962, k) * smoothstep(.085, 0., length(f - vec2(h(id * .031) - .5, h(id * .047) - .5) * .6)) * dk * smoothstep(.7, 1.5, bt) * (.7 + 1.5 * fract(k * 971.)) * min(K.w, 1.) * (1. - sea) * (1. - inside) * smoothstep(hz + .02, hz + .16, v.y); }
a += crown(v, .003) * live * mix(1., .10, sea);
if (v.y < hz) { float dp = hz - v.y; vec2 wob = (vec2(texture2D(noise, vec2(v.x * .7, dp * 5.5 + t * .03)).r, texture2D(noise, vec2(v.x * .5 + .3, dp * 7. - t * .04)).r) - .5) * vec2(.022, .055) * (.25 + dp * 3.); a += crown(vec2(v.x, hz + dp) + wob, .012) * live * .38 * exp(-dp * 1.5); }
float dp = smoothstep(2.18, 2.72, bt) * (1. - smoothstep(2.80, 4.3, bt)); dp *= dp;
{ float al = (box.w - v.y), on = exp(-abs(v.x - box.z) * asp * 420.) * step(0., al), bd = pow(texture2D(noise, vec2(.37, v.y * 5.3)).r, 3.); a += cB * 1.4 * on * smoothstep(.45, .9, bd * 2.2) * smoothstep(1.95, 2.3, bt) * (1. - smoothstep(2.5, 2.75, bt)) * exp(-al * 9.) * 3.; }
a += mix(cB, vec3(1.7), .55) * 1.1 * dp * (exp(-dl * 40.) * 8. + exp(-dl * 11.) * .75 + exp(-dl * 3.4) * .07 + exp(-abs(dm.y) * 260.) * exp(-abs(dm.x) * 2.6) * 1.7 + exp(-abs(dm.x) * 300.) * exp(-abs(dm.y) * 6.) * 1.1);
a += cA * exp(-pow((dl - R + .3) / .10, 2.)) * smoothstep(2.72, 2.95, bt) * (1. - smoothstep(3.1, 3.7, bt)) * .05; }
"""+w[b:]
R("void main(){ vec2 c = v - .5; vec3 a = texture2D(s, v).rgb + texture2D(b, v)","""/* The corona: long soft streamers, fine threads, a hot thin edge and a few rose flames */
vec3 crown(vec2 p, float s){ vec2 c2 = (box.xy + box.zw) * .5, hf = (box.zw - box.xy) * .5, q = (abs(p - c2) - hf) * vec2(asp, 1.); float o = length(max(q, 0.)) + min(max(q.x, q.y), 0.); if (o < -s) return vec3(0.); float skin = smoothstep(-s, 0., o);
vec2 u = normalize((p - c2) * vec2(asp, 1.)); float tw = o * .10, cs = cos(tw), sn = sin(tw); u = vec2(u.x * cs - u.y * sn, u.x * sn + u.y * cs); float fl = bt * .011;
float big = texture2D(noise, u * .16 + fl).r, mid = texture2D(noise, u * .55 - fl).r, thr = texture2D(noise, u * 1.9 + vec2(fl, -fl) + o * .22).r, fin = texture2D(noise, u * 4.3 - o * .35).r, n = big * .60 + mid * .28 + thr * .12, len = mix(.022, .21, pow(smoothstep(.36, .72, n), 1.9)) * K.x; o = max(o, 0.);
float soft = exp(-o / len) * mix(.85, .62 + .34 * smoothstep(.28, .74, thr) + .22 * smoothstep(.35, .75, fin), min(K.y, 1.)), hot = exp(-o * 62.), edge = exp(-o * 380.), rose = smoothstep(.60, .74, texture2D(noise, u * .82 + .31).r) * exp(-o * 120.) * (1. - exp(-o * 700.));
return skin * (cA * soft * .62 + cB * hot * .75 + mix(cB, vec3(1.7), .45) * edge * 1.7 + vec3(2.0,.30,.16) * rose * 1.1 * K.z + cA * fog * (exp(-o * 5.) * .30 + exp(-o * 2.2) * .12 * smoothstep(.36, .70, big))); }
void main(){ vec2 c = v - .5; vec3 a = texture2D(s, v).rgb + texture2D(b, v)""")
R("let kind = 0, first = true","let liveSky = false, liveAt = 0; let kind = 0, first = true")
R("sky(n) { setSky(n); }","sky(n) { const nx = n > 5; if (n > 4 && nx !== liveSky) dayAgain(); liveSky = nx; setSky(Math.min(n, 5)); }")
R("let setSky = () => {},","let setSky = () => {}, dayAgain = () => {},")
R("setSky = (n) => {","dayAgain = () => { live = null; };\nsetSky = (n) => {")
R("uniform float t, white, fade, asp, bt; uniform int bk;","uniform float t, white, fade, asp, bt, hz, fog; uniform vec3 cA, cB, cH, cD, cI, glow; uniform vec4 K; uniform int bk;")
R("bt: { value: -1 }, bk: { value: 0 },","bt: { value: -1 }, hz: levelZ, fog: { value: 0 }, cA: { value: new T.Vector3() }, cB: { value: new T.Vector3() }, cH: { value: new T.Vector3() }, cD: { value: new T.Vector3() }, cI: { value: new T.Vector3() }, K: { value: new T.Vector4() }, glow: glowU, bk: { value: 0 },")
R("levelU = { value: .5 },","levelU = { value: .5 }, levelZ = { value: .5 },")
R("levelU.value = (1 + shot.ey) / 2;","levelU.value = (1 + shot.ey) / 2; levelZ.value = 1 - levelU.value;")
R("[0, .3, .7, .9, 1.5][kind]","[0, .3, .7, .9, 2.74][kind]"); R("late = K === 4 ? 1.62 :","late = K === 4 ? 2.7 :"); R(".10, .20, .62][K]",".10, .20, .0][K]")
R("mu.bt.value = K ? L : -1;","mu.bt.value = K && L < 6 ? L : -1;"); R("if (K) { o.position.copy(shared.sun.value)","if (K && L < 6) { o.position.copy(N5 && al < 0 ? shared.moon.value : shared.sun.value)")
R("vec3(1.5,.92,.40) * e *","glow * e *"); R("vec3(1.9,1.45,.92) * bd","glow * 1.35 * bd"); R("vec3(1.,.8,.5) * pow(bd, 6.)","glow * .7 * pow(bd, 6.)"); R("vec3(2.1,1.45,.72) * fl","glow * 1.45 * fl"); R("uniform int gk; uniform vec3 hue[5];","uniform int gk; uniform vec3 hue[5], glow;"); R("gk: { value: 0 },","gk: { value: 0 }, glow: glowU,"); R("const g = new T.BoxGeometry(1, 1, 1);","const glowU = { value: new T.Vector3(1.5, .92, .40) }; const g = new T.BoxGeometry(1, 1, 1);")
R("a = mix(a, vec3(1.,.985,.955), clamp(white, 0., 1.));","a = mix(a, mix(vec3(1.), glow / max(glow.r, max(glow.g, glow.b)), .16), clamp(white, 0., 1.));")
R("mu.bk.value = K;","mu.bk.value = K; if (L < .15) { const s = N5 ? { day: 0, gold: 2, night: 4 }[phase] || 0 : sc.y, m = LIGHT[s]; glowU.value.set(...GLOW[s]); mu.fog.value = m[6]; ['cA', 'cB', 'cH', 'cD', 'cI', 'K'].forEach((k, n) => mu[k].value.set(...m[n])); }")
R("const SUN = shared.sun.value.clone()","""/* Every sky has its own light. Eclipse: streamers, hot edge, horizon, darkness, him in the dark, [reach, threads, flames, stars], fog */
const GLOW = [[1.5,.92,.40], [1.02,1.16,1.0], [1.75,.72,.22], [1.42,.88,.70], [.78,1.0,1.55]], LIGHT = [
[[1.32,.92,.62], [1.6,1.2,.80], [.62,.25,.13], [.013,.013,.014], [.060,.058,.055], [1,1,.8,1], 0],
[[.74,.94,.84], [1.15,1.32,1.18], [.17,.23,.19], [.075,.105,.092], [.085,.115,.105], [1.5,.15,0,0], 1],
[[1.55,.55,.14], [2.1,1.0,.36], [1.05,.27,.04], [.022,.011,.008], [.085,.045,.028], [1.3,1,3.2,.4], 0],
[[1.05,.90,.92], [1.45,1.35,1.36], [.70,.27,.26], [.030,.040,.066], [.055,.060,.075], [.85,1,.6,1.2], 0],
[[.40,.62,1.15], [.90,1.14,1.65], [.34,.07,.03], [.42,.085,.030], [.95,.27,.10], [.50,1,0,2], 0]];
const SUN = shared.sun.value.clone()""")
R("back = sky(normalize(vec3(V.x, abs(V.y) + .02, V.z)));","back = sky(normalize(vec3(V.x, abs(V.y) + .02 * smoothstep(.05, 0., abs(V.y)), V.z)));")
# a clean contour, and shadow lines that stop before it
R("beam = draw < -.5 ? 0. : exp(-sw * sw * 900.); inkA","beam = draw < -.5 ? 0. : exp(-sw * sw * 900.); vec3 body3 = texture2D(portrait, P).rgb; float rimM = body3.g * (1. - smoothstep(.02, .17, body3.b)), calmE = smoothstep(.17, .62, body3.b), nite = clamp((noct * 1.35 - (P.x * .75 + (1. - P.y) * .25)) / .35, 0., 1.); inkA = mix(max(inkA, rimM * .55 * ink), inkA * calmE, nite); inkA")
R("float m = texture2D(portrait, P).g, lum = (pow(tone, .85) * .95 + .10) * m,","float m = body3.g, lum = (pow(tone, .85) * .95 + .10) * m,")
R("lum * .80, clamp(wd * 1.5 - .25, 0., .75)) * ink","lum * .80, clamp(wd * 1.5 - .25, 0., .75)); l2 = max(l2, rimM * .46) * ink")
R("float L = P.y * 126.,","float L = P.y * 168.,")
R("api.info = () =>","api.portrait = (src) => new Promise((ok, no) => new T.TextureLoader().load(src, (x) => { x.minFilter = T.LinearMipmapLinearFilter; x.anisotropy = 8; x.colorSpace = T.NoColorSpace; const old = glass.uniforms.portrait.value; glass.uniforms.portrait.value = x; if (old !== x) old.dispose(); ok(); }, undefined, no));\napi.info = () =>")
i=w.index("const mid = (BOTTOM + 7 - EYE.y) / D; return wide ?");j=w.index("};",i)
w=w[:i]+"""const mid = (BOTTOM + 7 - EYE.y) / D, f = api.fit(), keep = Math.max(half, .27 / Math.max(.3, 1 - 364 * f.s / H)); return wide ? { half: half * 1.04, ex: .38 * Math.min(1, 2 / as), ey: mid / (half * 1.04) - .17 } : { half: keep, ex: 0, ey: (mid + 7 / D) / keep - .95 """+w[j:]
R("api.info = () =>","/* One measure for wide screens (k), one for upright ones (s), and the free space beside the page on very wide ones */\napi.fit = () => ({ k: clamp(Math.min(W / 1470, H / 840), .4, 3), s: clamp(Math.min(W / 385, H / 800), 1, 2.8), off: Math.max(0, (W - 2 * H) / 2) });\napi.info = () =>")
w=left_patch.world(year_patch.world(find_patch.world(cv_patch.world(noabout_patch.world(extra_patch.world(page_patch.world(swift_patch.world(side_patch.world(course_patch.world(fold_patch.world(w)))))))))))
open('world.js','w').write(w)
def S(a,b):
    global s
    assert s.count(a)==1,a[:80]; s=s.replace(a,b)
i=s.index("document.body.classList.toggle('dark', n > 1);");j=s.index("if (home.classList.contains('whole')) speak(hint()); W.sky(n);")
s=s[:i]+"sky0 = n; nowLine = ''; mood(['', 'mist', 'sunset', 'dusk', 'night', '', ''][n]); "+s[j:]
S("const hint = () => ","const hint = () => sky0 === 6 && nowLine ? nowLine : ")
S("const skies = [","let sky0 = 0, nowLine = '';\nconst mood = (m) => { ['mist', 'sunset', 'dusk', 'night'].forEach((k) => document.body.classList.toggle(k, k === m)); document.body.classList.toggle('dark', !!m && m !== 'mist'); };\nconst skies = [")
S("'1.75s', '1.62s']","'1.75s', '2.86s']")
S("if (ev === 'size') place();","if (ev === 'size') { place(); const q = $('#home .box').getBoundingClientRect(); W.words = innerWidth > 820 ? [q.left / innerWidth * 2 - 1, 1 - q.top / innerHeight * 2, q.right / innerWidth * 2 - 1, 1 - q.bottom / innerHeight * 2] : [9, 9, 9, 9]; }\nif (ev === 'now') { nowLine = 'Every pane is a course. San Diego, ' + new Date(i).toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit', timeZone: 'America/Los_Angeles' }) + '.'; if (home.classList.contains('whole') && !say.classList.contains('lit')) speak(hint()); }\nif (ev === 'hour') { mood({ day: '', gold: 'sunset', night: 'night' }[i]); if (home.classList.contains('whole') && !say.classList.contains('lit')) speak(hint()); }")
S(" : 'The 42 bright stars are his years at SDSU.')"," : HINT)")
S("window.__open = open;","""window.__open = open;

/* Inside the admin page, the choices arrive as messages */
if (document.documentElement.dataset.admin !== undefined) { document.body.classList.add('preview'); const set = (list, n) => { if (list[n] && list[n].getAttribute('aria-pressed') !== 'true') list[n].click(); }, lines = (box, v) => { box.replaceChildren(...v.split('\\n').map((x) => x.trim()).filter(Boolean).map((x) => el('li', { textContent: x }))); };
addEventListener('message', (e) => { if (e.source !== parent) return; const m = e.data || {}; if (m.sky != null) set(skies, m.sky); if (m.water != null) set(waters, m.water); if (m.light != null) set(lights, m.light); if (m.film != null) set(films, m.film);
if (m.words) { const w = m.words; $('#home h1').textContent = w.name; lines($('#home .who'), w.who); lines($('#home .edu'), w.edu); const c = $('#home .con'), a = (h, t) => el('li', {}, el('a', { href: h, textContent: t })); c.replaceChildren(); if (w.email) c.append(a('mailto:' + w.email, w.email)); if (w.phone) c.append(a('tel:+1' + w.phone.replace(/\\D/g, ''), w.phone)); if (w.office) c.append(el('li', { textContent: w.office })); }
if (m.portrait) { const u = typeof m.portrait === 'string' ? m.portrait : URL.createObjectURL(m.portrait); W.portrait(u).then(() => parent.postMessage({ home: 'portrait' }, '*'), () => parent.postMessage({ home: 'noportrait' }, '*')); }
if (m.play === 'light') { const on = lights.find((b) => b.getAttribute('aria-pressed') === 'true'); on.click(); } if (m.play === 'film') { films.find((b) => b.getAttribute('aria-pressed') === 'true').click(); } });
parent.postMessage({ home: 'ready' }, '*'); }""")
i=s.index("const place = () => {");j=s.index("};",i)+2
s=s[:i]+"""const upright = () => innerWidth / innerHeight <= 1.05;
const place = () => { if (!W.frame) return; const f = W.frame(), m = W.fit(), r = document.documentElement.style, set = (n, v) => r.setProperty('--' + n, v); set('pl', f.left + 'px'); set('pw', f.width + 'px'); set('pt', f.bottom + 4 + 'px'); set('ph', Math.max(52, f.unit * 1.05) + 'px'); set('k', m.k); set('s', m.s); set('off', m.off + 'px'); set('b', upright() ? m.s : Math.max(1, m.k)); set('in', innerWidth > 600 ? f.left + 'px' : '20px'); };"""+s[j:]
s=s.replace("W.words = innerWidth > 820 ?","W.words = !upright() ?").replace("(innerWidth > 820 ? 'Every pane is a course, every bright star","(!upright() ? 'Every pane is a course, every bright star")
s=sem_patch.site(kit_patch.site(connect_patch.site(books_patch.site(lib_patch.site(left_patch.site(sched_patch.site(year_patch.site(find_patch.site(cv_patch.site(noabout_patch.site(extra_patch.site(page_patch.site(plan_patch.site(shelf_patch.site(way_patch.site(swift_patch.site(side_patch.site(course_patch.site(fold_patch.site(s))))))))))))))))))))
open('site.js','w').write(s)
def X(a,b):
    global x
    assert x.count(a)==1,a[:80]; x=x.replace(a,b)
X('aria-pressed="false">Night</button>','aria-pressed="false">Night</button><button type="button" aria-pressed="false">Full day</button><button type="button" aria-pressed="false">Right now</button>')
k=x.index("@keyframes dim");l=x.index("@keyframes born")
x=x[:k]+"@keyframes dim{0%,100%{opacity:1}23%,58%{opacity:.06}88%{opacity:1}}.born.eclipse .box{animation:dim 4.6s ease-in-out}@media(max-width:820px){.born.eclipse::before{animation:dim 4.6s ease-in-out}}@media(min-width:821px){#home::before{content:\"\";position:absolute;z-index:-1;inset:0 59% 0 0;opacity:0;transition:opacity 1.2s;background:radial-gradient(ellipse 70% 60% at 27% 57%,#24120FB8 0,#24120F8C 45%,#24120F00 100%)}body.sunset #home::before{opacity:1}}body:has(.born.eclipse) :is(.pick,header){animation:dim 4.6s ease-in-out}\n"+x[l:]
X('body.night #say{','body.night #home .box{text-shadow:0 0 16px #060D1CC0,0 1px 4px #060D1CB0}body.night #say{')
i=x.index("header{top:auto;bottom:0;height:calc(52px");j=x.index("\n",i);hd=x[i:j+1];x=x[:i]+x[j+1:]
i=x.index("#home{overflow:hidden}#home::before{content");j=x.index("\n",i);x=x[:i]+x[j+1:]
x=x.replace("@media(max-width:820px){.born.eclipse::before","@media(max-aspect-ratio:21/20){.born.eclipse::before").replace("@media(min-width:821px){#home::before","@media not all and (max-aspect-ratio:21/20){#home::before")
x=x.replace("@media(max-height:980px) and (min-width:821px){h1{font-size:clamp(44px,6vw,92px)}}\n","")
k=x.index("@media(prefers-reduced-motion:reduce)")
x=x[:k]+"""/* Every screen: beside each other when there is width, one above the other when there is height */
:root{--k:1;--s:1;--b:1;--off:0px;--in:20px}
#ball{scale:var(--b);transform-origin:50% 0}
@media not all and (max-aspect-ratio:21/20){
#home{padding:calc(64px*var(--k)) 20px calc(20px*var(--k)) calc(var(--off) + max(20px,58px*var(--k)));--fs:calc(16px*var(--b))}
#home .box{max-width:calc(var(--pl) - var(--off) - max(20px,58px*var(--k)) - 26px)}
h1{font-size:calc(118px*var(--k));width:min-content}.who{font-size:max(14px,27px*var(--k));margin-top:calc(30px*var(--k))}.edu,.con{font-size:max(13.5px,23.5px*var(--k));margin-top:calc(26px*var(--k))}
#say{font-size:calc(16px*var(--b));padding:calc(8px*var(--b)) calc(14px*var(--b))}#say b{font-size:calc(18px*var(--b))}
}
@media not all and (max-aspect-ratio:21/20) and (max-height:0px){}
@media (min-aspect-ratio:21/20) and (max-height:520px){#home{padding-top:12px;padding-bottom:12px}h1{width:auto}.who,.edu,.con{line-height:1.36}#say{font-size:14px;padding:4px 56px 4px 10px}#say b{font-size:15px}#ball{left:calc(var(--pl) + var(--pw) - 50px);top:calc(var(--pt) + var(--ph)/2 - 22px);width:44px;height:44px}#ball i{inset:7px}#ball::before,#ball::after{display:none}}
@media(max-aspect-ratio:21/20){
"""+hd+"""
#home{overflow:hidden;align-content:start;padding:calc(var(--pt,60%) + var(--ph,56px) + 14px*var(--s)) 20px 0 var(--in)}
#home::before{content:"";position:absolute;z-index:-1;inset:calc(var(--pt,60%) + var(--ph,56px)*.4) 0 0;background:linear-gradient(0deg,#E9EDECE0 55%,#E9EDEC00)}
body.dark #home::before{background:linear-gradient(0deg,#0A171DE0 50%,#0A171D00)}
#home .box{max-width:none;width:100%}h1{font-size:clamp(36px,12vw,56px*var(--s))}.who{margin-top:calc(8px*var(--s));font-size:calc(min(16px,4.15vw)*var(--s));line-height:1.35}.edu{margin-top:calc(8px*var(--s));font-size:calc(15px*var(--s));line-height:1.35}
.con{margin-top:calc(8px*var(--s));font-size:calc(15px*var(--s));line-height:1.35;display:flex;flex-wrap:wrap;gap:4px calc(16px*var(--s))}
#say{font-size:clamp(11.5px,calc(var(--pw)*.062),15px*var(--s));line-height:1.25;padding:4px calc(58px*var(--s)) 4px calc(10px*var(--s))}#say b{font-size:calc(16px*var(--s))}
#ball{left:calc(var(--pl,50%) + var(--pw,40%) - 8px*var(--s) - 52px);top:calc(var(--pt,60%) + var(--ph,56px)/2 - 26px);width:52px;height:52px;transform-origin:100% 50%}#ball i{inset:8px}#ball::before,#ball::after{display:none}
}
"""+x[k:]
x=x.replace("@media not all and (max-aspect-ratio:21/20) and (max-height:0px){}\n","").replace("--fs:calc(16px*var(--b))","")
x=sem_patch.page(kit_patch.page(connect_patch.page(books_patch.page(lib_patch.page(left_patch.page(sched_patch.page(year_patch.page(find_patch.page(cv_patch.page(noabout_patch.page(extra_patch.page(page_patch.page(plan_patch.page(shelf_patch.page(way_patch.page(swift_patch.page(side_patch.page(course_patch.page(fold_patch.page(x))))))))))))))))))))
open('index.html','w').write(x)
