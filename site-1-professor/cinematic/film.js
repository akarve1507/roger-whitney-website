{
const $ = (s) => document.querySelector(s), $$ = (s) => [...document.querySelectorAll(s)];
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), mix = (a, b, t) => a + (b - a) * t;
const smooth = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };
const S = window.STEPS, SEASON = { s: 'Spring', f: 'Fall' };

/* Credits: every course, year by year */
{
const years = new Map();
S.forEach(([y, , t]) => years.set(y, [...(years.get(y) || []), t]));
const roll = $('#roll');
years.forEach((list, y) => {
const li = document.createElement('li'), b = document.createElement('b'), d = document.createElement('div');
b.textContent = y;
list.forEach((t) => { const p = document.createElement('div'); p.textContent = t; d.append(p); });
li.append(b, d); roll.append(li);
});
}

const film = $('#film'), stage = $('#stage'), shots = $$('.shot').map((el) => ({ el, a: +el.dataset.a, b: +el.dataset.b }));
const still = matchMedia('(prefers-reduced-motion: reduce)');
let target = 0, prog = 0, shownStep = -1;
const readScroll = () => { target = clamp((scrollY - film.offsetTop) / Math.max(1, film.offsetHeight - innerHeight)); };
const layout = () => {
const w = innerWidth, h = stage.clientHeight;
stage.style.setProperty('--bar', w > 700 ? Math.max(72, (h - w / 2.1) / 2) + 'px' : '60px');
readScroll();
};
const words = (p) => {
for (const s of shots) {
const o = smooth(s.a, s.a + .022, p) * (1 - smooth(s.b - .022, s.b, p));
s.el.style.opacity = o.toFixed(3); s.el.style.visibility = o < .01 ? 'hidden' : 'visible';
}
};
const caption = (i) => {
if (i === shownStep) return;
shownStep = i;
const [y, s, t] = S[i];
$('#yr').textContent = y; $('#now').textContent = SEASON[s] + ', ' + t; $('#step').textContent = 'Step ' + (i + 1) + ' of 98';
};

/* ---------- the hall ---------- */
const W = 15, RISE = .92, RUN = 1.7, LAND = 13, GAPS = new Set([18, 39, 96]);
const steps = [];
{ let z = 0; S.forEach((_, i) => { if (GAPS.has(i)) z -= LAND; steps.push({ y: (i + 1) * RISE, z0: z, z1: z - RUN }); z -= RUN; }); }
const END = steps[97].z1, TOP = steps[97].y;
const at = (i) => { const k = clamp(i, 0, 97), a = steps[Math.floor(k)], b = steps[Math.min(97, Math.floor(k) + 1)], f = k % 1; return { y: mix(a.y, b.y, f), z: mix((a.z0 + a.z1) / 2, (b.z0 + b.z1) / 2, f) }; };
const heightAt = (z) => { if (z > 0) return 0; let y = 0; for (const s of steps) { if (z <= s.z0) y = s.y; else break; } return y; };

const start = () => {
const T = window.THREE, phone = innerWidth < 700;
const canvas = document.createElement('canvas');
const gl = new T.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance' });
gl.shadowMap.enabled = true; gl.shadowMap.type = T.PCFSoftShadowMap; gl.shadowMap.autoUpdate = false;
stage.prepend(canvas);
const scene = new T.Scene(), cam = new T.PerspectiveCamera(38, 1, .1, 520);
scene.background = new T.Color(0x040506);

/* Tileable grain for the concrete */
const N = 512, field = new Float32Array(N * N);
{
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
[[8, .34], [16, .24], [32, .18], [64, .12], [128, .08], [256, .06]].forEach(([c, amp]) => {
const g = Float32Array.from({ length: c * c }, rnd), k = c / N;
for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
const fx = x * k, fy = y * k, ix = fx | 0, iy = fy | 0, u = fx - ix, v = fy - iy, su = u * u * (3 - 2 * u), sv = v * v * (3 - 2 * v), jx = (ix + 1) % c, jy = (iy + 1) % c;
field[y * N + x] += amp * mix(mix(g[iy * c + ix], g[iy * c + jx], su), mix(g[jy * c + ix], g[jy * c + jx], su), sv);
}
});
}
const px = new Uint8Array(N * N * 4);
field.forEach((v, i) => { const b = clamp((v - .5) * 2.1 + .5) * 255; px[i * 4] = px[i * 4 + 1] = px[i * 4 + 2] = b; px[i * 4 + 3] = 255; });
const grain = new T.DataTexture(px, N, N); grain.wrapS = grain.wrapT = T.RepeatWrapping; grain.magFilter = T.LinearFilter; grain.minFilter = T.LinearMipmapLinearFilter; grain.generateMipmaps = true; grain.anisotropy = 8; grain.needsUpdate = true;

