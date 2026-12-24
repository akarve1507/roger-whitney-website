/* The film: 98 panes of glass that line up into one picture from one place. */
window.World = (() => {
const T = window.THREE, C = window.COURSES, N = C.length;
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), mix = (a, b, t) => a + (b - a) * t;
const ease = (t) => { t = clamp(t); return t * t * (3 - 2 * t); }, ease5 = (t) => { t = clamp(t); return t * t * t * (t * (t * 6 - 15) + 10); };
const calm = matchMedia('(prefers-reduced-motion: reduce)');
let seed = 41; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const EYE = new T.Vector3(0, .5, 0), D = 26, PW = 1.6, BOTTOM = 1.35;

/* Every pane keeps its size and place as seen from EYE, whatever its depth */
const PEAK = {"1994":-0.7,"1995":-0.6748,"1996":-0.6495,"1997":-0.6243,"1998":-0.599,"1999":-0.5738,"2000":-0.5486,"2001":-0.5233,"2002":-0.4981,"2003":-0.4729,"2004":-0.4476,"2005":-0.4224,"2006":-0.3971,"2007":-0.3719,"2008":-0.3467,"2009":-0.3214,"2010":-0.2962,"2011":-0.271,"2012":-0.2457,"2013":-0.2205,"2014":-0.1952,"2015":-0.17,"2016":0.185,"2017":0.2044,"2018":0.2238,"2019":0.2431,"2020":0.2625,"2021":0.2819,"2022":0.3013,"2025":0.3206,"2026":0.34};
/* portrait drawn in light: moonlight at night, alpenglow in the mountains */
const TINT = { 2: [[.78,.53,.36],[1.46,1.14,.74],[.020,.015,.013],[.088,.054,.031],[.46,.31,.17]], 4: [[.40,.58,.95],[1.22,1.20,1.10],[.010,.024,.052],[.040,.075,.135],[.20,.31,.48]], 3: [[.66,.72,.78],[1.30,1.17,.98],[.012,.024,.034],[.050,.082,.106],[.26,.32,.36]] };
const DEEP = [[.10, .20, .24], [.40, .45, .47], [.035, .05, .06], [.045, .070, .095], [.003, .008, .016], [.10, .22, .27]].map((v) => new T.Vector3(...v)); let setSky = () => {}, dayAgain = () => {}, setWater = () => {}, water0 = 0, sq0 = 1; const seen = { on: false, at: new T.Vector2(), tmp: new T.Vector2() }, aim = new T.Raycaster();
const pane = C.map((c, i) => {
const col = i % 7, row = Math.floor(i / 7), k = .46 + 1.75 * Math.pow(rnd(), .85), r = [rnd(), rnd(), rnd(), rnd()];
const x = (col - 3) * PW, y = BOTTOM + (13 - row) + .5;
return { i, col, row, k, r, home: [EYE.x + (x - EYE.x) * k, EYE.y + (y - EYE.y) * k, EYE.z - D * k, k], cur: null, hot: 0, want: 0, dim: 0, wantDim: 0 };
});
pane.forEach((p) => { const v = () => (rnd() - .5) * 2; p.odd = [v() * .13, v() * .09, v() * .9, v() * .30, v() * .44, v() * .035]; }); const lead = pane[9]; lead.k = .44; lead.home = [(lead.col - 3) * PW * .44, EYE.y + (BOTTOM + 13 - lead.row + .5 - EYE.y) * .44, -D * .44, .44];

/* Courses: one column for each year, standing on the water. Upright screens get three shorter shores, one behind the other */
const YR = [...new Set(C.map((c) => c[0]))], Z = 30; { const n = {}; pane.forEach((p) => { p.yr = YR.indexOf(C[p.i][0]); p.lv = n[p.yr] = (n[p.yr] ?? -1) + 1; }); }
const town = { g: null, set(as) { const half = Math.max(.43, .2 / as), up = as <= 1.05, rows = up ? 3 : 1, cols = Math.ceil(YR.length / rows), full = 2 * Z * half, wide = Math.min(full * as * .92, up ? 1e9 : 62), pitch = wide / cols, s = pitch / PW / 1.07, h = Math.min(up ? (.43 * full / rows - 1) / 5.2 : .062 * full, PW * s * 1.75), ey = (up ? .70 : .50) - 2.1 / Z / half, step = 5.2 * h + 1; this.g = { half, ey, s, h, rows, cols, pitch, as, x: (y) => (y % cols - (cols - 1) / 2) * pitch, y: (y) => (rows - 1 - Math.floor(y / cols)) * step }; } }; town.set(1.75); let tall = 1;
/* Where he can stand. The picture travels with him as he goes, and comes loose: every tile tilts, drifts and turns over */
const SPOT = { 0: [0, 0, 0], [-1]: [-12, 0, 4.6], 1: [12, 0, 4.6], 2: [0, 4.4, 3], [-2]: [0, -.2, 10] }, NUM = { [-1]: 0, 1: 1, 2: 2, [-2]: 3 }, rig = { x: 0, y: 0, z: 0, c: 1, n: 0 };
let loose = 0, sway = 0, way = -1, parked = 0, rest2 = 0, turnU = 0;
let shotNow = null; const vel = new T.Vector3();
const FORM = {
home: (p) => p.home,
story: (p) => { const a = -2.2 + p.i * .19, r = 2.6 + p.i * .055; return [6.6 + Math.cos(a) * r, 8.3 + Math.sin(a) * r * .82, -24 - Math.sin(p.i * .7) * 1.6, .62 + p.i * .0034]; },
courses: (p) => { const g = town.g; return [g.x(p.yr), g.y(p.yr) + (p.lv + .5) * g.h * 1.04 + .05, -Z, g.s]; },
search: (p) => [4.4 + (p.i % 7) * 1.5, 2.6 + Math.floor(p.i / 7) * .98, -24, .84],
research: (p) => { const R = [35, 23, 21, 8, 6, 5]; let n = p.i, r = 0; while (n >= R[r]) n -= R[r++]; return [-14 + n * .84, 15 - r * .62, -30, .48]; },
students: (p) => [3.6, 7.6, -15 - p.i * .16, 3.3]
};
const ORDERED = [...pane].sort((a, b) => C[a.i][4] - C[b.i][4] || a.i - b.i);
ORDERED.forEach((p, n) => { p.rank = n; });

let veiled = false, pf = 1, pl = 1; let style = 0, clock = 0, rate = 1; const DUR = [10, 8.1, 9.1, 6.4, 7.2, 4.1, 5.4, 4.3, 4.9, 4.4], PACE = [1, 1.55, 1.6, 1.25, 1.3, 1, 1.1, 1, 1, 1];
/* 1 walk to the one place, 2 rise from the water, 3 a flock, 4 turn like blinds, 5 light draws him */
const POSE = [null,
(p, s) => { const u = clamp((s - .3 - p.row * .3 - p.r[0] * .5) / 3.2), e = 1 - Math.pow(1 - u, 3); return [p.home[0], mix(-1.1 * p.k - .3, p.home[1], e), p.home[2], p.k, (p.r[2] - .5) * .5 * (1 - e), (p.r[3] - .5) * .9 * (1 - e)]; },
(p, s) => { const e = ease5((s - 3.4 - p.r[0] * 1.8) / 3.8), c = ease5(s / 5.2), a = p.r[1] * 6.283 + s * (.75 + p.r[2] * .35), r = 3.5 + p.r[3] * 8.5, z = mix(-96, -26, c), x = mix(30, 1, c) + Math.cos(a) * r, y = mix(13, 7.5, c) + Math.sin(a * 1.3 + p.r[0] * 6) * 4.2 * (.5 + p.r[2]); return [mix(x, p.home[0], e), mix(Math.max(1.2, y), p.home[1], e), mix(z + Math.sin(a) * r, p.home[2], e), mix(.85, p.k, e), Math.sin(s * 1.6 + p.r[0] * 9) * .8 * (1 - e), Math.cos(s * 1.2 + p.r[1] * 9) * 1.3 * (1 - e)]; },
(p, s) => { const u = clamp((s - 1 - p.col * .42 - p.row * .07) / 1.9), e = ease(u); return [...p.home, 0, (1 - e) * (Math.PI / 2 - .05) + Math.sin(u * Math.PI) * -.06 * u]; },
(p) => [...p.home, 0, 0],
(p, s) => { const u = clamp((s - .1 - p.row * .14 - p.r[0] * .55) / 1.5), e = 1 - Math.pow(1 - u, 3); return [p.home[0], p.home[1] + 11 * (1 - e) * p.k, p.home[2], p.k, (1 - e) * (p.r[2] - .5) * 2.4, (1 - e) * (p.r[3] - .5) * 1.6]; },
(p, s) => { const e = ease5((s - 1.3 - p.i * .017) / 2.3), a = p.i * .385 + s * 1.25, r = 5.4; return [mix(Math.sin(a) * r, p.home[0], e), mix(.9 + p.i * .125, p.home[1], e), mix(-26 + Math.cos(a) * r, p.home[2], e), mix(1.1, p.k, e), 0, (1 - e) * Math.atan2(Math.sin(a), Math.cos(a))]; },
(p, s) => { const n = (13 - p.row) * 7 + p.col, u = clamp((s - .5 - n * .027) / 1), e = ease(u), h = Math.sin(u * Math.PI); return [mix(p.r[0] * .12, p.home[0], e), mix(1.3 + (97 - n) * .016, p.home[1], e) + h * 1.6, mix(-13, p.home[2], e), mix(.72, p.k, e), -(1 - e) * 1.15, h * .5 + (1 - e) * .08 * (p.r[1] - .5)]; },
(p, s) => { const A = 1 - ease(s / 4.7), f = p.col * .62 + p.row * .3 - s * 3.1, z = Math.sin(f) * 2.6 * A; return [p.home[0] + Math.cos(f * .7) * .5 * A * p.k, p.home[1] + Math.cos(f) * 1.1 * A * p.k, p.home[2] + z * p.k, p.k, Math.cos(f) * .75 * A, Math.sin(f) * .7 * A]; },
(p, s) => { const u = clamp((s - .05 - p.r[0] * 1.9) / 2.2), e = 1 - Math.pow(1 - u, 4); return [mix(p.home[0] * .4 + (p.r[1] - .5) * 15, p.home[0], e), mix(EYE.y + 1 + (p.r[2] - .35) * 9, p.home[1], e), mix(6 + p.r[3] * 5, p.home[2], e), mix(.8, p.k, e), (1 - e) * (p.r[2] - .5) * 9, (1 - e) * (p.r[3] - .5) * 9]; }];
/* How one picture becomes the next: which pane goes first, and what it does on the way */
let turnKind = 0; const lateOf = (p, way) => turnKind === 1 ? (Math.abs(way) === 1 ? (way > 0 ? p.col / 6 : 1 - p.col / 6) : (way > 0 ? p.row / 13 : 1 - p.row / 13)) : turnKind === 2 ? Math.min(1, Math.hypot((p.col - 3) / 3.4, (p.row - 6.5) / 7.2)) : turnKind === 3 ? clamp((13 - p.row) / 13 * .85 + p.r[1] * .15) : p.r[1];
let liveSky = false, liveAt = 0; let kind = 0, first = true, flash = .97, swoopAt = 0;
let canvas, stage, gl, scene, cam, mir, mesh, glass, rAF = 0, ready = false, tab = 'home', changed = -99;
const bandU = { value: 0 }, nowU = { value: -9 }; let mode = 'film', t0 = 0, now = 0, off = new T.Vector3(), goal = new T.Vector3(), locked = false, lockAt = -99, onEvent = () => {}, idle = 0, hover = -1, still = false;
const REST = new T.Vector3(6.5, 1.8, 5);

const SKY = `
uniform sampler2D noise; uniform vec3 sun; uniform float time; uniform vec3 scene; uniform sampler2D range, forest, years; uniform float trail; uniform vec2 peak; uniform vec3 wipe, moon, hour, luna; uniform float veil, flipx;
float ns(vec2 p){ return texture2D(noise, p).r; }
float hs(vec2 p){ p = fract(p * vec2(127.31, 311.73)); p += dot(p, p + 37.17); return fract(p.x * p.y); }
float ridge(float az, float s, float o){ return ns(vec2(az * s + o, o * 3.1)) * .62 + ns(vec2(az * s * 2.7 + o, o * 1.7)) * .26 + ns(vec2(az * s * 7.1, o)) * .12; }
vec3 mist(vec3 d, float e, float mu){ float az = flipx * atan(d.x, -d.z), f = ns(vec2(az * .22 + time * .0011, d.y * .9)) - .5;
vec3 c = mix(vec3(.74,.78,.76), vec3(.36,.47,.50), smoothstep(-.02, .72, e + f * .20)); c = mix(c, vec3(.50,.58,.59), smoothstep(.006, -.006, d.y - .13 * ridge(az, .10, .31)) * .40 * smoothstep(-.01, .06, d.y));
c += vec3(1.,.88,.68) * (pow(mu, 8.) * .34 + pow(mu, 90.) * .42 + smoothstep(.9989, .9993, mu) * 1.5);
float open = wipe.z * exp(-(pow((az - wipe.x * flipx) / .15, 2.) + pow((d.y - wipe.y) / .19, 2.)));
float tr = texture2D(forest, vec2((az + 1.) / 1.6, clamp(d.y, .0015, .418) / .42)).r * step(-1., az) * step(az, .6) * step(-.02, d.y);
float bank = ns(vec2(az * .16 + time * .0030, d.y * .55 + .2)) * .65 + ns(vec2(az * .45 - time * .0042, d.y * 1.5)) * .35, fog = smoothstep(.30, .72, bank) * .75 + .75 * smoothstep(.075, .0, d.y); fog = clamp(fog * (1. - .9 * open), 0., .93);
float k = tr * (1. - fog) * (1. + open * .9); c = mix(c, mix(vec3(.075,.135,.135), vec3(.060,.145,.115), open), clamp(k, 0., .96));
c = mix(c, vec3(.82,.84,.81), smoothstep(.05, 0., d.y) * .45 * (1. - open)); c += vec3(.16,.13,.07) * open * (1. - k) * .8;
return c; }
vec3 storm(vec3 d, float e, float mu){ float az = flipx * atan(d.x, -d.z); vec2 q = d.xz / (d.y + .10); float a = ns(q * vec2(.045,.09) + time * .0009), b = ns(q * vec2(.13,.24) - time * .0012), n = a * .62 + b * .38;
vec3 cl = mix(vec3(.030,.042,.055), vec3(.20,.25,.29), smoothstep(.30, .72, n)); cl += vec3(.55,.30,.13) * pow(mu, 5.) * smoothstep(.42, .75, n) * .9;
float slit = smoothstep(.115, .02, e + (n - .5) * .09); vec3 g = mix(vec3(.13,.085,.06), vec3(1.7,.98,.46), smoothstep(.72, .99, mu)); vec3 c = mix(cl, g, slit);
float ray = ns(vec2(atan(d.x - sun.x * -d.z, d.y + .02) * .55, .2)); c += vec3(.95,.60,.30) * pow(mu, 9.) * smoothstep(.42, .8, ray) * .75; c += vec3(1.,.78,.5) * (pow(mu, 90.) * .9 + smoothstep(.9994, .9997, mu) * 9.) * smoothstep(.70, .42, n);
return mix(c, vec3(.045,.05,.055), smoothstep(.0016, -.0016, d.y - .006 - .022 * ridge(az, .24, .5))); }
vec3 peaks(vec3 d, float e, float mu){ float az = flipx * atan(d.x, -d.z); vec2 q = d.xz / (d.y + .16);
vec3 c = mix(vec3(.92,.60,.42), vec3(.36,.40,.46), smoothstep(0., .19, e)); c = mix(c, vec3(.085,.150,.225), smoothstep(.12, .50, e)); c = mix(c, vec3(.024,.050,.090), smoothstep(.45, 1., e));
float w = ns(q * vec2(.05,.16) + time * .0007) * .6 + ns(q * vec2(.12,.37) - time * .0009) * .4; c = mix(c, mix(vec3(.88,.60,.45), vec3(.17,.22,.29), smoothstep(.10, .5, e)), smoothstep(.54, .80, w) * smoothstep(.04, .2, e) * .38);
c += vec3(1.1,.72,.45) * (pow(mu, 7.) * .26 + pow(mu, 60.) * .6 + smoothstep(.9995, .9997, mu) * 16.);
float sh = mix(.34, 1., smoothstep(-.46, .06, az)); c *= mix(.62, 1., sh); float r = ridge(az, .10, .33); c = mix(c, vec3(.27,.30,.34), smoothstep(.002, -.002, d.y - .012 - .065 * r) * .6);
vec2 u = vec2((az + 1.) / 1.6, max(d.y, .0012) / .245); vec3 m = texture2D(range, u).rgb; float on = smoothstep(.94, .86, m.g) * step(.001, u.x) * step(u.x, .999) * step(-.02, d.y) * step(u.y, .998);
float li = smoothstep(.15, 1., m.r), hz = clamp(m.g, 0., 1.); vec3 rock = mix(vec3(.050,.073,.100), vec3(.40,.345,.315), li * li); rock = mix(rock, mix(vec3(.10,.14,.18), vec3(.72,.60,.50), li), m.b * .26);
rock = mix(rock, vec3(.22,.255,.30), hz * .62); rock = mix(rock, vec3(.15,.185,.225), smoothstep(.05, 0., d.y) * .7);
float g = exp(-pow((az - peak.x) / .017, 2.)) * peak.y; rock = rock * mix(sh, 1., g) + vec3(1.45,.84,.32) * g * (.10 + .55 * li + m.b * .5); c = mix(c, rock, on);
return c + vec3(1.2,.70,.28) * g * smoothstep(.24, 0., d.y) * (1. - on) * .28; }
vec3 night(vec3 d, float e, float mu){ float az = flipx * atan(d.x, -d.z), el = asin(clamp(d.y, -1., 1.)); vec3 c = mix(vec3(.040,.070,.115), vec3(.0065,.015,.034), smoothstep(0., .30, e)); c = mix(c, vec3(.002,.005,.014), smoothstep(.25, .9, e)); c += vec3(.10,.06,.035) * exp(-e * 26.) * .5;
float band = exp(-pow((el - .62 - az * .55) * 3.4, 2.)); float dust = ns(vec2(az * .5, el * .7)) * ns(vec2(az * 1.3 + .3, el * 1.9)); c += vec3(.05,.058,.085) * band * dust * 1.5;
for (int i = 0; i < 2; i++) { float s = i == 0 ? 62. : 128.; vec2 g = vec2(az, el) * s, id = floor(g), f = fract(g) - .5; float h = hs(id + float(i) * 17.); vec2 o = vec2(hs(id + 3.1), hs(id + 7.7)) * .6 - .3; float on = step(i == 0 ? .94 : .91 - band * .14, h); c += on * mix(vec3(.75,.86,1.), vec3(1.,.88,.7), hs(id + 1.3)) * smoothstep(i == 0 ? .10 : .13, 0., length(f - o)) * (i == 0 ? 2.6 : .85) * (.75 + .25 * sin(time * 1.6 + h * 90.)) * smoothstep(.015, .10, e) * (1. - .92 * smoothstep(-.20, -.32, az) * smoothstep(.62, .42, el)); }
vec2 yv = vec2((az + 1.) / 1.6, d.y / max(length(d.xz), .001) / .70); if (yv.x > .001 && yv.x < .999 && yv.y > .002 && yv.y < .998) { vec3 y = texture2D(years, yv).rgb; float lit = smoothstep(y.g, y.g + .035, trail), spark = exp(-pow((trail - y.g - .03) / .03, 2.)) * step(trail, 1.05); y.r = max(0., y.r - .012); c += mix(vec3(.86,.93,1.), vec3(1.,.84,.60), fract(y.g * 17.3)) * y.r * (3.0 * lit + 4. * spark) * (.86 + .14 * sin(time * 1.3 + y.g * 260.)); }
c += vec3(.55,.68,.90) * (pow(mu, 16.) * .055 + pow(mu, 180.) * .24); float m = smoothstep(.99955, .99966, mu); c = mix(c, vec3(2.3,2.3,2.15) * (.72 + .5 * ns(d.xy * 3.4)), m);
return mix(c, vec3(.0025,.005,.009), smoothstep(.0014, -.0014, d.y - .008 - .034 * ridge(az, .24, .5))); }
vec3 dawn(vec3 d);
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
float near5(vec3 d){ if (d.z > -.02) return 0.; vec2 q = (d.xy / -d.z - sun.xy / -sun.z) * .86; return 1. / sqrt(1. + dot(q, q)); }
vec3 one(float id, vec3 d){ float e = max(d.y, 0.), mu = near5(d); if (id < .5) return dawn(d); if (id < 1.5) return mist(d, e, mu); if (id < 2.5) return storm(d, e, mu); if (id < 3.5) return peaks(d, e, mu); if (id < 4.5) return night(d, e, mu); return day(d, e, mu); }
vec3 sky(vec3 d){ vec3 c = one(scene.y, d); return scene.z < .999 ? mix(one(scene.x, d), c, scene.z) : c; }
vec3 dawn(vec3 d){
float e = max(d.y, 0.), mu = near5(d);
vec3 c = mix(vec3(.98,.60,.33), vec3(.42,.58,.66), smoothstep(0., .24, e));
c = mix(c, vec3(.055,.17,.29), smoothstep(.10, .72, e));
vec2 q = d.xz / (d.y + .14);
float w = ns(q * vec2(.035,.11) + time * .0006) * .6 + ns(q * vec2(.09,.31) - time * .0009) * .4;
float cl = smoothstep(.50, .74, w) * smoothstep(.02, .22, e) * (1. - .5 * smoothstep(.6, 1., e));
c = mix(c, vec3(1.05,.88,.74), cl * .5);
c += vec3(1.,.66,.36) * (pow(mu, 6.) * .30 + pow(mu, 50.) * .7) + vec3(1.,.88,.7) * pow(mu, 900.) * 5. + vec3(1.,.95,.86) * smoothstep(.99965, .9998, mu) * 26.;
float az = atan(d.x, -d.z), h = .012 + .034 * ns(vec2(az * .16, .37)) + .010 * ns(vec2(az * .8, .7));
float h2 = .004 + .026 * ns(vec2(az * .27 + .4, .12));
c = mix(c, c * .72 + vec3(.05,.08,.11), smoothstep(.0016, -.0016, d.y - h) * .75);
c = mix(c, c * .66 + vec3(.05,.07,.09), smoothstep(.0014, -.0014, d.y - h2) * .8);
return c; }`;

const setup = () => {
const phone = Math.min(innerWidth, innerHeight) < 600;
gl = new T.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance' });
gl.setPixelRatio(1); gl.autoClear = false;
scene = new T.Scene(); cam = new T.PerspectiveCamera(45, 1, .05, 600); mir = new T.PerspectiveCamera(45, 1, .05, 600); cam.matrixAutoUpdate = mir.matrixAutoUpdate = true;

const S = 256, f = new Float32Array(S * S);
[[8, .4], [16, .27], [32, .17], [64, .1], [128, .06]].forEach(([c, a]) => { const g = Float32Array.from({ length: c * c }, rnd), k = c / S;
for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) { const fx = x * k, fy = y * k, ix = fx | 0, iy = fy | 0, u = ease(fx - ix), v = ease(fy - iy), jx = (ix + 1) % c, jy = (iy + 1) % c; f[y * S + x] += a * mix(mix(g[iy * c + ix], g[iy * c + jx], u), mix(g[jy * c + ix], g[jy * c + jx], u), v); } });
const px = new Uint8Array(S * S * 4); f.forEach((v, i) => { px[i * 4] = px[i * 4 + 1] = px[i * 4 + 2] = clamp((v - .5) * 1.9 + .5) * 255; px[i * 4 + 3] = 255; });
const noise = new T.DataTexture(px, S, S); noise.wrapS = noise.wrapT = T.RepeatWrapping; noise.magFilter = T.LinearFilter; noise.minFilter = T.LinearMipmapLinearFilter; noise.generateMipmaps = true; noise.needsUpdate = true;
const portrait = new T.TextureLoader().load('portrait.jpg', () => { dirty = true; }); portrait.minFilter = T.LinearMipmapLinearFilter; portrait.anisotropy = 8; portrait.colorSpace = T.NoColorSpace;

/* Etched lettering, one cell a course */
const A = document.createElement('canvas'), q = phone ? .62 : 1, cw = 400 * q, ch = 250 * q; A.width = cw * 10; A.height = ch * 10;
const x = A.getContext('2d'), letters = new T.CanvasTexture(A); letters.anisotropy = 16; letters.colorSpace = T.NoColorSpace;
const etch = () => { x.fillStyle = '#000'; x.fillRect(0, 0, A.width, A.height); x.fillStyle = '#fff'; x.textBaseline = 'alphabetic';
C.forEach(([y, s, no, title], i) => { x.save(); x.translate((i % 10) * cw, Math.floor(i / 10) * ch); x.scale(q, q);
x.font = '500 20px Mona, sans-serif'; x.fillText((s === 's' ? 'Spring ' : 'Fall ') + y, 22, 40); x.textAlign = 'right'; x.fillText(no, 378, 40); x.textAlign = 'left';
x.font = '500 27px Mona, sans-serif'; const L = []; let l = ''; title.split(' ').forEach((w) => { if (x.measureText(l + ' ' + w).width > 340 && l) { L.push(l); l = w; } else l = l ? l + ' ' + w : w; }); L.push(l);
L.forEach((v, n) => x.fillText(v, 22, 226 - (L.length - 1 - n) * 33)); x.restore(); }); letters.needsUpdate = true; };
etch(); if (document.fonts) document.fonts.load('500 27px Mona').then(etch).catch(() => {});

const range = new T.TextureLoader().load('range.jpg'); range.anisotropy = 4; range.generateMipmaps = false; range.minFilter = T.LinearFilter; range.colorSpace = T.NoColorSpace;
const forest = new T.TextureLoader().load('forest.jpg'); forest.anisotropy = 4; forest.generateMipmaps = false; forest.minFilter = T.LinearFilter; forest.colorSpace = T.NoColorSpace;
const years = new T.TextureLoader().load('years.png'); years.generateMipmaps = false; years.minFilter = T.LinearFilter; years.colorSpace = T.NoColorSpace;
const shared = { noise: { value: noise }, sun: { value: new T.Vector3(phone ? .19 : .335, phone ? .42 : .30, -1).normalize() }, time: { value: 0 }, scene: { value: new T.Vector3(0, 0, 1) }, deep: { value: new T.Vector3(.10, .20, .24) }, range: { value: range }, peak: { value: new T.Vector2() }, forest: { value: forest }, years: { value: years }, trail: { value: 0 }, wipe: { value: new T.Vector3(-.25, .1, 0) }, moon: { value: new T.Vector3(.3, -.3, -1).normalize() }, hour: { value: new T.Vector3(1, 0, 0) }, luna: { value: new T.Vector3(3.14, 1, 0) }, veil: { value: 0 }, flipx: { value: 1 } }; /* Every sky has its own light. Eclipse: streamers, hot edge, horizon, darkness, him in the dark, [reach, threads, flames, stars], fog */
const GLOW = [[1.5,.92,.40], [1.02,1.16,1.0], [1.75,.72,.22], [1.42,.88,.70], [.78,1.0,1.55]], LIGHT = [
[[1.32,.92,.62], [1.6,1.2,.80], [.62,.25,.13], [.013,.013,.014], [.060,.058,.055], [1,1,.8,1], 0],
[[.74,.94,.84], [1.15,1.32,1.18], [.17,.23,.19], [.075,.105,.092], [.085,.115,.105], [1.5,.15,0,0], 1],
[[1.55,.55,.14], [2.1,1.0,.36], [1.05,.27,.04], [.022,.011,.008], [.085,.045,.028], [1.3,1,3.2,.4], 0],
[[1.05,.90,.92], [1.45,1.35,1.36], [.70,.27,.26], [.030,.040,.066], [.055,.060,.075], [.85,1,.6,1.2], 0],
[[.40,.62,1.15], [.90,1.14,1.65], [.34,.07,.03], [.42,.085,.030], [.95,.27,.10], [.50,1,0,2], 0]];
const SUN = shared.sun.value.clone(), gold = TINT[2].map((v) => new T.Vector3(...v)), blue = TINT[4].map((v) => new T.Vector3(...v)), tmp = new T.Vector3(); let day0 = null, live = null, told = false, phase = null, ink = false;
/* Where the sun and moon really are for San Diego, good to about half a degree */
const RAD = Math.PI / 180, LAT = 32.7757 * RAD, LON = -117.0719, wrap = (a) => ((a % 360) + 360) % 360;
const arc = (lam, bet, d) => { const l = lam * RAD, b = bet * RAD, e = 23.4393 * RAD, dec = Math.asin(Math.sin(b) * Math.cos(e) + Math.cos(b) * Math.sin(e) * Math.sin(l)), ra = Math.atan2(Math.sin(l) * Math.cos(e) - Math.tan(b) * Math.sin(e), Math.cos(l)) / RAD, h = wrap(280.46061837 + 360.98564736629 * d + LON - ra), H0 = Math.acos((Math.sin(-.833 * RAD) - Math.sin(LAT) * Math.sin(dec)) / (Math.cos(LAT) * Math.cos(dec))) / RAD, H = h > 180 ? h - 360 : h; return Math.abs(H) < H0 ? Math.PI * (H + H0) / (2 * H0) : Math.PI + Math.PI * wrap(H - H0) / (360 - 2 * H0); };
const heavens = (ms) => { const d = ms / 864e5 + 2440587.5 - 2451545, g = (357.529 + .98560028 * d) * RAD, ls = 280.459 + .98564736 * d + 1.915 * Math.sin(g) + .020 * Math.sin(2 * g), L = 218.316 + 13.176396 * d, M = (134.963 + 13.064993 * d) * RAD, F = (93.272 + 13.229350 * d) * RAD, D2 = 2 * (297.850 + 12.190749 * d) * RAD, lm = L + 6.289 * Math.sin(M) + 1.274 * Math.sin(D2 - M) + .658 * Math.sin(D2) - .186 * Math.sin(g), bm = 5.128 * Math.sin(F); return { sun: arc(ls, 0, d), moon: arc(lm, bm, d), age: wrap(lm - ls) * RAD }; };
const edge = (ms) => { const up = Math.sin(heavens(ms).sun) > 0; let t = ms; for (let n = 0; n < 200 && Math.sin(heavens(t).sun) > 0 === up; n++) t -= 6e5; return t; };
const dome = new T.Mesh(new T.SphereGeometry(420, 24, 16), new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, uniforms: shared, vertexShader: 'varying vec3 p; void main(){ p = (modelMatrix * vec4(position,1.)).xyz - cameraPosition; gl_Position = projectionMatrix * viewMatrix * modelMatrix * vec4(position,1.); }', fragmentShader: 'varying vec3 p;' + SKY + 'void main(){ gl_FragColor = vec4(sky(normalize(p)), 1.); }' }));
dome.renderOrder = -10; dome.frustumCulled = false; scene.add(dome);

