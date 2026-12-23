/* Runs inside the preview. Point at anything to see its outline, click it to change it. Links and buttons do nothing here. */
(() => {
const P = [['name', '#home h1', 'Name'], ['who', '#home .who', 'Position'], ['edu', '#home .edu', 'Education'], ['now', '#now', 'Teaching now'], ['con', '#home .con', 'Contact'], ['say', '#say', 'Font of this line']];
P.forEach(([k, q, t]) => { const e = document.querySelector(q); if (e) { e.dataset.part = k; e.dataset.says = t; } });
const css = document.createElement('style'); css.textContent = '#veil{position:fixed;inset:0;z-index:60;cursor:default}#veil[hidden]{display:none}#veil.on{cursor:pointer}.mark{position:fixed;z-index:61;pointer-events:none;border:2px solid #0E2027;box-shadow:0 0 0 2px #FFD79A;border-radius:4px;opacity:0;transition:opacity .15s}.mark.on{opacity:1}.mark b{position:absolute;left:-2px;bottom:100%;padding:3px 9px;background:#0E2027;color:#fff;font:600 calc(15px*var(--up,1))/1.4 Mona,Arial,sans-serif;white-space:nowrap;border-radius:4px 4px 0 0}.mark.low b{bottom:auto;top:0;left:0;border-radius:2px 0 4px 0}'; document.head.append(css);
const veil = document.createElement('div'), hover = document.createElement('div'), flash = document.createElement('div'); veil.id = 'veil'; veil.setAttribute('aria-hidden', 'true'); hover.className = flash.className = 'mark'; for (const m of [hover, flash]) { m.setAttribute('aria-hidden', 'true'); m.append(document.createElement('b')); } document.body.append(veil, hover, flash);
const seen = (e) => { if (e.checkVisibility && !e.checkVisibility({ visibilityProperty: true, opacityProperty: true })) return null; const r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1 ? r : null; };
const inside = (r, x, y, g = 0) => x >= r.left - g && x <= r.right + g && y >= r.top - g && y <= r.bottom + g;
const smallest = (list, x, y, g) => { let best = null, size = 1 / 0; for (const e of list) { const r = seen(e); if (r && inside(r, x, y, g) && r.width * r.height < size) { best = e; size = r.width * r.height; } } return best; };
const photo = () => { const w = window.World; if (!w || !w.frame) return null; const f = w.frame(); return f && f.width ? { left: f.left, right: f.left + f.width, top: f.bottom - 14 * f.unit, bottom: f.bottom, width: f.width, height: 14 * f.unit } : null; };
const at = (x, y) => { const e = smallest(document.querySelectorAll('[data-part]'), x, y, 5); if (e) { const f = smallest(e.querySelectorAll('[data-f]'), x, y, 3), li = f ? null : smallest(e.querySelectorAll('li'), x, y, 3); return { key: e.dataset.part, says: e.dataset.says, rect: (f || e).getBoundingClientRect(), field: f ? f.dataset.f : '', line: f ? +(f.dataset.i ?? -1) : li ? [...e.querySelectorAll('li')].indexOf(li) : -1 }; }
const p = document.getElementById('home') && photo(); if (p && inside(p, x, y)) { const n = window.World.parked; return { key: { [-1]: 'side-left', 1: 'side-right', 2: 'side-up', [-2]: 'side-down' }[n] || 'photo', says: n ? 'This picture' : 'Your photo', rect: p, field: '', line: -1 }; } return null; };
const put = (m, r, t) => { const g = 5, l = Math.max(2, r.left - g), top = Math.max(2, r.top - g); m.style.left = l + 'px'; m.style.top = top + 'px'; m.style.width = Math.min(innerWidth - 2, r.right + g) - l + 'px'; m.style.height = Math.min(innerHeight - 2, r.bottom + g) - top + 'px'; m.firstChild.textContent = t; m.classList.toggle('low', top < 26 * up); m.classList.add('on'); };
let on = false, timer = 0, up = 1; const send = (m) => parent.postMessage(m, '*');
veil.addEventListener('pointermove', (e) => { const h = at(e.clientX, e.clientY); veil.classList.toggle('on', !!h); if (h) put(hover, h.rect, h.says); else hover.classList.remove('on'); });
veil.addEventListener('pointerleave', () => hover.classList.remove('on'));
veil.addEventListener('click', (e) => { const h = at(e.clientX, e.clientY); send({ edit: h ? h.key : document.getElementById('home') ? 'sky' : '', field: h ? h.field : '', line: h ? h.line : -1 }); });
veil.addEventListener('wheel', (e) => { const p = document.querySelector('.pane'); if (p) p.scrollTop += e.deltaY; }, { passive: true });
/* The course sheet sits above the veil, so its links are stopped here */
document.addEventListener('click', (e) => { if (!on || !e.target.closest) return; if (e.target.closest('dialog') && !e.target.closest('#cx')) { e.preventDefault(); e.stopImmediatePropagation(); send({ edit: e.target.closest('#files') ? 'files' : 'now', field: '', line: -1 }); } }, true);
addEventListener('message', (e) => { if (e.source !== parent) return; const m = e.data || {};
if ('editing' in m) { on = m.editing; veil.hidden = !on; hover.classList.remove('on'); }
if (m.scale) { up = Math.max(1, 1 / m.scale); document.documentElement.style.setProperty('--up', up); }
if (m.show) { const k = m.show; clearTimeout(timer); timer = setTimeout(() => { const el = document.querySelector('[data-part="' + CSS.escape(k) + '"]'), r = k === 'photo' ? photo() : el && seen(el); if (!r) return; put(flash, r, k === 'photo' ? 'Your photo' : el.dataset.says); timer = setTimeout(() => flash.classList.remove('on'), 1500); }, 120); } });
veil.hidden = true;
})();
