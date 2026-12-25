/* Turns a photo of a person into the glass portrait. Everything happens in this browser.
   Output picture, 960 x 1200: red = light and dark, green = the person, blue = distance inside the outline. */
window.Photo = (() => {
const W = 960, H = 1200, N = W * H, clamp = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v, step = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
const canvas = (w, h) => Object.assign(document.createElement('canvas'), { width: w, height: h }), script = (src) => new Promise((ok, no) => document.head.append(Object.assign(document.createElement('script'), { src, onload: ok, onerror: () => no(new Error(src)) })));

/* Finding the person */
let finder = null;
const ready = () => finder || (finder = (async () => {
  await script('cut-data.js'); const files = window.CUT_FILES, own = window.fetch.bind(window), TYPE = { wasm: 'application/wasm' };
  window.fetch = async (u, o) => { const n = String(u && u.url || u).split('/').pop().split('?')[0]; if (!files[n]) return own(u, o); const raw = Uint8Array.from(atob(files[n]), (c) => c.charCodeAt(0)), body = await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); return new Response(body, { headers: { 'content-type': TYPE[n.split('.').pop()] || 'application/octet-stream' } }); };
  await script('selfie_segmentation.js'); const s = new window.SelfieSegmentation({ locateFile: (f) => f.replace('_solution_wasm_bin', '_solution_simd_wasm_bin') }); s.setOptions({ modelSelection: 0, selfieMode: false }); let got = null; s.onResults((r) => { got = r; });
  return async (image) => { got = null; await s.send({ image }); const c = canvas(image.width, image.height), x = c.getContext('2d', { willReadFrequently: true }); x.imageSmoothingQuality = 'high'; x.drawImage(got.segmentationMask, 0, 0, c.width, c.height); return x.getImageData(0, 0, c.width, c.height); };
})().catch((e) => { finder = null; throw e; }));
const late = (p, ms) => Promise.race([p, new Promise((_, no) => setTimeout(() => no(new Error('slow')), ms))]);

/* The mask: once for the whole photo, once more, closer, around the head */
const value = (d) => { let r = 0, a = 0; for (let i = 0; i < d.length; i += 4 * 97) { r = Math.max(r, d[i]) ; a += d[i + 3] === 255 ? 1 : 0; } return a > d.length / (4 * 97) * .98 ? 0 : 3; };
const findPerson = async (src) => { const find = await ready(), w = src.width, h = src.height, one = await find(src), ch = value(one.data), m = new Float32Array(w * h); for (let i = 0; i < m.length; i++) m[i] = one.data[i * 4 + ch] / 255;
  const f = headOf(m, w, h); if (!f) return m; const s = Math.min(Math.max(f.head * 2.3, 200), Math.max(w, h)), x0 = f.x - s / 2, y0 = f.top - s * .14, c = canvas(512, 512), x = c.getContext('2d'); x.fillStyle = '#808080'; x.fillRect(0, 0, 512, 512); x.drawImage(src, x0, y0, s, s, 0, 0, 512, 512); const two = await find(c), t2 = value(two.data);
  for (let y = Math.max(0, Math.ceil(y0)); y < Math.min(h, y0 + s); y++) for (let q = Math.max(0, Math.ceil(x0)); q < Math.min(w, x0 + s); q++) { const u = (q - x0) / s, v = (y - y0) / s, k = step(0, .08, Math.min(u, 1 - u, 1 - v)), px = Math.min(511, u * 512 | 0), py = Math.min(511, v * 512 | 0); m[y * w + q] = m[y * w + q] * (1 - k) + two.data[(py * 512 + px) * 4 + t2] / 255 * k; }
  return m; };
/* Where the head is: the widest place above the neck */
const headOf = (m, w, h) => { const wide = new Float32Array(h), mid = new Float32Array(h); let top = -1; for (let y = 0; y < h; y++) { let n = 0, s = 0; for (let x = 0; x < w; x++) if (m[y * w + x] > .5) { n++; s += x; } wide[y] = n; mid[y] = n ? s / n : 0; if (top < 0 && n > w * .035) top = y; } if (top < 0) return null;
  const sm = (y) => { let s = 0, n = 0; for (let k = -Math.ceil(h * .01); k <= h * .01; k++) if (y + k >= top && y + k < h) { s += wide[y + k]; n++; } return s / Math.max(1, n); };
  let best = 0, at = top, neck = 0; for (let y = top; y < h; y++) { const v = sm(y); if (v > best) { best = v; at = y; } else if (y - top > best * .55 && v < best * .84) { neck = y; break; } }
  if (!neck) { let big = 0; for (let y = top; y < h; y++) big = Math.max(big, wide[y]); best = Math.min(big * .5, w * .5); at = Math.min(h - 1, top + Math.round(best * .7)); }
  let x = 0, n = 0; for (let y = top; y <= Math.min(h - 1, at + best * .2); y++) if (wide[y] > best * .5) { x += mid[y]; n++; } return { top, head: best, x: n ? x / n : mid[at] }; };

const open = async (file, say = () => {}) => {
  let bmp; try { bmp = await createImageBitmap(file, { imageOrientation: 'from-image' }); } catch (e) { throw new Error('unreadable'); }
  const k = Math.min(1, 1600 / Math.max(bmp.width, bmp.height)), src = canvas(Math.round(bmp.width * k), Math.round(bmp.height * k)), x = src.getContext('2d', { willReadFrequently: true }); x.imageSmoothingQuality = 'high'; x.drawImage(bmp, 0, 0, src.width, src.height);
  say('Finding him in the photo'); let mask = null, found = true; try { mask = await late(findPerson(src), 45000); } catch (e) { console.warn(e); found = false; }
  if (!mask || !headOf(mask, src.width, src.height)) { found = false; mask = new Float32Array(src.width * src.height); const w = src.width, h = src.height; for (let y = 0; y < h; y++) for (let q = 0; q < w; q++) { const a = (q / w - .5) / .24, b = (y / h - .36) / .28, s = (q / w - .5) / .46, t = (y / h - 1) / .32; mask[y * w + q] = step(1.03, .97, Math.min(a * a + b * b, s * s + t * t)); } }
  const marks = new Float32Array(mask.length); return { src, mask, marks, found, small: Math.min(bmp.width, bmp.height) < 500, frame: headOf(mask, src.width, src.height) };
};

/* Where the 4 by 5 frame sits on the photo */
const place = (p, o) => { const f = p.frame, s0 = f.head / (.55 * W), fit = clamp((p.src.height - f.top) / (.885 * H) / s0, .74, 1), s = s0 * fit / o.zoom, w = W * s, h = H * s; let x = f.x - w / 2 - o.x * w, y = f.top - .115 * h - o.y * h; const low = p.src.height; if (o.y === 0 && y + h > low && f.top - (low - h) < h * .30) y = low - h; return { x, y, s }; };

const box = (a, r, w, h) => { const t = new Float32Array(a.length), o = new Float32Array(a.length), k = 1 / (2 * r + 1); for (let y = 0; y < h; y++) { let s = 0; const j = y * w; for (let i = -r; i <= r; i++) s += a[j + clamp(i, 0, w - 1)]; for (let x = 0; x < w; x++) { t[j + x] = s * k; s += a[j + Math.min(w - 1, x + r + 1)] - a[j + Math.max(0, x - r)]; } }
  for (let x = 0; x < w; x++) { let s = 0; for (let i = -r; i <= r; i++) s += t[clamp(i, 0, h - 1) * w + x]; for (let y = 0; y < h; y++) { o[y * w + x] = s * k; s += t[Math.min(h - 1, y + r + 1) * w + x] - t[Math.max(0, y - r) * w + x]; } } return o; };
const blur = (a, r, w = W, h = H) => box(box(a, r, w, h), r, w, h), map = (a, f) => { const o = new Float32Array(a.length); for (let i = 0; i < o.length; i++) o[i] = f(a[i], i); return o; };
/* Follows edges of the photo while it smooths */
const guided = (g, p, r, eps, w = W, h = H) => { const mg = box(g, r, w, h), mp = box(p, r, w, h), gp = box(map(g, (v, i) => v * p[i]), r, w, h), gg = box(map(g, (v) => v * v), r, w, h), a = map(gp, (v, i) => (v - mg[i] * mp[i]) / (gg[i] - mg[i] * mg[i] + eps)), b = map(mp, (v, i) => v - a[i] * mg[i]), A = box(a, r, w, h), B = box(b, r, w, h); return map(g, (v, i) => A[i] * v + B[i]); };
/* Only the largest shape is him; holes inside are filled */
const whole = (m) => { const w = W / 4, h = H / 4, s = new Uint8Array(w * h), id = new Int32Array(w * h), q = new Int32Array(w * h); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) s[y * w + x] = m[y * 4 * W + x * 4] > .5 ? 1 : 0;
  const fill = (from, want, n) => { let a = 0, b = 1; q[0] = from; id[from] = n; while (a < b) { const i = q[a++], x = i % w; for (const j of [x ? i - 1 : -1, x < w - 1 ? i + 1 : -1, i - w, i + w]) if (j >= 0 && j < s.length && !id[j] && s[j] === want) { id[j] = n; q[b++] = j; } } return b; };
  let n = 0, big = 0, me = -1; for (let i = 0; i < s.length; i++) if (s[i] && !id[i]) { const c = fill(i, 1, ++n); if (c > big) { big = c; me = n; } } for (let x = 0; x < w; x++) { if (!s[x] && !id[x]) fill(x, 0, 1e6); } for (let y = 0; y < h; y++) for (const x of [0, w - 1]) { const i = y * w + x; if (!s[i] && !id[i]) fill(i, 0, 1e6); }
  const keep = new Float32Array(N); for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = Math.min(h - 1, y >> 2) * w + Math.min(w - 1, x >> 2); keep[y * W + x] = id[i] === me ? 1 : id[i] === 0 ? 2 : 0; } return { hole: map(keep, (v) => v === 2 ? 1 : 0), mine: blur(map(keep, (v) => v ? 1 : 0), 5) }; };