const glowU = { value: new T.Vector3(1.5, .92, .40) }; const g = new T.BoxGeometry(1, 1, 1); const inst = (n, s) => { const a = new T.InstancedBufferAttribute(new Float32Array(N * s), s); a.setUsage(T.DynamicDrawUsage); g.setAttribute(n, a); return a; };
const aId = inst('aId', 1), aHot = inst('aHot', 2);
glass = new T.ShaderMaterial({ transparent: true, depthWrite: false, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor, blendEquation: T.AddEquation,
uniforms: { other: { value: null }, band: bandU, nowId: nowU, ...shared, portrait: { value: portrait }, letters: { value: letters }, ink: { value: 1 }, etch: { value: 1 }, lit: { value: 0 }, body: { value: 1 }, dusk: { value: 0 }, draw: { value: -1 }, gt: { value: -1 }, gk: { value: 0 }, glow: glowU, noct: { value: 0 }, hue: { value: TINT[4].map((v) => new T.Vector3(...v)) } },
vertexShader: `attribute float aId; attribute vec2 aHot; varying vec3 wP, wN, lN; varying vec2 vU, hot; varying float id;
void main(){ mat4 m = modelMatrix * instanceMatrix; vec4 w = m * vec4(position,1.); wP = w.xyz; lN = normal; wN = normalize(mat3(m) * normal); vU = uv; id = aId; hot = aHot; gl_Position = projectionMatrix * viewMatrix * w; }`,
fragmentShader: `varying vec3 wP, wN, lN; varying vec2 vU, hot; varying float id; uniform float band, nowId; uniform sampler2D portrait, letters, other; uniform float ink, etch, lit, body, dusk, draw, noct, gt; uniform int gk; uniform vec3 hue[5], glow;` + SKY + `
void main(){ vec2 eg = min(vU, 1. - vU) * vec2(1.6, 1.); float edge = 1. - smoothstep(.045, .10, min(eg.x, eg.y)), hx = max(hot.x * mix(1., .05 + .95 * edge, band), abs(id - nowId) < .5 ? edge : 0.); if (wP.y < 0.) discard; vec3 V = wP - cameraPosition; float dist = length(V); V /= dist; vec3 n = normalize(wN); if (dot(n, V) > 0.) n = -n;
float f = .035 + .965 * pow(1. - abs(dot(n, V)), 5.); vec3 rd = reflect(V, n); rd.y = abs(rd.y); vec3 refl = sky(rd), back = sky(normalize(vec3(V.x, abs(V.y) + .02 * smoothstep(.05, 0., abs(V.y)), V.z)));
vec3 col; float a, inky = 0.; float face = step(.5, abs(lN.z));
if (face > .5) {
float i = floor(id + .5); float back2 = abs(id - i); vec2 uv = vU; if (back2 > .12) { if (id < i) uv = 1. - uv; } else if (lN.z < 0.) uv.x = 1. - uv.x;
vec2 cell = vec2(mod(i, 7.), 13. - floor(i / 7.)), P = (cell + uv) / vec2(7., 14.);
vec3 pic = back2 > .12 ? texture2D(other, P).rgb : texture2D(portrait, P).rgb; float tone = pic.r, dk = pow(1. - tone, .68); dk = mix(dk, smoothstep(.10, .74, dk), .75);
float L = P.y * 168., wd = fwidth(L), th = dk * .98, d = abs(fract(L) - .5) * 2.;
float line = clamp((th - d) / max(wd * 2., .06) + .5, 0., 1.) * smoothstep(.03, .09, th);
float inkA = mix(max(line, dk * dk * .42), dk * .86, clamp(wd * 1.5 - .25, 0., .75)) * ink * smoothstep(.02, .1, dk);
float sw = P.y + P.x * .12 - draw, beam = draw < -.5 ? 0. : exp(-sw * sw * 900.); vec3 body3 = pic; float rimM = body3.g * (1. - smoothstep(.02, .17, body3.b)), calmE = smoothstep(.17, .62, body3.b), nite = clamp((noct * 1.35 - (P.x * .75 + (1. - P.y) * .25)) / .35, 0., 1.); inkA = mix(max(inkA, rimM * .55 * ink), inkA * calmE, nite); inkA *= smoothstep(-.012, .012, sw);
vec2 lc = vec2(mod(i, 10.), floor(i / 10.)); float t = texture2D(letters, vec2((lc.x + uv.x) / 10., 1. - (lc.y + 1. - uv.y) / 10.)).r * etch;
float frost = .13 + .10 * texture2D(noise, uv * vec2(.5, .35) + id * .13).r + .34 * hx + lit * .40; frost *= body;
vec2 e = min(uv, 1. - uv) * vec2(1.6, 1.); float rim = 1. - smoothstep(.0, .018 + fwidth(uv.y) * 1.4, min(e.x, e.y));
vec3 milk = mix(back, vec3(1.0,.955,.88), .55 + .3 * lit) * (1.0 + .55 * lit + .5 * hx);
vec3 tint = vec3(.62,.84,.82);
col = milk * frost + refl * f * 1.1 + tint * back * .06 * body; a = clamp(frost + f * .7 + .11 * body, 0., 1.);
col = mix(col, vec3(.30,.62,.60) * back, rim * .55); a = mix(a, .85, rim * .55);
col = mix(col, vec3(1.28,.70,.24), hx * lit * .82); a = mix(a, 1., hx * lit * .82);
float nt = noct <= 0. ? 0. : clamp((noct * 1.35 - (P.x * .75 + (1. - P.y) * .25)) / .35, 0., 1.); nt = nt * nt * (3. - 2. * nt); if (nt > .001) { float m = body3.g, lum = (pow(tone, .85) * .95 + .10) * m, t2 = lum * .96;
float l2 = clamp((t2 - d) / max(wd * 2., .06) + .5, 0., 1.) * smoothstep(.03, .09, t2); l2 = mix(max(l2, lum * lum * .30), lum * .80, clamp(wd * 1.5 - .25, 0., .75)); l2 = max(l2, rimM * .46) * ink * smoothstep(-.012, .012, sw);
vec3 moon = mix(hue[0], hue[1], smoothstep(.12, .85, P.x)) * (.85 + .35 * lit), g = mix(hue[2], hue[3], P.x * .7 + .3 * uv.y) + refl * f * 1.2;
g = mix(g, vec3(.46,.20,.035), hx * .85); moon = mix(moon, vec3(1.75,1.12,.46), hx); g = mix(g, hue[4], rim * .5); float ga = mix(.42, .90, lit); ga = max(ga, rim * .7);
float nk = clamp(max(l2, t * .75), 0., 1.); g = mix(g, moon, nk); col = mix(col, g * mix(ga, 1., nk), nt); a = mix(a, mix(ga, 1., nk), nt); }
if (gt >= 0. && gt < 6.) { if (gk == 2) { float hh = fract(sin(i * 12.9898) * 43758.5), at = P.x * .8 + (1. - P.y) * .62 + (hh - .5) * .07, f = gt / 1.7 * 1.85 - .22, z = (at - f) / (at > f ? .055 : .17); float bd = exp(-z * z); col += glow * 1.35 * bd * 1.25; a = clamp(a + bd, 0., 1.); col += glow * .7 * pow(bd, 6.) * 2.2; }
else if (gk == 3) { vec2 cc = (cell + .5) / vec2(7., 14.) - vec2(.62,.58); float hh = fract(sin(i * 78.233) * 43758.5), ti = .12 + 1.45 * clamp(length(cc * vec2(1., 1.5)) * .95 + (hh - .5) * .42, 0., 1.), on = smoothstep(ti, ti + .06, gt), fl = on * exp(-(gt - ti) * 2.6), wait = mix(.34, 1., max(on, smoothstep(1.9, 2.2, gt))); col = col * wait + glow * 1.45 * fl * (.75 + .5 * (1. - length(uv - .5))); a = clamp(a + fl * .8, 0., 1.); } }
col += vec3(1.7,1.05,.45) * beam; a = clamp(a + beam, 0., 1.);
float du = dusk * (1. - hx); col = mix(col, vec3(.10,.25,.28), du); a = mix(a, 1., du); a = mix(a, 1., hx * dusk * 1.6); col = mix(col, vec3(1.25,1.16,1.02), hx * dusk * 1.6);
float k = clamp(max(inkA, t * .9), 0., 1.); inky = k; vec3 inkc = mix(vec3(.012,.026,.034), vec3(.42,.13,.012), hx * lit * .8); col = mix(col, inkc, k); a = mix(a, 1., k * .97);
} else { float s = pow(max(dot(refract(V, n, .8), sun), 0.), 3.); col = mix(vec3(.05,.24,.23), vec3(.45,.85,.80), .35 + .6 * lN.y * .5) * (.55 + .5 * back) + vec3(1.,.8,.55) * s * 1.6; a = .94; }
float hz = 1. - exp(-dist * .0042); col = mix(col, back * a, hz * .5 * (1. - .7 * lit) * (1. - .9 * inky));
float o = 1. - .82 * hot.y; gl_FragColor = vec4(col * o, a * o); }` });
const getPic = (u, ok, no) => new T.TextureLoader().load(u, ok, undefined, no), dress = (x) => { x.minFilter = T.LinearMipmapLinearFilter; x.anisotropy = 8; x.colorSpace = T.NoColorSpace; return x; }, sidePic = []; glass.uniforms.other.value = portrait;
api.side = () => Promise.resolve(); const sideOff = (n, src) => new Promise((ok, no) => getPic(src, (x) => { const old = sidePic[n]; sidePic[n] = dress(x); if (NUM[way] === n) glass.uniforms.other.value = x; old.dispose(); ok(); }, no));
mesh = new T.InstancedMesh(g, glass, N); mesh.frustumCulled = false; mesh.instanceMatrix.setUsage(T.DynamicDrawUsage); mesh.boundingSphere = new T.Sphere(new T.Vector3(), 1e4); mesh.renderOrder = 5; scene.add(mesh); const twin = new T.InstancedMesh(g, glass, N); twin.frustumCulled = false; twin.instanceMatrix.setUsage(T.DynamicDrawUsage); twin.renderOrder = 5; twin.visible = false; scene.add(twin); let whole = 0, drift = 0;