const concrete = (color, panels) => {
const m = new T.MeshStandardMaterial({ color, roughness: .86, metalness: 0 });
m.onBeforeCompile = (s) => {
s.uniforms.grain = { value: grain };
s.vertexShader = 'varying vec3 wP; varying vec3 wN;\n' + s.vertexShader.replace('#include <project_vertex>', `#include <project_vertex>
vec4 wq = vec4(transformed, 1.);
#ifdef USE_INSTANCING
wq = instanceMatrix * wq;
#endif
wP = (modelMatrix * wq).xyz; wN = normal;`);
s.fragmentShader = 'uniform sampler2D grain; varying vec3 wP; varying vec3 wN;\nfloat hC = 0.;\n' + s.fragmentShader
.replace('#include <map_fragment>', `vec3 aN = abs(wN); vec2 q = aN.x > .5 ? wP.zy : (aN.y > .5 ? wP.xz : wP.xy);
float g1 = texture2D(grain, q * .031).r, g2 = texture2D(grain, q * .17 + .3).r, g3 = texture2D(grain, q * .9).r;
float streak = aN.y < .5 ? texture2D(grain, vec2(q.x * .12, q.y * .008)).r : .5;
float c = .42 + .5 * g1 + .28 * g2 + .16 * g3 + .3 * (streak - .5);
hC = g2 * .5 + g3 * .5;
${panels ? `vec2 cell = vec2(5.2, 3.4), f = fract(q / cell) * cell, e = min(f, cell - f);
float joint = 1. - smoothstep(.02, .07, min(e.x, e.y));
vec2 tie = abs(abs(f - cell * .5) - cell * vec2(.27, .24)); float hole = 1. - smoothstep(.07, .1, length(tie));
float tone = texture2D(grain, floor(q / cell) * .137).r;
c *= (.82 + .36 * tone) * (1. - .55 * joint) * (1. - .6 * hole); hC -= joint * .8 + hole;` : ''}
diffuseColor.rgb *= c;`)
.replace('#include <normal_fragment_maps>', `vec3 sx = dFdx(-vViewPosition), sy = dFdy(-vViewPosition), r1 = cross(sy, normal), r2 = cross(normal, sx);
float dt = dot(sx, r1); vec3 gr = sign(dt) * (dFdx(hC) * r1 + dFdy(hC) * r2) * .0055;
normal = normalize(abs(dt) * normal - gr);`)
.replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor = clamp(.62 + .4 * hC, .3, 1.);');
};
return m;
};
const cube = new T.BoxGeometry(1, 1, 1);
const boxes = (list, mat) => {
const m = new T.InstancedMesh(cube, mat, list.length), o = new T.Object3D();
list.forEach(([x, y, z, sx, sy, sz], i) => { o.position.set(x, y, z); o.scale.set(sx, sy, sz); o.updateMatrix(); m.setMatrixAt(i, o.matrix); });
m.castShadow = m.receiveShadow = true; m.frustumCulled = false; scene.add(m); return m;
};

/* Stairs, with a landing in front of each long pause */
const stair = steps.map((s, i) => {
const next = i < 97 ? steps[i + 1].z0 : END - 34, len = s.z0 - next;
return [0, s.y / 2 - 2, s.z0 - len / 2, W, s.y + 4, len];
});
boxes(stair, concrete(0x8d9092, false));

/* Pillars on the light side, a single wall on the other */
const pillars = [], walls = [];
for (let z = 46, i = 0; z > END - 40; z -= 21, i++) { const y = heightAt(z); pillars.push([17.5, y + 34, z, 4.2, 150, 15.4]); }
const L = 60 - (END - 60), mid = (60 + END - 60) / 2;
walls.push([-14.5, 60, mid, 5, 260, L]);
walls.push([-24.2, TOP + 20, END - 38, 44, 260, 4], [24.2, TOP + 20, END - 38, 44, 260, 4]);
walls.push([0, -2.5, 60, 90, 5, 120]);
boxes(pillars, concrete(0x6b6e71, true)); boxes(walls, concrete(0x5d6063, true));