const inside = (a) => { const d = new Float32Array(N), D = 1.414; for (let i = 0; i < N; i++) d[i] = a[i] > .5 ? 1e4 : 0; for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = y * W + x; if (!d[i]) continue; if (x) d[i] = Math.min(d[i], d[i - 1] + 1); if (y) { d[i] = Math.min(d[i], d[i - W] + 1, x ? d[i - W - 1] + D : 1e4, x < W - 1 ? d[i - W + 1] + D : 1e4); } }
  for (let y = H - 1; y >= 0; y--) for (let x = W - 1; x >= 0; x--) { const i = y * W + x; if (!d[i]) continue; if (x < W - 1) d[i] = Math.min(d[i], d[i + 1] + 1); if (y < H - 1) d[i] = Math.min(d[i], d[i + W] + 1, x ? d[i + W - 1] + D : 1e4, x < W - 1 ? d[i + W + 1] + D : 1e4); } return map(d, (v) => clamp(v / 24)); };
/* Evens the light over 4 by 5 fields, so a dark side keeps its detail */
const even = (t, a) => { const nx = 4, ny = 5, B = 128, maps = []; for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const c = new Float32Array(B); let n = 0; for (let y = j * H / ny | 0; y < (j + 1) * H / ny; y += 2) for (let x = i * W / nx | 0; x < (i + 1) * W / nx; x += 2) { const k = y * W + x; if (a[k] > .5) { c[Math.min(B - 1, t[k] * B | 0)]++; n++; } } if (n < 900) { maps.push(null); continue; } const lim = 1.9 * n / B; let ex = 0; for (let b = 0; b < B; b++) if (c[b] > lim) { ex += c[b] - lim; c[b] = lim; } let s = 0; for (let b = 0; b < B; b++) { s += c[b] + ex / B; c[b] = s / n; } maps.push(c); }
  return map(t, (v, k) => { if (a[k] < .02) return v; const fx = clamp((k % W) / W * nx - .5, 0, nx - 1.001), fy = clamp((k / W | 0) / H * ny - .5, 0, ny - 1.001), i = fx | 0, j = fy | 0, u = fx - i, w = fy - j, b = Math.min(B - 1, v * B | 0), g = (m) => m ? m[b] : v; return (g(maps[j * nx + i]) * (1 - u) + g(maps[j * nx + i + 1]) * u) * (1 - w) + (g(maps[(j + 1) * nx + i]) * (1 - u) + g(maps[(j + 1) * nx + i + 1]) * u) * w; }); };