/* The pond: a height field that obeys the wave equation. Waves add, cross, bend round the finger and die out */
const pondPx = new T.Vector2(1, 1), pondU = { value: null }, pondExt = new T.Vector2(1, 1), levelU = { value: .5 }, levelZ = { value: .5 }, lookU = { value: 0 }; setWater = (n) => { lookU.value = n; };
const finger = { u: 0, v: 0, on: 0, push: 0, last: -9, px: 0, py: 0, seen: false }; let pondA = null, pondB = null, debt = 0, beat = 0, sweep = -9;
const toPond = (x, y) => { const wh = 1 - levelU.value; return [(x + .08) / 1.16, (y - levelU.value) / (wh * 1.12)]; };
const touch = (e, tap) => { if (tab !== 'home' || mode === 'film' || calm.matches) return; const [u, v] = toPond(e.clientX / innerWidth, e.clientY / innerHeight); if (v < .03) { finger.on = 0; finger.seen = false; return; } const dx = (u - finger.u) * pondExt.x, dy = (v - finger.v) * pondExt.y, move = finger.seen ? Math.hypot(dx, dy) : 0; finger.u = u; finger.v = v; finger.seen = true; finger.on = 1; finger.last = now; finger.push = Math.min(1, finger.push + move * 13 + (tap ? 1.2 : 0)); };
addEventListener('pointermove', (e) => touch(e, false), { passive: true }); addEventListener('pointerdown', (e) => touch(e, true), { passive: true }); addEventListener('pointerup', (e) => { if (e.pointerType !== 'mouse') finger.on = 0; }, { passive: true }); document.addEventListener('pointerleave', () => { finger.on = 0; });
const HF = { type: T.HalfFloatType }, full = new T.WebGLRenderTarget(4, 4, { ...HF, samples: 4 }), ref = new T.WebGLRenderTarget(4, 4, { ...HF, samples: phone ? 0 : 2 }), b1 = new T.WebGLRenderTarget(4, 4, { ...HF, depthBuffer: false }), b2 = b1.clone();
const water = new T.Mesh(new T.PlaneGeometry(1600, 1600).rotateX(-Math.PI / 2), new T.ShaderMaterial({ uniforms: { ...shared, ref: { value: ref.texture }, pond: pondU, pondPx: { value: pondPx }, level: levelU, look: lookU, res: { value: new T.Vector2() } }, vertexShader: 'varying vec3 w; void main(){ w = position + vec3(cameraPosition.x, 0., cameraPosition.z); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }',
fragmentShader: 'varying vec3 w; uniform sampler2D ref; uniform vec2 res, pondPx; uniform sampler2D pond; uniform vec3 deep; uniform float level, look;' + SKY + `
void main(){ vec3 V = w - cameraPosition; float d = length(V); V /= d; float dep = clamp(-V.y * 3.2, 0., 1.); vec2 p = vec2(w.x / max(-V.z * d, .2), log(d) * 1.15);
float n1 = ns(p * vec2(.32,.80) + vec2(time * .004, time * .007)) - .5, n2 = ns(p * vec2(.85,2.5) - vec2(time * .006, -time * .012)) - .5, n3 = ns(p * vec2(1.9,6.2) + vec2(-time * .009, time * .021)) - .5;
vec2 n = vec2(n1 * .85 + n2 * .55 + n3 * .40, n2 * .55 + n3 * .75) * vec2(.030,.022) * mix(.30, 1.5, dep); float shine = 0., shade = 0.;
if (look < .5) { vec2 q = w.xz; vec2 o = vec2(ns(q * vec2(.05,.16) + time * .004), ns(q * vec2(.06,.13) - time * .005 + .4)) - .5; o += (vec2(ns(q * .43 + time * .013), ns(q * .39 - time * .011)) - .5) * .4; n = o * vec2(.012,.045) * (.35 + 1. / (1. + d * .05)); }

if (look > 1.5 && look < 2.5) n *= .55; if (look > 2.5) n *= .30;
{ vec2 sc = gl_FragCoord.xy / res; vec2 g = vec2((sc.x + .08) / 1.16, ((1. - level) - sc.y) / ((1. - level) * 1.12)); float fd = smoothstep(.0, .10, g.y); vec2 e = pondPx * 1.5;
float hx = texture2D(pond, g + vec2(e.x, 0.)).r - texture2D(pond, g - vec2(e.x, 0.)).r, hy = texture2D(pond, g + vec2(0., e.y)).r - texture2D(pond, g - vec2(0., e.y)).r; vec2 sl = vec2(hx, hy) * 3.4; sl = sl / (1. + length(sl) * .85) * fd; n += sl * vec2(.042,.052); float li = dot(sl, vec2(.62,-.78)); shine += pow(clamp(li * 1.15, 0., 1.), 1.4) * .95; shade = clamp(-li * .62, 0., .50); }
vec2 uv = gl_FragCoord.xy / res; uv.y = 1. - uv.y; vec2 at = clamp(uv + n, .001, .999); vec3 r = texture2D(ref, at).rgb * .5 + texture2D(ref, clamp(at + vec2(0., .0016 + .0030 * dep), .001, .999)).rgb * .25 + texture2D(ref, clamp(at - vec2(0., .0016 + .0030 * dep), .001, .999)).rgb * .25;
float f = .06 + .94 * pow(1. - abs(V.y), 4.); vec3 c = mix(deep, r * vec3(.90,.94,.97), clamp(f + .16, 0., 1.));
vec3 h = sky(normalize(vec3(V.x, .004, V.z))); c = mix(c, h, 1. - exp(-d * .0042)); c = c * (1. - shade) + (h * .9 + .05) * shine * .55; gl_FragColor = vec4(c, 1.); }` }));
water.frustumCulled = false; water.renderOrder = 1; scene.add(water);