/* The opening at the top */
const blade = new T.Mesh(new T.PlaneGeometry(4.4, 150), new T.MeshBasicMaterial({ color: new T.Color(5.2, 5.5, 5.9) }));
blade.position.set(0, TOP + 70, END - 39.5); scene.add(blade);

/* A lectern and its lamp, for scale */
const lectern = [[-3.4, .62, 6.2, .16, 1.24, .16], [-3.4, .03, 6.2, .7, .06, .5], [-3.4, 1.27, 6.2, .8, .05, .56], [-3.4, 1.31, 5.95, .8, .1, .05], [-3.72, 1.45, 6.02, .02, .32, .02]];
boxes(lectern, new T.MeshStandardMaterial({ color: 0x3a2c22, roughness: .5 }));
const shade = new T.Mesh(new T.SphereGeometry(.045, 16, 12), new T.MeshBasicMaterial({ color: new T.Color(7, 3.4, 1.1) })); shade.position.set(-3.62, 1.62, 6.12); scene.add(shade);
const lamp = new T.PointLight(0xffa355, 30, 24, 2); lamp.position.set(-3.62, 1.7, 6.25); scene.add(lamp);

/* Course names, set into the face of each step */
{
const C = document.createElement('canvas'), rows = 49, cw = 2048, ch = 4096, rh = ch / rows; C.width = cw; C.height = ch;
const x = C.getContext('2d'); x.fillStyle = '#fff'; x.textBaseline = 'middle';
S.forEach(([y, , t], i) => { const c = i < rows ? 0 : 1, r = i % rows, ox = c * cw / 2 + 12, oy = (r + .5) * rh; x.font = '500 46px Jost, Futura, sans-serif'; x.fillText(y, ox, oy, 120); x.font = '400 46px Jost, Futura, sans-serif'; x.fillText(t, ox + 150, oy, cw / 2 - 180); });
const tex = new T.CanvasTexture(C); tex.anisotropy = 16;
const pos = [], uv = [], idx = [], nor = [];
S.forEach((_, i) => {
const s = steps[i], c = i < rows ? 0 : 1, r = i % rows, w = 6.6, h = w * rh / (cw / 2), x0 = -W / 2 + .7, y1 = s.y - .2, y0 = y1 - h, z = s.z0 + .012, u0 = c / 2, v1 = 1 - r / rows, v0 = 1 - (r + 1) / rows, n = pos.length / 3;
pos.push(x0, y0, z, x0 + w, y0, z, x0 + w, y1, z, x0, y1, z); uv.push(u0, v0, u0 + .5, v0, u0 + .5, v1, u0, v1); nor.push(0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1); idx.push(n, n + 1, n + 2, n, n + 2, n + 3);
});
const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); g.setAttribute('normal', new T.Float32BufferAttribute(nor, 3)); g.setIndex(idx);
const m = new T.Mesh(g, new T.MeshStandardMaterial({ color: 0xd8d2c4, emissive: 0xcfc6b2, emissiveIntensity: .2, roughness: .35, metalness: .4, alphaMap: tex, transparent: true, depthWrite: false })); m.receiveShadow = true; scene.add(m);
if (document.fonts) document.fonts.load('400 46px Jost').then(() => { x.clearRect(0, 0, cw, ch); S.forEach(([y, , t], i) => { const c = i < rows ? 0 : 1, r = i % rows, ox = c * cw / 2 + 12, oy = (r + .5) * rh; x.font = '500 46px Jost, Futura, sans-serif'; x.fillText(y, ox, oy, 120); x.font = '400 46px Jost, Futura, sans-serif'; x.fillText(t, ox + 150, oy, cw / 2 - 180); }); tex.needsUpdate = true; }).catch(() => {});
}

/* One hard light */
const dir = new T.Vector3(.84, .7, .16).normalize(), sun = new T.DirectionalLight(0xfff3e2, 7.4);
const cy = TOP / 2, cz = END / 2; sun.position.set(0, cy, cz).addScaledVector(dir, 150); sun.target.position.set(0, cy, cz); scene.add(sun, sun.target);
sun.castShadow = true; const sc = sun.shadow.camera; sc.left = -135; sc.right = 135; sc.top = 110; sc.bottom = -110; sc.near = 1; sc.far = 330;
const ms = phone ? 2048 : 4096; sun.shadow.mapSize.set(ms, ms); sun.shadow.bias = -.0006; sun.shadow.normalBias = .06; sun.shadow.radius = 2;
scene.add(new T.HemisphereLight(0x7f97ad, 0x23262a, .2));
const back = new T.DirectionalLight(0xc8d6e2, .55); back.position.set(0, .55, -1); scene.add(back);
gl.shadowMap.needsUpdate = true;