const render = (p, o) => {
  const { x: X, y: Y, s } = place(p, o), sw = p.src.width, sh = p.src.height, c = canvas(W, H), x = c.getContext('2d', { willReadFrequently: true }); x.imageSmoothingQuality = 'high'; x.setTransform(1 / s, 0, 0, 1 / s, -X / s, -Y / s); x.drawImage(p.src, 0, 0); x.setTransform(1, 0, 0, 1, 0, 0);
  const px = x.getImageData(0, 0, W, H).data, L = Math.ceil(clamp(-X / s, 0, W - 1)) + 1, R = Math.floor(clamp((sw - X) / s, 1, W)) - 2, T = Math.ceil(clamp(-Y / s, 0, H - 1)) + 1, Bm = Math.floor(clamp((sh - Y) / s, 1, H)) - 2;
  let t = new Float32Array(N), a = new Float32Array(N), hand = new Float32Array(N); for (let y = 0; y < H; y++) for (let q = 0; q < W; q++) { const i = y * W + q, k = (clamp(y, T, Bm) * W + clamp(q, L, R)) * 4, u = clamp((clamp(q, L, R) + .5) * s + X - .5, 0, sw - 1.001), v = clamp((clamp(y, T, Bm) + .5) * s + Y - .5, 0, sh - 1.001), iu = u | 0, iv = v | 0, fu = u - iu, fv = v - iv, j = iv * sw + iu, bi = (m) => (m[j] * (1 - fu) + m[j + 1] * fu) * (1 - fv) + (m[j + sw] * (1 - fu) + m[j + sw + 1] * fu) * fv; t[i] = (px[k] * .30 + px[k + 1] * .59 + px[k + 2] * .11) / 255; a[i] = y < T || ((q < L || q > R) && y < H * .60) ? 0 : bi(p.mask); hand[i] = bi(p.marks); }
  /* the outline */
  a = guided(t, a, 9, .0016); hand = blur(hand, 2); a = map(a, (v, i) => clamp(v + hand[i] * 2)); const one = whole(a); a = map(a, (v, i) => (one.hole[i] ? 1 : v) * step(.15, .5, one.mine[i])); a = map(blur(a, 3), (v) => step(.36, .64, v));
  /* the tones */
  const soft = guided(t, t, 5, .0009 + .006 * o.smooth); t = soft; const wide = blur(t, 46), wa = blur(a, 46); t = map(t, (v, i) => { const m = v - wide[i]; return m > .16 && a[i] > .5 && wa[i] > .4 ? v - (m - .16) * .75 : v; });
  const bins = new Float32Array(512); let n = 0; for (let i = 0; i < N; i += 3) if (a[i] > .6) { bins[Math.min(511, clamp(t[i]) * 512 | 0)]++; n++; } const at = (q) => { let s2 = 0; for (let b = 0; b < 512; b++) { s2 += bins[b]; if (s2 >= n * q) return b / 512; } return 1; }; const lo = at(.025), hi = Math.max(lo + .08, at(.994)); t = map(t, (v) => clamp((v - lo) / (hi - lo))); const ev = even(t, a); t = map(t, (v, i) => v * .58 + ev[i] * .42);
  const g = Math.pow(2, -o.light) * .96; t = map(t, (v) => Math.pow(clamp(v), g)); t = map(t, (v) => clamp(.5 + (v - .5) * o.contrast)); const b1 = blur(t, 5), b2 = blur(t, 16); t = map(t, (v, i) => clamp(v + o.sharp * (.60 * (v - b1[i]) + .32 * (v - b2[i])))); t = map(t, (v) => v > .74 ? .74 + .23 * (1 - Math.exp(-(v - .74) / .23)) : v);
  /* near the outline the tone comes from inside, so the wall never shows */
  const core = blur(map(a, (v, i) => v), 6), c1 = map(core, (v) => step(.80, .97, v)), up = blur(map(t, (v, i) => v * c1[i]), 9), dn = blur(c1, 9); t = map(t, (v, i) => dn[i] > .004 ? v * c1[i] + up[i] / dn[i] * (1 - c1[i]) : v);
  const d = inside(a), im = x.createImageData(W, H); for (let i = 0; i < N; i++) { im.data[i * 4] = 255 * clamp(t[i] * a[i] + 1 - a[i]); im.data[i * 4 + 1] = 255 * clamp(a[i]); im.data[i * 4 + 2] = 255 * d[i]; im.data[i * 4 + 3] = 255; } x.putImageData(im, 0, 0); return c;
};
return { W, H, open, render, place, defaults: () => ({ zoom: 1, x: 0, y: 0, light: 0, contrast: 1.08, sharp: 1, smooth: .3 }) };
})();