const flat = new T.Scene(), ortho = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1), tri = new T.Mesh(new T.PlaneGeometry(2, 2)); tri.frustumCulled = false; flat.add(tri);
const VS = 'varying vec2 v; void main(){ v = uv; gl_Position = vec4(position.xy, 0., 1.); }', pass = (fragmentShader, uniforms) => new T.ShaderMaterial({ vertexShader: VS, fragmentShader, uniforms, depthTest: false, depthWrite: false });
const mPond = pass(`varying vec2 v; uniform sampler2D s; uniform vec2 px, ext; uniform vec4 fin, src; uniform float row;
void main(){ vec2 c = texture2D(s, v).rg; float h = c.r, q = c.g, N = texture2D(s, v + vec2(0., px.y)).r, S = texture2D(s, v - vec2(0., px.y)).r, E = texture2D(s, v + vec2(px.x, 0.)).r, W = texture2D(s, v - vec2(px.x, 0.)).r;
q += .36 * (N + S + E + W - 4. * h); q *= .9982;
q += src.z * exp(-dot((v - src.xy) * ext, (v - src.xy) * ext) / (src.w * src.w));
q += row * exp(-pow((v.y - .10) * ext.y / .030, 2.)) * (.8 + .2 * sin(v.x * 23.));
vec2 d = (v - fin.xy) * ext; float r2 = dot(d, d); q -= fin.w * exp(-r2 / (.030 * .030));
h += q; float m = fin.z * smoothstep(.046, .030, sqrt(r2)); h *= 1. - .85 * m; q *= 1. - .85 * m;
vec2 b = min(v, 1. - v) * ext; float k = smoothstep(0., .11, min(b.x, b.y)); q *= mix(.86, 1., k); h *= mix(.955, .9994, k); gl_FragColor = vec4(clamp(h, -4., 4.), clamp(q, -2., 2.), 0., 1.); }`, { s: { value: null }, px: { value: pondPx }, ext: { value: pondExt }, fin: { value: new T.Vector4() }, src: { value: new T.Vector4(.5, .15, 0, .02) }, row: { value: 0 } });
const mStill = pass('void main(){ gl_FragColor = vec4(0.); }', {});
const digPond = () => { const wh = (1 - base().ey) / 2; pondExt.set(1.16 * W / H, wh * 1.12 * 3.6); const cell = Math.max(.0044, pondExt.x / 460), nx = Math.max(64, Math.round(pondExt.x / cell)), ny = Math.max(48, Math.round(pondExt.y / cell)); [pondA, pondB].forEach((r) => r && r.dispose()); const o2 = { ...HF, depthBuffer: false, minFilter: T.LinearFilter, magFilter: T.LinearFilter }; pondA = new T.WebGLRenderTarget(nx, ny, o2); pondB = new T.WebGLRenderTarget(nx, ny, o2); pondPx.set(1 / nx, 1 / ny); run(mStill, pondA); run(mStill, pondB); pondU.value = pondA.texture; };
const flow = (dt) => { if (calm.matches || !pondA) return; if (now - finger.last > 5) finger.on = 0; debt = Math.min(debt + dt * 60, 4); const u = mPond.uniforms, f = api.frame(), at = toPond((f.left + f.width / 2) / W, (f.bottom + 4 + Math.max(52, f.unit * 1.05) + 40) / H);
while (debt >= 1) { debt--; beat += 1 / 60; u.s.value = pondA.texture; u.src.value.set(at[0], Math.max(.06, at[1]), water0 === 3 && locked && tab === 'home' ? Math.sin(beat * 6.283 * 1.15) * .115 : 0, .020); u.fin.value.set(finger.u, finger.v, finger.on * (finger.push < .25 ? 1 : .35), finger.push * .30); finger.push *= .80; const a = now - lockAt; u.row.value = locked && a > .3 && a < .5 && sweep !== lockAt ? (flash > .5 ? .05 : .018) : 0; if (a >= .5) sweep = lockAt; run(mPond, pondB); [pondA, pondB] = [pondB, pondA]; } pondU.value = pondA.texture; };
const mHot = pass('varying vec2 v; uniform sampler2D s; void main(){ vec3 c = min(texture2D(s, v).rgb, 14.); gl_FragColor = vec4(c * smoothstep(1.3, 3., max(c.r, c.g)), 1.); }', { s: { value: full.texture } });
const mBlur = pass('varying vec2 v; uniform sampler2D s; uniform vec2 d; void main(){ vec3 c = texture2D(s, v).rgb * .227; c += (texture2D(s, v + d * 1.385).rgb + texture2D(s, v - d * 1.385).rgb) * .316; c += (texture2D(s, v + d * 3.231).rgb + texture2D(s, v - d * 3.231).rgb) * .0703; gl_FragColor = vec4(c, 1.); }', { s: { value: null }, d: { value: new T.Vector2() } });
const mOut = pass(`varying vec2 v; uniform sampler2D s, b; uniform float t, white, fade, asp, bt, hz, fog; uniform vec3 cA, cB, cH, cD, cI, glow; uniform vec4 K; uniform int bk; uniform vec2 su; uniform vec4 box; uniform sampler2D noise;
vec3 film(vec3 x){ return clamp((x * (2.51 * x + .03)) / (x * (2.43 * x + .59) + .14), 0., 1.); }
float h(vec2 p){ p = fract(p * vec2(443.897, 441.423)); p += dot(p, p.yx + 19.19); return fract((p.x + p.y) * p.x); }
/* The corona: long soft streamers, fine threads, a hot thin edge and a few rose flames */
vec3 crown(vec2 p, float s){ vec2 c2 = (box.xy + box.zw) * .5, hf = (box.zw - box.xy) * .5, q = (abs(p - c2) - hf) * vec2(asp, 1.); float o = length(max(q, 0.)) + min(max(q.x, q.y), 0.); if (o < -s) return vec3(0.); float skin = smoothstep(-s, 0., o);
vec2 u = normalize((p - c2) * vec2(asp, 1.)); float tw = o * .10, cs = cos(tw), sn = sin(tw); u = vec2(u.x * cs - u.y * sn, u.x * sn + u.y * cs); float fl = bt * .011;
float big = texture2D(noise, u * .16 + fl).r, mid = texture2D(noise, u * .55 - fl).r, thr = texture2D(noise, u * 1.9 + vec2(fl, -fl) + o * .22).r, fin = texture2D(noise, u * 4.3 - o * .35).r, n = big * .60 + mid * .28 + thr * .12, len = mix(.022, .21, pow(smoothstep(.36, .72, n), 1.9)) * K.x; o = max(o, 0.);
float soft = exp(-o / len) * mix(.85, .62 + .34 * smoothstep(.28, .74, thr) + .22 * smoothstep(.35, .75, fin), min(K.y, 1.)), hot = exp(-o * 62.), edge = exp(-o * 380.), rose = smoothstep(.60, .74, texture2D(noise, u * .82 + .31).r) * exp(-o * 120.) * (1. - exp(-o * 700.));
return skin * (cA * soft * .62 + cB * hot * .75 + mix(cB, vec3(1.7), .45) * edge * 1.7 + vec3(2.0,.30,.16) * rose * 1.1 * K.z + cA * fog * (exp(-o * 5.) * .30 + exp(-o * 2.2) * .12 * smoothstep(.36, .70, big))); }
void main(){ vec2 c = v - .5; vec3 a = texture2D(s, v).rgb + texture2D(b, v).rgb * vec3(.5,.42,.34); a *= 1. - .32 * smoothstep(.3, .95, length(c * vec2(min(asp, 1.7) * .62, 1.)));
if (bt >= 0. && bk == 1) { vec2 d = (v - su) * vec2(asp, 1.); float l = length(d), an = atan(d.y, d.x), e = smoothstep(0., .75, bt) * (1. - smoothstep(1.1, 4.0, bt)), sp = bt * .035;
float ry = texture2D(noise, vec2(cos(an), sin(an)) * .19 + sp).r * .55 + texture2D(noise, vec2(cos(an), sin(an)) * .52 - sp).r * .45; ry = pow(smoothstep(.36, .74, ry), 1.6); float reach = smoothstep(0., 1.3, bt) * 2.6; ry *= smoothstep(reach, reach * .35, l);
a = a * (1. - .30 * e) + glow * e * (ry * .85 * exp(-l * .75) + exp(-l * 4.6) * 1.9 + exp(-l * 1.6) * .16); }
if (bt >= 0. && bk == 4) { vec2 gem = vec2(box.z - .004, box.w - .055), dm = (v - gem) * vec2(asp, 1.); float dl = length(dm), R = 2.5 * smoothstep(0., 1., clamp((bt - 2.72) / 1.75, 0., 1.)), veil = bt < 2.72 ? 1. : smoothstep(R - .62, R, dl), dk = smoothstep(0., 1.05, bt) * veil, live = smoothstep(.35, 2.2, bt) * (1. - smoothstep(2.9, 4.0, bt));
vec2 ins = min(v - box.xy, box.zw - v); float inside = step(0., min(ins.x, ins.y)), sea = smoothstep(hz + .003, hz - .003, v.y); { float bright = K.w > 1.5 ? 2.4 : .9; vec3 dim = min(a, vec3(bright)); float g = dot(dim, vec3(.3,.5,.2)); a = mix(a, mix(dim, vec3(g), .55) * mix(cD, cI, inside), dk); }
a += cH * dk * exp(-abs(v.y - hz) * mix(11., 20., sea)) * .34 * (1. - inside) * (.7 + .6 * texture2D(noise, vec2(v.x * .21, .4)).r);
{ vec2 g = v * vec2(asp, 1.) * 64., id = floor(g), f = fract(g) - .5; float k = h(id * .0173 + .11); a += vec3(.80,.88,1.) * step(.962, k) * smoothstep(.085, 0., length(f - vec2(h(id * .031) - .5, h(id * .047) - .5) * .6)) * dk * smoothstep(.7, 1.5, bt) * (.7 + 1.5 * fract(k * 971.)) * min(K.w, 1.) * (1. - sea) * (1. - inside) * smoothstep(hz + .02, hz + .16, v.y); }
a += crown(v, .003) * live * mix(1., .10, sea);
if (v.y < hz) { float dp = hz - v.y; vec2 wob = (vec2(texture2D(noise, vec2(v.x * .7, dp * 5.5 + t * .03)).r, texture2D(noise, vec2(v.x * .5 + .3, dp * 7. - t * .04)).r) - .5) * vec2(.022, .055) * (.25 + dp * 3.); a += crown(vec2(v.x, hz + dp) + wob, .012) * live * .38 * exp(-dp * 1.5); }
float dp = smoothstep(2.18, 2.72, bt) * (1. - smoothstep(2.80, 4.3, bt)); dp *= dp;
{ float al = (box.w - v.y), on = exp(-abs(v.x - box.z) * asp * 420.) * step(0., al), bd = pow(texture2D(noise, vec2(.37, v.y * 5.3)).r, 3.); a += cB * 1.4 * on * smoothstep(.45, .9, bd * 2.2) * smoothstep(1.95, 2.3, bt) * (1. - smoothstep(2.5, 2.75, bt)) * exp(-al * 9.) * 3.; }
a += mix(cB, vec3(1.7), .55) * 1.1 * dp * (exp(-dl * 40.) * 8. + exp(-dl * 11.) * .75 + exp(-dl * 3.4) * .07 + exp(-abs(dm.y) * 260.) * exp(-abs(dm.x) * 2.6) * 1.7 + exp(-abs(dm.x) * 300.) * exp(-abs(dm.y) * 6.) * 1.1);
a += cA * exp(-pow((dl - R + .3) / .10, 2.)) * smoothstep(2.72, 2.95, bt) * (1. - smoothstep(3.1, 3.7, bt)) * .05; }
if (bt >= 0. && bk > 4) { bool wet = v.y < hz; vec2 p = wet ? vec2(v.x + (texture2D(noise, vec2(v.x * .7, (hz - v.y) * 5.5 + t * .03)).r - .5) * .03, 2. * hz - v.y) : v; float mir = wet ? .42 * exp(-(hz - v.y) * 1.8) : 1.; vec2 ed = min(v - box.xy, box.zw - v); float ins = step(0., min(ed.x, ed.y)), beh = 1. - .92 * ins, e = smoothstep(0., .9, bt) * (1. - smoothstep(2.9, 4.4, bt)); vec2 mid = (box.xy + box.zw) * .5;
if (bk == 5) { a = mix(a, min(a, vec3(1.3)) * vec3(.13,.21,.33), e * .9); vec3 c = vec3(0.); for (int n = 0; n < 3; n++) { float f = float(n), x = p.x * asp, w = texture2D(noise, vec2(x * .11 + f * .31 + bt * .012, f * .2 + bt * .010)).r, y0 = hz + .12 + f * .13 + (w - .5) * 1.0, d = p.y - y0, r = smoothstep(.28, .74, texture2D(noise, vec2(x * .85 + w * 1.3 + f * .4, bt * .02 + f * .1)).r); c += mix(vec3(.10,1.45,.72), vec3(.80,.30,1.55), clamp(d * 2.4 + f * .12, 0., 1.)) * smoothstep(0., .03, d) * exp(-max(d, 0.) * (4.6 - f)) * (.22 + r); } a += c * e * mir * beh * 1.15; }
if (bk == 6) { float R = min(.67, .45 * asp), on = 1. - smoothstep(3.1, 4.9, bt); vec2 d = (p - vec2(.5, hz - .02)) * vec2(asp, 1.); if (asp < 1.05) d.y *= R / (box.w - hz + .03); a *= 1. - .30 * smoothstep(0., .8, bt) * on; float l = length(d), an = 1. - atan(max(d.y, 0.), d.x) / 3.14159, sweep = smoothstep(an - .02, an + .14, bt / 1.7 * 1.15), q = (R + .05 - l) / (asp < 1.05 ? .07 : .12), m2 = smoothstep(0., .14, q) * smoothstep(1., .86, q); vec3 sp = vec3(exp(-pow((q - .14) / .27, 2.)) + .42 * exp(-pow((q - .98) / .15, 2.)), exp(-pow((q - .45) / .24, 2.)), exp(-pow((q - .79) / .25, 2.))); float al = m2 * sweep * on * mir * beh * (d.y > 0. ? 1. : 0.) * smoothstep(0., .16, p.y - hz); a = mix(a, a * .16 + sp * 1.05, al * .92); a += glow * .10 * smoothstep(R, R - .3, l) * sweep * on * mir * beh; float hd = (1. - clamp(bt / 1.7 * 1.15, 0., 1.)) * 3.14159; vec2 hp = vec2(cos(hd), sin(hd)) * R; a += vec3(1.7) * exp(-length(d - hp) * 26.) * (1. - smoothstep(1.3, 1.7, bt)) * smoothstep(0., .2, bt) * mir * beh; }
if (bk == 7) { a = mix(a, min(a, vec3(1.2)) * vec3(.20,.23,.30), e * .86); bool up = asp < 1.05; vec2 A = vec2(asp, 1.), en = up ? vec2(mid.x, box.w) : vec2(box.z, mix(box.y, box.w, .55)), ex = up ? vec2(mid.x, box.y) : vec2(box.x, mix(box.y, box.w, .55)), so = up ? vec2(1.1, 1.05) : vec2(1.02, .86), s1 = (en - so) * A, w = (v - so) * A; float len = length(s1), al = dot(w, s1) / len, off = length(w - s1 / len * al), go = smoothstep(0., .7, bt) * len; a += vec3(1.7,1.65,1.5) * (exp(-off * 230.) * 1.3 + exp(-off * 34.) * .20) * step(0., al) * step(al, go) * step(al, len) * e; vec2 thr = (v - en) * A, th = (ex - en) * A; float tl = dot(thr, th) / dot(th, th), to = length(thr - th * clamp(tl, 0., 1.)); a += vec3(1.5) * exp(-to * 95.) * ins * smoothstep(tl - .1, tl + .1, (bt - .6) * 2.6) * e * .7;
vec2 d = (v - ex) * A; float r = length(d), ang = up ? atan(d.x, -d.y) : atan(-d.y, -d.x), q = (ang + (up ? .62 : .16)) / (up ? 1.24 : .62), reach = smoothstep(.85, 2.1, bt) * 2.2, m2 = smoothstep(-.03, .10, q) * smoothstep(1.03, .90, q) * step(r, reach) * (up ? step(d.y, 0.) : step(d.x, 0.)); vec3 sp = vec3(exp(-pow((q - .12) / .26, 2.)) + .4 * exp(-pow((q - 1.) / .16, 2.)), exp(-pow((q - .46) / .23, 2.)), exp(-pow((q - .82) / .26, 2.))); a += sp * m2 * e * (.30 + 1.0 * exp(-r * 2.2)) * (.8 + .4 * texture2D(noise, vec2(ang * 1.4, r * .10 - bt * .03)).r); }
if (bk == 8) { a = mix(a, min(a, vec3(1.3)) * vec3(.15,.20,.32), e * .84); for (int n = 0; n < 14; n++) { float f = float(n), r1 = h(vec2(f * .173 + .11, .37)), r2 = h(vec2(f * .291 + .07, .71)), at = .30 + f * .155, u = (bt - at) / .62; if (u < 0. || u > 3.) continue; vec2 to = mix(box.xy, box.zw, vec2(.12 + .76 * r1, .15 + .75 * r2)), fr = to + vec2((r2 - .5 > 0. ? 1. : -1.) * (.35 + .4 * r1), .55 + .35 * r2), dir = (to - fr) * vec2(asp, 1.); float L2 = length(dir); vec2 w = (v - fr) * vec2(asp, 1.); float al = dot(w, dir) / L2, off = length(w - dir / L2 * al), hd = min(u, 1.) * L2, back = hd - al, tail = step(0., back) * exp(-back * 7.) * exp(-off * (260. + 120. * r1)) * step(0., al); vec3 tint = mix(vec3(1.7,1.75,1.8), glow * 1.3, r1 * .7); float fl = u < 1. ? 1. : exp(-(u - 1.) * 3.4); a += tint * (tail * 1.6 + exp(-length(v * vec2(asp, 1.) - (fr * vec2(asp, 1.) + dir / L2 * hd)) * (u < 1. ? 120. : 24. + 16. * u)) * (u < 1. ? 2.4 : 1.1)) * fl; } }
if (bk == 9) { a = mix(a, min(a, vec3(1.2)) * vec3(.24,.22,.34), e * .84); vec3 c = vec3(0.); for (int n = 0; n < 4; n++) { float f = float(n), z = 5.5 + f * 2.6, sp2 = .16 - f * .022; vec2 g = vec2(p.x * asp + sin(bt * .5 + f * 2.) * .012, p.y - hz - bt * sp2) * z + f * 7.3, id = floor(g), k = fract(g) - .5; float r = h(id * .0173 + f * .13), r2 = h(id * .031 + .4); vec2 o = k - (vec2(r2, fract(r * 31.7)) - .5) * .55; float lit2 = step(.63, r), sz = .085 + .05 * r2, bodyL = smoothstep(sz, sz * .72, max(abs(o.x) * (1.25 - o.y * 1.6), abs(o.y) * .82)), y = (id.y + .5 - f * 7.3) / z + bt * sp2; float seen = smoothstep(-.02, .05, y) * smoothstep(bt * sp2 + .02, bt * sp2 - .05, y - .0) ; c += lit2 * seen * (mix(vec3(1.9,.72,.16), vec3(2.2,1.45,.55), smoothstep(.10, -.10, o.y)) * bodyL * 1.25 + vec3(1.3,.52,.14) * exp(-length(o) * 7.5) * .42) * (1. - f * .13); } a += c * e * mir * beh; a += vec3(1.2,.52,.16) * exp(-abs(v.y - hz) * 16.) * .30 * e * beh; }
if (bk == 10) { vec2 d = (v - mid) * vec2(asp, 1.); float R = .5 * length((box.zw - box.xy) * vec2(asp, 1.)) + .025, l = length(d), an = abs(atan(d.x, d.y)) / 3.14159, u = clamp(bt / 1.5, 0., 1.), dr = smoothstep(an - .015, an + .015, u * u * (3. - 2. * u) * 1.02), gone = smoothstep(1.55, 3.3, bt), R2 = R + gone * gone * 2.2, live = 1. - smoothstep(1.9, 3.3, bt), o = abs(l - R2), sh = texture2D(noise, vec2(an * 2.3 * sign(d.x) + .3, l * .5 - bt * .06)).r, dim2 = smoothstep(0., .8, bt) * (1. - smoothstep(1.6, 2.6, bt)); a *= 1. - .42 * dim2; vec3 gd = vec3(1.9,1.18,.42); a += gd * dr * live * (exp(-o * 330.) * 2.1 + exp(-o * 42.) * .42 + exp(-o * 9.) * .16 * smoothstep(.3, .7, sh)) * (1. - .55 * ins); float hu = u * u * (3. - 2. * u) * 3.14159; for (int n = 0; n < 2; n++) { vec2 q = vec2(sin(hu) * (n == 0 ? 1. : -1.), cos(hu)) * R; float s = length(d - q); a += vec3(2.,1.7,1.2) * (exp(-s * 60.) * 2.2 + exp(-s * 14.) * .3) * (1. - smoothstep(1.45, 1.8, bt)); } a += vec3(2.,1.6,1.) * exp(-pow((bt - 1.52) / .13, 2.)) * exp(-length(d - vec2(0., -R)) * 9.) * 1.6; } }
a = film(a * (.80 + white * 1.6) * fade); a = mix(a, mix(vec3(1.), glow / max(glow.r, max(glow.g, glow.b)), .16), clamp(white, 0., 1.)); a = pow(a, vec3(1. / 2.2)); a += (h(v * 913. + fract(t)) - .5) * .026; gl_FragColor = vec4(a, 1.); }`, { s: { value: full.texture }, b: { value: b1.texture }, t: { value: 0 }, white: { value: 0 }, fade: { value: 1 }, asp: { value: 1 }, bt: { value: -1 }, hz: levelZ, fog: { value: 0 }, cA: { value: new T.Vector3() }, cB: { value: new T.Vector3() }, cH: { value: new T.Vector3() }, cD: { value: new T.Vector3() }, cI: { value: new T.Vector3() }, K: { value: new T.Vector4() }, glow: glowU, bk: { value: 0 }, su: { value: new T.Vector2() }, box: { value: new T.Vector4() }, noise: { value: noise } });
const run = (m, to) => { tri.material = m; gl.setRenderTarget(to); gl.render(flat, ortho); };