/* Lens: haze through the light, bloom, grain */
const HF = { type: T.HalfFloatType, depthBuffer: false }, full = new T.WebGLRenderTarget(4, 4, { type: T.HalfFloatType, samples: phone ? 0 : 4 });
full.depthTexture = new T.DepthTexture(4, 4, T.UnsignedIntType);
const haze = new T.WebGLRenderTarget(4, 4, HF), hz2 = new T.WebGLRenderTarget(4, 4, HF), b1 = new T.WebGLRenderTarget(4, 4, HF), b2 = new T.WebGLRenderTarget(4, 4, HF);
const tri = new T.Mesh(new T.PlaneGeometry(2, 2)), flat = new T.Scene(), ortho = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1); tri.frustumCulled = false; flat.add(tri);
const VS = 'varying vec2 v; void main(){ v = uv; gl_Position = vec4(position.xy, 0., 1.); }';
const pass = (fragmentShader, uniforms) => new T.ShaderMaterial({ vertexShader: VS, fragmentShader, uniforms, depthTest: false, depthWrite: false, toneMapped: false });
const mHaze = pass(`#include <packing>
varying vec2 v; uniform sampler2D dep, shad; uniform mat4 inv, lm; uniform vec3 eye, ld; uniform float t;
float rnd(vec2 p){ return fract(52.9829189 * fract(dot(p, vec2(.06711056, .00583715)))); }
void main(){ float d = texture2D(dep, v).r; vec4 w = inv * vec4(v * 2. - 1., d * 2. - 1., 1.); vec3 p = w.xyz / w.w, r = p - eye; float far = length(r); r /= far; far = min(far, 150.);
const float n = ${phone ? '18.' : '34.'}; float j = rnd(gl_FragCoord.xy), sum = 0.;
for (float i = 0.; i < n; i++) { float a = (i + j) / n; float s = far * a * a; vec3 q = eye + r * s; vec4 c = lm * vec4(q, 1.); vec3 k = c.xyz / c.w;
float lit = (k.x > 0. && k.x < 1. && k.y > 0. && k.y < 1.) ? step(k.z - .0012, unpackRGBAToDepth(texture2D(shad, k.xy))) : 0.;
float dust = .8 + .35 * sin(q.x * .21 + q.y * .13 + t * .05) * sin(q.z * .17 - t * .04);
sum += lit * dust * exp(-s * .012) * 2. * a * far / n; }
float mu = dot(r, ld), ph = .55 + .45 * mu * mu + .9 * pow(max(mu, 0.), 6.);
gl_FragColor = vec4(sum * ph * .0088, 1. - exp(-far * .0042), 0., 1.); }`, { dep: { value: full.depthTexture }, shad: { value: null }, inv: { value: new T.Matrix4() }, lm: { value: sun.shadow.matrix }, eye: { value: cam.position }, ld: { value: dir }, t: { value: 0 } });
const mBlur = pass('varying vec2 v; uniform sampler2D s; uniform vec2 d; void main(){ vec4 c = texture2D(s, v) * .227; c += (texture2D(s, v + d * 1.385) + texture2D(s, v - d * 1.385)) * .316; c += (texture2D(s, v + d * 3.231) + texture2D(s, v - d * 3.231)) * .0703; gl_FragColor = c; }', { s: { value: null }, d: { value: new T.Vector2() } });
const mHot = pass('varying vec2 v; uniform sampler2D s; void main(){ vec3 c = min(texture2D(s, v).rgb, 9.); gl_FragColor = vec4(c * smoothstep(1., 2.4, max(c.r, max(c.g, c.b))), 1.); }', { s: { value: full.texture } });
const mOut = pass(`varying vec2 v; uniform sampler2D s, hz, bl; uniform float t, fade, asp, white;
vec3 aces(vec3 x){ return clamp((x * (2.51 * x + .03)) / (x * (2.43 * x + .59) + .14), 0., 1.); }
float h(vec2 p){ p = fract(p * vec2(443.897, 441.423)); p += dot(p, p.yx + 19.19); return fract((p.x + p.y) * p.x); }
void main(){ vec2 c = v - .5; vec3 a = texture2D(s, v).rgb; vec2 z = texture2D(hz, v).rg;
a = mix(a, vec3(.016, .020, .025), z.g); a += z.r * vec3(1., .985, .95); a += texture2D(bl, v).rgb * vec3(.52, .56, .62);
a *= 1. - .62 * smoothstep(.25, .85, length(c * vec2(min(asp, 1.7) * .62, 1.)));
a = aces(a * 1.2 * fade + white * white * vec3(3.2, 3.3, 3.4)); float l = dot(a, vec3(.3, .59, .11)); a = mix(vec3(l), a, .82) * vec3(.985, 1., 1.018);
a = pow(a, vec3(1. / 2.2)); a += (h(v * 913. + fract(t)) - .5) * .042; gl_FragColor = vec4(a, 1.); }`, { s: { value: full.texture }, hz: { value: haze.texture }, bl: { value: b1.texture }, t: { value: 0 }, fade: { value: 1 }, white: { value: 0 }, asp: { value: 1 } });
const run = (m, to) => { tri.material = m; gl.setRenderTarget(to); gl.render(flat, ortho); };