dayAgain = () => { live = null; };
setSky = (n) => { const v = shared.scene.value; if (n === v.y) return; v.set(v.z > .5 ? v.y : v.x, n, 0); };
let scale = Math.min(devicePixelRatio || 1, phone ? 1.6 : 1.5), slow = 0, W = 1, H = 1, dirty = true;
const size = () => { W = stage.clientWidth; H = stage.clientHeight; const w = Math.round(W * scale), h = Math.round(H * scale); gl.setSize(w, h, false); full.setSize(w, h); ref.setSize(Math.round(w * (phone ? .5 : .75)), Math.round(h * (phone ? .5 : .75))); b1.setSize(w >> 2, h >> 2); b2.setSize(w >> 2, h >> 2); water.material.uniforms.res.value.set(w, h); mOut.uniforms.asp.value = W / H; digPond(); };

/* The camera never tilts: like a view camera, it shifts the lens instead */
/* Half open: the fold is the water's edge. fold is null, { y } for a laptop pose or { x: [cuts] } for a book pose, in page pixels */
const corner = (v, b, up) => v.set((1 - 12 / W - b.ex) * b.half * W / H, mix(-.1, (1 - 12 / H + b.ey) * b.half, clamp(up)), -1).normalize(); const even = (half) => { const f = .2154 / (half * W / H), T = Math.min(Math.max(f * W * .9, H < 520 ? 285 : 320), W * (1 - f) - 42); return { f, T, g: (1 - f - T / W) / 3 }; }; let leftU = false; const bandNow = () => { bandU.value = fold ? 1 : 0; }; let fold = null; const bent = () => { const as = W / H, tall = .571, w = 3.5 * PW / D; if (fold.y) { const h = 1 - 2 * fold.y / H, side = W / fold.y > 1.3, half = Math.max(tall / (.93 - h), w / as / (side ? .5 : .86)); return { half, ex: side ? Math.min(.56, .93 - w / half / as) : 0, ey: -h }; }
const c = [0, ...fold.x, W], n = c.length > 3 ? 1 : c.length - 2, a = c[n], b = c[n + 1], half = Math.max(.447, w / as / ((b - a) / W * .88)); return { half, ex: (a + b) / W - 1, ey: Math.min(.62, .93 - tall / half < -.62 ? .62 : tall / half - .87) }; };
const shot = shotNow = { x: 0, y: .5, z: 0, yaw: 0, half: .42, ex: 0, ey: .74 }, base = () => { if (fold) return bent(); const as = W / H, wide = as > 1.05, half = Math.max(.36, .235 / as), big = Math.max(.374, .513 / as); const mid = (BOTTOM + 7 - EYE.y) / D, f = api.fit(), keep = Math.max(half, .27 / Math.max(.3, 1 - (((H < 700 ? 332 : 380) + 54) * f.s + 60 / f.s) / H)); return wide ? { half: big, ex: (1 - 2 * even(big).g - even(big).f) * (leftU ? -1 : 1), ey: mid / big - .20 } : api.raised ? (() => { const cap = 64, ph = H * (1 - api.raised) - 10 - cap, half = H / (ph / 14) / 2 / D; return { half, ex: 0, ey: (BOTTOM - EYE.y) / D / half - 1 + 2 * (10 + ph) / H }; })() : { half: keep, ex: 0, ey: (mid + 7 / D) / keep - 1 + 68 * f.s / H }; };
const TABCAM = { story: [.15, .5], courses: [0, .6], search: [0, .62], research: [0, .5], students: [0, .55] };
const lens = (c, ey, sq = 1) => { const as = W / H, h = shot.half, n = .05; c.projectionMatrix.makePerspective(n * h * as * (-1 - shot.ex), n * h * as * (1 - shot.ex), n * h * sq * (1 + ey), n * h * sq * (-1 + ey), n, 600); c.projectionMatrixInverse.copy(c.projectionMatrix).invert(); };
const o = new T.Object3D(), order = [...pane], U0 = glass.uniforms;
const S0 = new T.Vector3(lead.home[0] - .16, lead.home[1] - .02, lead.home[2] + .62), S1 = new T.Vector3(lead.home[0] + .5, lead.home[1] + .1, lead.home[2] + 1.15), S2 = new T.Vector3(-7.5, 3.4, 4);
const path = new T.CatmullRomCurve3([S0, S1, S2, new T.Vector3(-1.5, 3.9, 8.6), new T.Vector3(3.6, 3, 5.2), EYE.clone()], false, 'centripetal'), WALK = 5;

const update = (t, dt) => {
const b = base(), jump = calm.matches || still, since = t - changed; if (mode === 'film' && !style) t0 -= dt * (pf - 1); if (locked && flash > .5 && t - lockAt < 7) lockAt -= dt * (pl - 1);
if (tab === 'home') {
if (mode === 'film' && style) {
clock += dt * rate * pf; const d = Math.pow(1 - clamp(clock / (DUR[style] - .8)), 2) * (style === 4 ? .5 : 1); shot.x = -2.2 * d; shot.y = EYE.y + .5 * d; shot.z = 4 * d; shot.yaw = 0; for (const n of ['half', 'ex', 'ey']) shot[n] = b[n];
if (clock > DUR[style]) { mode = 'seek'; off.set(0, 0, 0); goal.set(0, 0, 0); }
} else if (mode === 'film') {
const v = clamp((t - t0) / WALK), u = ease(Math.pow(v, .78)); path.getPointAt(clamp(u), o.position); const w = ease5((v + .04) / .86);
shot.x = o.position.x; shot.y = o.position.y; shot.z = o.position.z; shot.half = mix(.40, b.half, w); shot.ex = mix(b.ex ? .95 * Math.sign(b.ex) : 0, b.ex, w); shot.ey = mix(b.ex ? 0 : -.4, b.ey, w); shot.yaw = mix(0, Math.atan2(shot.x, D * 1.1 + shot.z) * .8, w);
if (v > .9 && Math.hypot(shot.x - EYE.x, shot.y - EYE.y, shot.z - EYE.z) < .055) { mode = 'seek'; off.set(shot.x - EYE.x, shot.y - EYE.y, shot.z - EYE.z); goal.set(0, 0, 0); }
} else {
if (mode === 'swoop') { const u = t - swoopAt; parked = [-1, 2, 1, -2][Math.floor(u / 4.6)] || 0; if (parked) { goal.set(...SPOT[parked]); if (locked) { locked = false; onEvent('unlocked'); } } else { goal.set(0, 0, 0); mode = 'seek'; } }
if (parked && mode !== 'swoop') { goal.set(...SPOT[parked]); idle = 0; }
if (mode === 'free' && !parked) { idle += dt; if (idle > (first ? 1 : 2.5)) { goal.set(0, 0, 0); mode = 'seek'; } }
const sp = jump ? 99 : mode === 'seek' ? (first ? 2.6 : 3) : mode === 'swoop' ? 2.1 : parked ? 3 : 5; if (!jump && !first && (parked || mode === 'seek' || mode === 'swoop')) { const W0 = 3.9, n = Math.max(1, Math.ceil(dt / .02)), h = dt / n; for (let i = 0; i < n; i++) for (const q of ['x', 'y', 'z']) { vel[q] += (W0 * W0 * (goal[q] - off[q]) - 2 * W0 * vel[q]) * h; off[q] += vel[q] * h; } } else { vel.set(0, 0, 0); off.lerp(goal, 1 - Math.exp(-dt * sp)); }
const e = off.length(); if (!locked && e < .06) { locked = true; lockAt = t; mode = 'locked'; flash = first ? .97 : .22; const born = first; first = false; off.set(0, 0, 0); goal.set(0, 0, 0); onEvent('locked', born); } if (locked && goal.length() > .9) { locked = false; if (mode === 'locked') mode = 'free'; idle = 0; onEvent('unlocked'); }
const k = jump ? 1 : 1 - Math.exp(-dt * 6); shot.x = EYE.x + off.x; shot.y = EYE.y + off.y; shot.z = EYE.z + off.z; for (const n of ['half', 'ex', 'ey']) shot[n] = mix(shot[n], b[n], k); shot.yaw = mix(shot.yaw, Math.atan2(shot.x, D * 1.1 + shot.z) * .8, locked || parked || e < .05 ? 1 - Math.exp(-dt * 12) : k); if (locked && Math.abs(shot.yaw) < .0004) shot.yaw = 0;
}
} else { const k = jump ? 1 : 1 - Math.exp(-dt * 2.4); town.set(W / H); const c = tab === 'courses' ? [0, town.g.ey] : TABCAM[tab]; shot.x = mix(shot.x, 0, k); shot.y = mix(shot.y, 2.1, k); shot.z = mix(shot.z, 0, k); shot.yaw = mix(shot.yaw, 0, k); shot.half = mix(shot.half, Math.max(.43, .2 / (W / H)), k); shot.ex = mix(shot.ex, c[0], k); shot.ey = mix(shot.ey, c[1], k); }

const sc = shared.scene.value; if (sc.z < 1) sc.z = jump ? 1 : Math.min(1, sc.z + dt / 1.6); const N5 = sc.y === 5; let al = 1, dusk5 = 0;
/* One whole day: the sun takes its half circle over the portrait, then the moon takes the same path */
if (N5) { const real = api.date || Date.now(); if (live === null) { live = liveSky; told = false; day0 = live ? edge(real) - 6e5 : (() => { let t = real; if (Math.sin(heavens(t).sun) <= 0) t = edge(t) - 36e5; return edge(t) - 9e5; })(); liveAt = 0; }
let ms; if (calm.matches) ms = real; else if (live) { liveAt += dt; const u = clamp(liveAt / 9); ms = mix(day0, real, 1 - Math.pow(1 - ease(u), 1.6)); if (u >= 1 && !told) { told = true; onEvent('now', real, .5 - .5 * Math.cos(heavens(real).age)); } } else ms = day0 += dt * 144e4 * (.50 + .95 * Math.min(1, Math.abs(shared.hour.value.x)));
const hv = heavens(ms), th = hv.sun, as = W / H, Lf = b.half * as * (1 + b.ex) - .042, Rt = b.half * as * (1 - b.ex) - .042, cx = (Rt - Lf) / 2, rx = (Rt + Lf) / 2, ry = Math.min(.66, b.half * (1 + b.ey) - .050); al = Math.sin(th); dusk5 = ease((-al - .02) / .32); const rising = Math.cos(th) > 0; shared.hour.value.set(al, dusk5, rising ? .15 * (1 - ease((al - .75) / .25)) : 0); tmp.set(cx - rx * Math.cos(th), ry * al, -1).normalize(); shared.sun.value.lerp(tmp, jump ? 1 : 1 - Math.exp(-dt * (sc.z < 1 ? 5 : 14))).normalize(); shared.moon.value.set(cx - rx * Math.cos(hv.moon), ry * Math.sin(hv.moon), -1).normalize(); if (fold || W / H <= 1.05) corner(shared.moon.value, b, Math.sin(hv.moon) * 3 + .2); { const tx = rx * Math.sin(hv.moon), ty = ry * Math.cos(hv.moon), tl = Math.hypot(tx, ty); shared.luna.value.set(hv.age, tx / tl, ty / tl); const px = (cx - rx * Math.cos(hv.moon)) / (b.half * as) + b.ex, my = ry * Math.sin(hv.moon) / b.half - b.ey, bx = api.words || [9, 9, 9, 9], over = clamp((Math.min(px - bx[0], bx[2] - px) + .06) / .07) * clamp((Math.min(my - bx[3], bx[1] - my) + .09) / .09); shared.veil.value = mix(shared.veil.value, over, jump ? 1 : 1 - Math.exp(-dt * 2)); } ink = al > (rising ? .17 : .29); const ph = al < -.13 ? 'night' : al > (rising ? .045 : .29) ? 'day' : 'gold'; if (ph !== phase) { phase = ph; onEvent('hour', ph); } }
else { phase = null; live = null; const as = W / H; tmp.copy(SUN); if (sc.y === 4 && (fold || as <= 1.05)) corner(tmp, b, 1); else if (!fold && as > 1.05) tmp.set(leftU ? (1 - even(b.half).g - b.ex) * b.half * as : Math.min(.335, (1 - even(b.half).g - b.ex) * b.half * as), .30, -1).normalize(); if (turnU && !fold) { const q = parked && api.sunAt[NUM[parked]], c = Math.cos(shot.yaw), n = Math.sin(shot.yaw), x = q ? (q[0] * 7 - 3.5) * PW : tmp.x, y = q ? BOTTOM + q[1] * 14 - EYE.y : tmp.y, z = q ? -D : tmp.z; tmp.set(x * c + z * n, y, -x * n + z * c).normalize(); } shared.sun.value.lerp(tmp, jump ? 1 : 1 - Math.exp(-dt * 3)).normalize(); }
if (N5) tmp.copy(DEEP[2]).lerp(DEEP[5], ease((al - .1) / .4)).lerp(DEEP[4], dusk5); else tmp.copy(DEEP[sc.y]); shared.deep.value.lerp(tmp, jump ? 1 : 1 - Math.exp(-dt * 3));
const lamp = N5 ? !ink : !!TINT[sc.y], nv = glass.uniforms.noct; nv.value = jump ? +lamp : N5 ? clamp(nv.value + (lamp ? 1 : -1) * dt / 2.2) : mix(nv.value, lamp ? 1 : 0, 1 - Math.exp(-dt * 3)); if (!lamp && nv.value < .002) nv.value = 0;
if (lamp) glass.uniforms.hue.value.forEach((v, n) => { if (N5) tmp.copy(gold[n]).lerp(blue[n], dusk5); else tmp.set(...TINT[sc.y][n]); v.lerp(tmp, jump || nv.value < .05 ? 1 : 1 - Math.exp(-dt * 3)); });
if (sc.y === 1) { const v = shared.wipe.value; let ax = -.22 + Math.sin(t * .21) * .42, ay = .10 + Math.sin(t * .33) * .05, st = .75; if (seen.on) { aim.setFromCamera(seen.at, cam); const d = aim.ray.direction; ax = Math.atan2(d.x, -d.z); ay = Math.abs(d.y); st = 1; } const k = jump ? 1 : 1 - Math.exp(-dt * (seen.on ? 5 : 1.2)); v.x = mix(v.x, ax, k); v.y = mix(v.y, ay, k); v.z = mix(v.z, st, jump ? 1 : 1 - Math.exp(-dt * 2)); }
levelU.value = (1 + shot.ey) / 2; levelZ.value = 1 - levelU.value;
shared.trail.value = N5 ? clamp((-al - .10) / .5) * 1.12 : sc.y !== 4 ? 0 : jump ? 2 : sc.z < .5 ? 0 : Math.min(2, shared.trail.value + dt / 7);
const pk = shared.peak.value, yr = hover >= 0 && sc.y === 3 ? PEAK[C[hover][0]] : null; if (yr != null) pk.x = pk.y < .04 ? yr : mix(pk.x, yr, 1 - Math.exp(-dt * 9)); pk.y = mix(pk.y, yr != null ? 1 : 0, jump ? 1 : 1 - Math.exp(-dt * 6));
const posed = tab === 'home' && mode === 'film' && style ? POSE[style] : null, err = posed ? 0 : tab === 'home' && (mode === 'film' || first) ? clamp(Math.hypot(shot.x - EYE.x, shot.y - EYE.y, shot.z - EYE.z) / 9) : 0, F = FORM[tab];
turnU = mode === 'film' || first || tab !== 'home' ? 0 : 1; if (turnU) { const x = shot.x, y = shot.y - EYE.y, z = shot.z - EYE.z, sx = clamp(Math.abs(x) / 12), sy = y > .3 ? clamp(y / 4.4) : clamp((z - Math.abs(x) * .383) / 10); sway = clamp(Math.max(sx, sy) - Math.min(sx, sy) * .9); if (sway > .02) { const v = sx >= sy ? Math.sign(x) : y > .3 ? 2 : -2; if (v !== way) { way = v; U0.other.value = sidePic[NUM[v]]; } }
rig.x = x; rig.y = y; rig.z = z; rig.c = Math.cos(shot.yaw); rig.n = Math.sin(shot.yaw); loose = ease(sway * 1.15); } else sway = loose = 0;
if (api.onlean) { const lx = turnU ? clamp(shot.x / 12, -1, 1) : 0, ly = turnU && Math.abs(way) === 2 ? sway * way / 2 : 0, k = lx.toFixed(3) + ' ' + ly.toFixed(3); if (k !== api.said) { api.said = k; api.onlean(lx, ly); } }
{ const s = SPOT[parked], there = turnU && parked && Math.hypot(shot.x - EYE.x - s[0], shot.y - EYE.y - s[1], shot.z - EYE.z - s[2]) < .12; if (there && rest2 !== parked) { rest2 = parked; onEvent('side', parked); } if (rest2 && !there && (sway < .93 || parked !== rest2)) { rest2 = 0; onEvent('side', 0); } }
for (const p of pane) {
if (posed) { p.pose = posed(p, clock); p.cur = p.pose.slice(0, 4); p.hot = p.dim = 0; continue; } p.pose = null;
const q = F(tab === 'research' ? { ...p, i: p.rank } : p); if (!p.cur) p.cur = [...q];
const go = jump ? 1 : clamp((since - p.r[0] * .5) * 1.6) * (1 - Math.exp(-dt * 4.2)); for (let n = 0; n < 4; n++) p.cur[n] = tab === 'home' && since > 4 ? q[n] : mix(p.cur[n], q[n], go);
p.hot = mix(p.hot, Math.max(p.want, p.i === hover ? 1 : hover >= 0 && tab === 'home' && C[p.i][0] === C[hover][0] ? .34 : 0), jump ? 1 : 1 - Math.exp(-dt * 7)); p.dim = mix(p.dim, p.wantDim, jump ? 1 : 1 - Math.exp(-dt * 5));
}
drift = mix(drift, water0 === 2 && !jump ? 1 : 0, 1 - Math.exp(-dt * 1.6));
whole = tab !== 'home' || water0 === 0 ? mix(whole, 0, jump ? 1 : 1 - Math.exp(-dt * 4)) : jump ? 1 : mix(whole, locked ? 1 : clamp(1 - Math.hypot(shot.x - EYE.x, shot.y - EYE.y, shot.z - EYE.z) / 2.2) * (posed ? 0 : 1), 1 - Math.exp(-dt * 4));
tall = mix(tall, tab === 'courses' ? town.g.h / town.g.s : 1, jump ? 1 : 1 - Math.exp(-dt * 3)); order.sort((a, b) => a.cur[2] - b.cur[2]);
order.forEach((p, n) => { const c = p.cur, z = tab === 'search' ? p.hot * 7 : tab === 'courses' ? p.hot * .08 : 0, bob = jump ? 0 : Math.sin(t * .35 + p.r[1] * 6.3) * .05 * err;
o.position.set(c[0] - (tab === 'search' ? p.hot * 1.1 : 0), c[1] + bob, c[2] + z); if (p.pose) o.rotation.set(p.pose[4], p.pose[5], 0); else o.rotation.set((p.r[2] - .5) * .5 * err, (p.r[3] - .5) * 1.5 * err, 0); p.side = 0;
if (turnU && !p.pose) { const k = c[3], q = p.odd, flat = Math.abs(way) === 1, u = clamp(sway * 1.75 - lateOf(p, way) * .75), blow = turnKind === 4 ? Math.sin(Math.PI * clamp(sway * 1.05)) : 0, wave = jump ? 0 : loose, a = Math.PI * (turnKind === 5 ? 3 : 1) * ease(u) * Math.sign(way), dx = o.position.x - EYE.x + (q[0] * loose + (p.col - 3) * .75 * blow + q[3] * blow * 2.4) * k, dz = o.position.z - EYE.z + (q[2] * loose + q[4] * blow * 6) * k; p.side = u > .5 ? (flat ? .25 : -.25) : 0;
o.position.set(EYE.x + rig.x + dx * rig.c + dz * rig.n, o.position.y + rig.y + (q[1] * loose + (p.row - 6.5) * .5 * blow + Math.sin(t * .7 + p.r[0] * 6.3) * wave * .035) * k, EYE.z + rig.z - dx * rig.n + dz * rig.c); o.rotation.order = 'YXZ';
o.rotation.set((q[3] + Math.sin(t * .5 + p.r[2] * 6.3) * wave * .05) * loose - (flat ? 0 : a), shot.yaw + (flat ? a : 0) + (q[4] + Math.sin(t * .4 + p.r[3] * 6.3) * wave * .08) * loose, q[5] * loose); } else o.rotation.order = 'XYZ'; o.scale.set(PW * c[3] * .985, c[3] * .976 * tall, .05 * Math.sqrt(c[3])); o.updateMatrix(); mesh.setMatrixAt(n, o.matrix);
if (whole > .001) { const f = 1 / c[3], v = whole; o.position.set(mix(o.position.x, EYE.x + (c[0] - EYE.x) * f, v), mix(o.position.y, EYE.y + (c[1] - EYE.y) * f, v), mix(o.position.z, EYE.z + (c[2] - EYE.z) * f, v)); const q = mix(c[3], 1, v); o.scale.set(PW * q * .985, q * .976, .05);
if (drift > .001) { const br = drift * (.10 + .90 * (.5 - .5 * Math.cos(t * .42))), sw = t * .30 + p.r[1] * 6.283; o.position.x += br * ((p.r[0] - .5) * 3.4 + (p.col - 3) * .42 + Math.sin(sw) * .5); o.position.y += br * (p.r[2] * 1.5 + (13 - p.row) * .16 + Math.cos(sw * 1.2) * .3); o.position.z += (p.r[3] - .5) * .6 * br; o.rotation.set(0, 0, br * (p.r[3] - .5) * .75); } o.updateMatrix(); } twin.setMatrixAt(n, o.matrix); aId.array[n] = p.i + (p.side || 0); aHot.array[n * 2] = p.hot; aHot.array[n * 2 + 1] = p.dim; });
twin.instanceMatrix.needsUpdate = mesh.instanceMatrix.needsUpdate = aId.needsUpdate = aHot.needsUpdate = true;

const L = locked && tab === 'home' ? t - lockAt : -1, U = glass.uniforms, kk = jump ? 1 : 1 - Math.exp(-dt * 3);
U.draw.value = posed && style === 4 ? mix(1.25, -.2, clamp((clock - .8) / 5.6)) : -1; if (posed) U.etch.value = style === 4 ? 0 : .7 * clamp(1 - (clock - DUR[style] + 3) / 2);
U.ink.value = mix(U.ink.value, tab === 'home' ? 1 : 0, kk); U.lit.value = mix(U.lit.value, rest2 ? 1 : L >= (flash < .5 ? 0 : [0, .3, .7, .9, 2.74, 1.6, 1.0, 1.1, 1.3, 1.6, 1.5][kind]) ? 1 : 0, jump ? 1 : 1 - Math.exp(-dt * 2.6)); U.etch.value = mix(U.etch.value, tab === 'home' ? (L >= 0 || turnU ? 0 : 1 - .75 * ease((t - t0 - 1.6) / 3) * (mode === 'film' ? 1 : 1)) : tab === 'students' || tab === 'courses' ? 0 : 1, kk); U.dusk.value = mix(U.dusk.value, { story: .46, search: .42, courses: .52, research: .2 }[tab] || 0, kk); U.body.value = mix(U.body.value, tab === 'students' ? .22 : 1, kk);
const K = jump || L < 0 || flash < .5 ? 0 : kind, mu = mOut.uniforms, late = [0, .35, 1.35, 1.75, 2.7, 3, 1.7, 2.2, 2.5, 3, 1.5][K], top = [flash, .08, .10, .20, 0, .05, .06, .06, .10, .06, .16][K];
mu.white.value = jump || L < 0 ? 0 : K === 0 ? (L < .5 ? ease(L / .5) * flash : flash * Math.pow(1 - clamp((L - .5) / 2.6), 2.2)) : top * ease((L - late) / .32) * Math.pow(1 - clamp((L - late - .32) / 2.2), 2);
mu.bt.value = K && L < 6 ? L : -1; mu.bk.value = K; if (L < .15) { const s = N5 ? { day: 0, gold: 2, night: 4 }[phase] || 0 : sc.y, m = LIGHT[s]; glowU.value.set(...GLOW[s]); mu.fog.value = m[6]; ['cA', 'cB', 'cH', 'cD', 'cI', 'K'].forEach((k, n) => mu[k].value.set(...m[n])); } U.gt.value = K ? L : -1; U.gk.value = K; if (K && L < 6) { o.position.copy(N5 && al < 0 ? shared.moon.value : shared.sun.value).multiplyScalar(300).add(cam.position).project(cam); mu.su.value.set(o.position.x / 2 + .5, o.position.y / 2 + .5); const f = api.frame(); mu.box.value.set(f.left / W, 1 - f.bottom / H, (f.left + f.width) / W, 1 - (f.bottom - 14 * f.unit) / H); }
 mOut.uniforms.fade.value = jump ? 1 : mode === 'film' ? ease((style ? clock : t - t0) / .8) : 1;
cam.position.set(shot.x, shot.y, shot.z); cam.rotation.set(0, shot.yaw, 0); cam.updateMatrixWorld(); lens(cam, shot.ey); mir.position.set(shot.x, -shot.y, shot.z); mir.rotation.set(0, shot.yaw, 0); mir.updateMatrixWorld(); sq0 = mix(sq0, [1, 1.95, 1.75, 1.75][water0], jump ? 1 : 1 - Math.exp(-dt * 6)); lens(mir, -shot.ey, sq0); dome.position.copy(cam.position); shared.time.value = calm.matches ? 0 : t;
};
const draw = (t, dt = 1 / 30) => {
flow(dt);
water.visible = false; mesh.visible = false; twin.visible = !veiled; dome.position.copy(mir.position); gl.setRenderTarget(ref); gl.clear(); gl.render(scene, mir);
water.visible = true; mesh.visible = !veiled; twin.visible = false; dome.position.copy(cam.position); gl.setRenderTarget(full); gl.clear(); gl.render(scene, cam);
run(mHot, b1); for (const k of [1, 2.5, 5]) { mBlur.uniforms.s.value = b1.texture; mBlur.uniforms.d.value.set(k / b1.width, 0); run(mBlur, b2); mBlur.uniforms.s.value = b2.texture; mBlur.uniforms.d.value.set(0, k / b1.height); run(mBlur, b1); }
mOut.uniforms.t.value = calm.matches ? 0 : t % 10; run(mOut, null);
};
let last = 0;
const loop = (ms) => { rAF = requestAnimationFrame(loop); if (document.hidden || api.paused) { last = ms; return; } const dt = Math.min(.06, (ms - last) / 1000 || .016); const real = (ms - last) / 1000; last = ms; now += dt;
update(now, dt); draw(now, dt); if (real > .03) slow++; else slow = Math.max(0, slow - .5); if (slow > 40 && scale > .7) { scale *= .82; slow = 0; size(); } };
api.step = (sec, fps = 20) => { for (let i = 0; i < sec * fps; i++) { now += 1 / fps; update(now, 1 / fps); for (let k = 0; k < 60 / fps; k += 4) flow(Math.min(4, 60 / fps - k) / 60); } draw(now, 0); };
api.frame = () => { const b = base(), hw = 3.5 * PW / D / (b.half * W / H), lo = (BOTTOM - EYE.y) / D / b.half - b.ey; return { left: (b.ex - hw + 1) / 2 * W, width: hw * W, bottom: (1 - lo) / 2 * H, unit: 1 / D / b.half / 2 * H }; };
api.pond = (cx, cy) => { const [u, v] = toPond(cx / W, cy / H), n = pondA.width, m = pondA.height, b = new Uint16Array(4), out = []; for (let i = -6; i <= 6; i++) { gl.readRenderTargetPixels(pondA, clamp(Math.round(u * n) + i * 6, 0, n - 1), clamp(Math.round(v * m), 0, m - 1), 1, 1, b); out.push(+T.DataUtils.fromHalfFloat(b[0]).toFixed(3)); } return { grid: [n, m], finger: { ...finger }, out }; };
api.portrait = (src) => new Promise((ok, no) => new T.TextureLoader().load(src, (x) => { x.minFilter = T.LinearMipmapLinearFilter; x.anisotropy = 8; x.colorSpace = T.NoColorSpace; const old = glass.uniforms.portrait.value; glass.uniforms.portrait.value = x; if (old !== x) old.dispose(); ok(); }, undefined, no));
/* One measure for wide screens (k), one for upright ones (s), and the free space beside the page on very wide ones */
api.lamp = (ids) => { const s = new Set(ids); pane.forEach((p) => { p.want = s.has(p.i) ? 1 : 0; p.wantDim = 0; }); };
api.bare = (v) => { mesh.userData.off = v; mesh.layers.set(v ? 5 : 0); twin.layers.set(v ? 5 : 0); }; api.bend = (v) => { fold = v; bandNow(); if (ready) digPond(); };
api.town = () => { town.set(W / H); const g = town.g, k = Z * g.half; return { w: g.pitch / k / g.as / 2 * W, at: YR.map((y, i) => [y, (g.x(i) / k / g.as + 1) / 2 * W, (1 - ((g.y(i) - 2.1) / k - g.ey)) / 2 * H]), top: (1 - ((g.y(0) + 5.2 * g.h - 2.1) / k - g.ey)) / 2 * H, base: (1 - (-2.1 / k - g.ey)) / 2 * H }; }; api.left = (v) => { leftU = !!v; shared.flipx.value = leftU && W / H > 1.05 && !fold ? -1 : 1; }; api.even = () => even(base().half); api.now = () => {}; /* no pane stays lit by itself: only the open course and the one pointed at */
api.fit = () => ({ k: clamp(Math.min(W / 1470, H / 840), .4, 3), s: clamp(Math.min(W / 385, H / 800), 1, 2.8), off: Math.max(0, (W - 2 * H) / 2) });
api.info = () => ({ mode, locked, tab, off: off.toArray(), scale });
new ResizeObserver(() => { size(); onEvent('size'); }).observe(stage); size();
canvas.addEventListener('webglcontextlost', (e) => { e.preventDefault(); cancelAnimationFrame(rAF); stage.classList.add('flat'); });