/* Camera moves: progress, position, look, lens */
const V = (x, y, z) => new T.Vector3(x, y, z), on = (i, x, up, back = 0) => { const p = at(i); return V(x, p.y + up, p.z + back); };
const K = [
[0, V(2.2, 2.2, 47), V(0, 27, -60), 40],
[.07, V(1.6, 2.4, 41), V(0, 25, -60), 40],
[.13, V(-9.5, 1.3, 15), V(-7.6, 5.6, -14), 42],
[.20, V(-9, 1.7, 13), V(-6.6, 6.2, -14), 42],
[.25, V(4.4, 2.6, 7.5), on(4, -.2, .4), 38],
[.32, on(4, 4.2, 2.5, 4), on(15, 1.2, .9), 38],
[.38, on(16.6, 5.4, 1.5), on(25, -7.5, 6), 42],
[.45, on(19, 5.2, 2.2), on(29, -7, 5.4), 42],
[.50, on(38.6, 4.4, 2.6, 4), on(48, 1.2, 1), 38],
[.57, on(39.6, 4.4, 3.2, 4), on(50, 1.2, 1), 38],
[.63, on(58, 5.6, 24, 20), on(65, -7, -4), 42],
[.70, on(68, 5.2, 22, 20), on(75, -6, -3), 42],
[.75, on(88, 4.8, 4, 8), V(-9.5, TOP + 12, END - 36), 40],
[.82, on(94, 4, 3.2, 4), V(-9, TOP + 13, END - 36), 40],
[.862, V(.4, TOP + 4, END - 27), V(0, TOP + 9, END - 40), 46],
[.8621, V(0, TOP + 15, END + 8), V(0, TOP * .5, END * .5), 46],
[1, V(-1.5, TOP + 40, END + 10), V(0, TOP * .46, END * .52), 50]
];
const white = (p) => p < .8621 ? smooth(.832, .86, p) : 1 - smooth(.866, .91, p);
const pos = V(0, 0, 0), look = V(0, 0, 0);
const frame = (p) => {
let i = 0; while (i < K.length - 2 && p > K[i + 1][0]) i++;
const a = K[i], b = K[i + 1], u = clamp((p - a[0]) / (b[0] - a[0])), e = mix(u, u * u * (3 - 2 * u), .75);
pos.lerpVectors(a[1], b[1], e); look.lerpVectors(a[2], b[2], e);
cam.position.copy(pos); cam.lookAt(look);
const narrow = clamp(1.5 / cam.aspect, 1, 1.75); cam.fov = Math.min(74, mix(a[3], b[3], e) * narrow);
cam.updateProjectionMatrix(); cam.updateMatrixWorld();
let near = 0; steps.forEach((s, k) => { if (s.z0 > pos.z - 7) near = k; });
caption(p > .745 ? 97 : near);
};
const STOPS = [0, .16, .28, .41, .53, .66, .79, .97];