/* Touch and mouse */
const ray = new T.Raycaster(), m = new T.Vector2(); const hit = (e) => { const r = stage.getBoundingClientRect(); m.set((e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2); ray.setFromCamera(m, cam); if (fold && ray.ray.direction.y < 0 && water0 === 0) { ray.ray.origin.y *= -1; ray.ray.direction.y *= -1; } const h = ray.intersectObject(mesh); return h.length ? order[h[0].instanceId].i : -1; };
let down = null, still2 = 0; addEventListener('pointermove', (e) => { if (e.pointerType !== 'mouse') return; seen.at.set(e.clientX / innerWidth * 2 - 1, 1 - e.clientY / innerHeight * 2); seen.on = true; clearTimeout(still2); still2 = setTimeout(() => { seen.on = false; }, 6000); }, { passive: true });
stage.addEventListener('pointerdown', (e) => { if (tab === 'courses') { const h = hit(e); if (h >= 0) onEvent('open', h); return; } if (tab !== 'home') return; down = { x: e.clientX, y: e.clientY, g: goal.clone(), moved: false }; stage.setPointerCapture(e.pointerId); });
stage.addEventListener('pointermove', (e) => {
if (!down) { if (e.pointerType === 'mouse' && (tab === 'courses' || (tab === 'home' && mode !== 'film'))) { const h = hit(e); if (h !== hover) { hover = h; onEvent('hover', h, e); } else if (h >= 0) onEvent('move', h, e); } return; }
const dx = e.clientX - down.x, dy = e.clientY - down.y; if (Math.hypot(dx, dy) > 6) down.moved = true; return;
idle = 0; if (parked) { down.g.set(...SPOT[parked]); parked = 0; if (mode === 'swoop') down.g.copy(off); } if (mode === 'seek' || mode === 'swoop') { mode = 'free'; down.g.copy(off); } const s = 22 / Math.max(500, W); { const v = down.g.z - Math.abs(down.g.x) * .383, gy = (down.g.y > .3 ? down.g.y / 4.4 : -v / 10) + dy * s / 9, gx = down.g.x / 12 - dx * s / 9, over = Math.abs(gx) >= Math.abs(gy), a = clamp(over ? Math.abs(gx) : Math.abs(gy)), q = SPOT[over ? Math.sign(gx) : Math.sign(gy) * 2] || SPOT[0]; down.a = a; down.to = over ? Math.sign(gx) : Math.sign(gy) * 2; goal.set(q[0] * a, q[1] * a, q[2] * a); } if (goal.length() < .8 && !locked) goal.set(0, 0, 0); });
const up = (e) => { if (down && down.moved && tab === 'home' && mode !== 'film' && down.a > .5 && api.sides) { const n = down.to; down = null; api.park(n); return; } if (down && !down.moved && mode === 'film') api.find(); else if (down && !down.moved && e.type === 'pointerup') { const h = hit(e); if (h >= 0) onEvent('open', h); } down = null; };
stage.addEventListener('pointerup', up); stage.addEventListener('pointercancel', up); stage.addEventListener('pointerleave', () => { if (hover >= 0) { hover = -1; onEvent('hover', -1); } });
if (calm.matches) { mode = 'locked'; locked = true; lockAt = -99; for (const n of ['half', 'ex', 'ey']) shot[n] = base()[n]; onEvent('locked'); }
ready = true; rAF = requestAnimationFrame((ms) => { last = ms; loop(ms); });
};