let scale = Math.min(devicePixelRatio || 1, phone ? 1.25 : 1.5), slow = 0, seen = true, born = performance.now(), last = born;
const size = () => {
const w = stage.clientWidth, h = stage.clientHeight; gl.setPixelRatio(1); const W2 = Math.round(w * scale), H2 = Math.round(h * scale);
gl.setSize(W2, H2, false); full.setSize(W2, H2); const q = phone ? 4 : 3; [haze, hz2].forEach((r) => r.setSize(W2 / q | 0, H2 / q | 0)); [b1, b2].forEach((r) => r.setSize(W2 / 4 | 0, H2 / 4 | 0));
cam.aspect = w / h; mOut.uniforms.asp.value = w / h;
};
const draw = (t) => {
frame(prog);
gl.setRenderTarget(full); gl.render(scene, cam);
mHaze.uniforms.shad.value = sun.shadow.map.texture; mHaze.uniforms.inv.value.multiplyMatrices(cam.matrixWorld, cam.projectionMatrixInverse); mHaze.uniforms.t.value = still.matches ? 0 : t;
run(mHaze, haze);
for (const k of [1, 2]) { mBlur.uniforms.s.value = haze.texture; mBlur.uniforms.d.value.set(k / haze.width, 0); run(mBlur, hz2); mBlur.uniforms.s.value = hz2.texture; mBlur.uniforms.d.value.set(0, k / haze.height); run(mBlur, haze); }
run(mHot, b1);
for (const k of [1, 2.4, 5]) { mBlur.uniforms.s.value = b1.texture; mBlur.uniforms.d.value.set(k / b1.width, 0); run(mBlur, b2); mBlur.uniforms.s.value = b2.texture; mBlur.uniforms.d.value.set(0, k / b1.height); run(mBlur, b1); }
mOut.uniforms.t.value = still.matches ? 0 : t % 10; mOut.uniforms.fade.value = still.matches ? 1 : .25 + .75 * smooth(0, 2.4, t);
mOut.uniforms.white.value = white(prog);
run(mOut, null);
};
const loop = (now) => {
requestAnimationFrame(loop);
if (!seen || document.hidden) { last = now; return; }
const dt = Math.min(.1, (now - last) / 1000); last = now;
const goal = still.matches ? STOPS.reduce((a, b) => Math.abs(b - target) < Math.abs(a - target) ? b : a) : target;
prog = still.matches ? goal : mix(prog, goal, 1 - Math.exp(-dt * 4.2));
words(still.matches ? goal : prog); draw((now - born) / 1000);
if (dt > .03) slow++; else slow = Math.max(0, slow - .5);
if (slow > 45 && scale > .6) { scale *= .8; slow = 0; size(); }
};
new IntersectionObserver((e) => { seen = e[0].isIntersecting; }).observe(stage);
new ResizeObserver(() => { layout(); size(); }).observe(stage);
canvas.addEventListener('webglcontextlost', (e) => { e.preventDefault(); canvas.remove(); });
size(); window.__film = { set: (p) => { prog = target = p; words(p); draw(9); }, hold: () => { seen = false; } };
requestAnimationFrame(loop);
};

addEventListener('scroll', readScroll, { passive: true }); addEventListener('resize', layout); layout(); prog = target; words(prog); caption(0);
let ok = false;
try { start(); ok = true; } catch (err) { console.warn('3D is not available, showing the still image.', err); }
if (!ok) addEventListener('scroll', () => { words(target); caption(Math.round(clamp((target - .2) / .6) * 97)); }, { passive: true });

/* Sound: a low room tone, only when asked for */
{
const b = $('#snd'); let ac, gain, low;
b.addEventListener('click', async () => {
if (!ac) {
try {
ac = new AudioContext(); gain = ac.createGain(); gain.gain.value = 0; low = ac.createBiquadFilter(); low.type = 'lowpass'; low.frequency.value = 160; low.connect(gain).connect(ac.destination);
[[43.65, .5], [43.9, .4], [65.4, .28], [87.3, .14], [130.8, .07]].forEach(([f, g], i) => { const o = ac.createOscillator(), a = ac.createGain(), l = ac.createOscillator(), d = ac.createGain(); o.type = i < 2 ? 'sawtooth' : 'triangle'; o.frequency.value = f; a.gain.value = g * .5; l.frequency.value = .05 + i * .023; d.gain.value = g * .22; l.connect(d).connect(a.gain); o.connect(a).connect(low); o.start(); l.start(); });
setInterval(() => { if (b.ariaPressed === 'true') low.frequency.setTargetAtTime(130 + 620 * prog * prog, ac.currentTime, .6); }, 200);
} catch (e) { b.hidden = true; return; }
}
const on = b.getAttribute('aria-pressed') !== 'true'; b.setAttribute('aria-pressed', on); b.textContent = on ? 'Sound off' : 'Sound on';
if (on) await ac.resume(); gain.gain.setTargetAtTime(on ? .22 : 0, ac.currentTime, .8);
});
}
}