const api = {
paused: false, sun0: [null, [430 / 960, 1 - 572 / 1200], [600 / 960, 1 - 312 / 1200], null], sunAt: [null, [430 / 960, 1 - 572 / 1200], [600 / 960, 1 - 312 / 1200], null],
start(el, cb) { stage = el; onEvent = cb; canvas = document.createElement('canvas'); canvas.setAttribute('aria-hidden', 'true'); stage.prepend(canvas); try { setup(); return true; } catch (e) { console.warn('3D is not available, showing the still picture.', e); canvas.remove(); stage.classList.add('flat'); return false; } },
sky(n) { const nx = n > 5; if (n > 4 && nx !== liveSky) dayAgain(); liveSky = nx; setSky(Math.min(n, 5)); },
light(n) { kind = n; if (!ready || calm.matches || tab !== 'home' || !locked) return; lockAt = now; flash = .97; glass.uniforms.lit.value = 0; onEvent('relight'); onEvent('locked', true); },
water(n) { water0 = n; setWater(n); },
film(n) { if (!ready || calm.matches || tab !== 'home') return; style = n; first = true; this.replay(); },
find() { if (!ready || locked) return; if (mode === 'film' && style) { rate = 5; return; } if (mode === 'film') { off.set(shotNow.x, shotNow.y - EYE.y, shotNow.z); } goal.set(0, 0, 0); mode = 'seek'; },
park(n) { if (n) return; if (!ready || tab !== 'home' || (mode === 'film' && style)) return; if (n === 0) { parked = 0; goal.set(0, 0, 0); mode = 'seek'; return; } if (mode === 'film') { off.set(shotNow.x, shotNow.y - EYE.y, shotNow.z); first = false; } parked = n; mode = 'free'; goal.set(...SPOT[n]); if (locked) { locked = false; onEvent('unlocked'); } },
under(n) { if ((api.raised || 0) === n) return; api.raised = n; onEvent('size'); },
get parked() { return parked; },
turn(n) { turnKind = n; }, veil(v) { veiled = v; }, pace(film, light) { pf = film; pl = light; },
/* one step: from the middle out, from a place back to the middle, or across to another */
step4(x, y) { return 0; const to = x ? Math.sign(x) : Math.sign(y) * 2; this.park(parked === -to ? 0 : to); return parked; },
nudge() { return; if (!ready || tab !== 'home' || (mode === 'film' && style)) return; if ((mode === 'film' && !style) || mode === 'seek') { off.set(shotNow.x, shotNow.y - EYE.y, shotNow.z); goal.copy(off); } mode = locked ? 'locked' : 'free'; idle = 0; goal.set(clamp(goal.x + x, -13, 13), clamp(goal.y + y, -.3, 6), 0); goal.z = Math.abs(goal.x) * .42; if (goal.length() < .8 && !locked) goal.set(0, 0, 0); },
hold(x, y) { return; if (!ready || tab !== 'home' || mode === 'film') return; mode = locked ? 'locked' : 'hold'; idle = 0; const over = Math.abs(x) >= Math.abs(y), a = over ? Math.abs(x) : Math.abs(y), s = SPOT[over ? Math.sign(x) : Math.sign(y) * 2] || SPOT[0]; parked = a > .86 ? (over ? Math.sign(x) : Math.sign(y) * 2) : 0; const k = parked ? 1 : a; goal.set(s[0] * k, s[1] * k, s[2] * k); if (goal.length() > .9 && locked) { locked = false; mode = 'hold'; onEvent('unlocked'); } },
release() { if (parked) { mode = 'free'; return; } if (mode === 'film' || mode === 'locked') { goal.set(0, 0, 0); return; } goal.set(0, 0, 0); mode = 'seek'; },
swoop() { return; if (!ready || tab !== 'home' || mode === 'film') return; if (parked || calm.matches) { this.park(parked ? 0 : -1); return; } swoopAt = now; if (locked) { locked = false; onEvent('unlocked'); } mode = 'swoop'; },
replay() { if (!ready || calm.matches) return; parked = 0; first = true; locked = false; mode = 'film'; t0 = now; clock = 0; rate = PACE[style]; off.set(0, 0, 0); goal.set(0, 0, 0); onEvent('film'); },
go(name) { if (tab === name) return; parked = 0; if (tab === 'home' && mode !== 'locked') { mode = 'free'; goal.set(0, 0, 0); off.set(0, 0, 0); } if (name === 'home') { first = false; mode = 'seek'; locked = false; goal.set(0, 0, 0); off.set(.5, .1, .2); } tab = name; changed = now; hover = -1; this.mark(null); },
glow(i) { pane.forEach((p) => { p.want = p.i === i ? 1 : 0; p.wantDim = 0; }); },
mark(ids) { const s = ids && new Set(ids); pane.forEach((p) => { p.want = s && s.has(p.i) ? 1 : 0; p.wantDim = s && !s.has(p.i) ? .3 : 0; }); }
};
return api;
})();
