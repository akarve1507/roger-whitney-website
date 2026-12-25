/* One page made of blocks. Each block is one pane of glass; the names at the side, or Next, bring the others. */
(() => {
const $ = (s) => document.getElementById(s), el = (t, p = {}, ...k) => { const e = Object.assign(document.createElement(t), p); e.append(...k); return e; };
const SKY = ['dawn', 'mist', 'sunset', 'mountains', 'night', 'day', 'now'], KINDS = ['Georgia, serif', 'Arial, sans-serif', 'cursive', 'Georgia, serif', 'monospace'];
let page = null, at = 0, fonts = {}; const got = new Set();
const good = (u) => typeof u === 'string' && /^(https?:\/\/|mailto:|\/_blob\/|blob:)/i.test(u.trim());
const f = (e, name, i) => { e.dataset.f = name; if (i != null) e.dataset.i = i; return e; };
/* A web address in the text becomes a link */
const words = (t) => t.split(/(https?:\/\/[^\s]+[^\s.,;:!?)])/).map((x, i) => i % 2 ? el('a', { href: x, target: '_blank', rel: 'noopener', textContent: x.replace(/^https?:\/\/(www\.)?/, '').replace(/\/$/, '') }) : x);
const paras = (t) => (t || '').split(/\n\s*\n/).map((x) => x.trim()).filter(Boolean).map((x) => f(el('p', {}, ...x.split('\n').flatMap((l, i) => [...(i ? [el('br')] : []), ...words(l)])), 'text'));
const pic = (p) => { const i = el('img', { src: p.src, alt: p.alt || '' }); i.style.objectPosition = (p.x ?? 50) + '% ' + (p.y ?? 50) + '%'; return i; };
const head = (b) => b.heading ? [f(el('h2', { textContent: b.heading }), 'heading')] : [], items = (b) => (b.items || []).map((x, i) => [x, i]);
const MAKE = {
text: (b) => [...head(b), ...paras(b.text)],
photo: (b) => { const t = el('div', {}, ...head(b), ...paras(b.text)), has = b.photo && good(b.photo.src); return has ? [el('div', { className: 'duo ' + (b.side || 'left') }, f(el('figure', {}, pic(b.photo)), 'photo'), t)] : [t]; },
photos: (b) => [...head(b), el('div', { className: 'pics' }, ...items(b).filter(([x]) => good(x.src)).map(([x, i]) => f(el('figure', {}, pic(x), ...(x.caption ? [el('figcaption', { textContent: x.caption })] : [])), 'items', i)))],
list: (b) => [...head(b), el('ul', { className: 'rows' }, ...items(b).filter(([x]) => x.title || x.detail).map(([x, i]) => f(el('li', {}, el('b', {}, good(x.link) ? el('a', { href: x.link, target: '_blank', rel: 'noopener', textContent: x.title }) : x.title || ''), el('span', { textContent: x.year || '' }), ...(x.detail ? [el('span', { className: 'd', textContent: x.detail })] : [])), 'items', i)))],
quote: (b) => [...(b.text ? [f(el('blockquote', { textContent: '“' + b.text.trim().replace(/^["“]|["”]$/g, '') + '”' }), 'text')] : []), ...(b.who ? [f(el('p', { textContent: b.who }), 'who')] : [])],
links: (b) => [...head(b), ...paras(b.text), el('div', { className: 'go' }, ...items(b).filter(([x]) => x.label && good(x.link)).map(([x, i]) => f(el('a', { href: x.link, target: '_blank', rel: 'noopener', textContent: x.label }), 'items', i)))]
};
const NAME = { text: 'Text', photo: 'Photo and text', photos: 'Photos', list: 'List', quote: 'Quote', links: 'Buttons' };
const stack = (v) => '"' + v[0].replace(/["\\]/g, '') + '", ' + KINDS[v[1]];
const wear = (e, v) => { for (const k of ['--fh', '--fb']) if (v) e.style.setProperty(k, stack(v)); else e.style.removeProperty(k); if (v && !got.has(v[0])) { got.add(v[0]); document.head.append(el('link', { rel: 'stylesheet', href: 'https://fonts.googleapis.com/css2?family=' + encodeURIComponent(v[0]).replace(/%20/g, '+') + ':wght@' + v[2] + '&display=swap' })); } };
const blocks = () => page ? page.order.map((id) => [id, page.blocks[id]]).filter(([, b]) => b && !b.hidden) : [];
const draw = (keep) => { const l = blocks(), y = $('pane').scrollTop; at = Math.max(0, Math.min(l.length - 1, at)); document.title = page.title || 'New page'; $('side').querySelector('h1').textContent = page.title || 'New page'; $('intro').textContent = page.intro || ''; $('intro').hidden = !page.intro; $('back').textContent = page.home || 'Roger Whitney';
const had = $('list').contains(document.activeElement); $('list').replaceChildren(...l.map(([id, b], n) => { const x = el('button', { type: 'button', textContent: b.heading || (b.type === 'quote' && b.text ? b.text.slice(0, 40) + (b.text.length > 40 ? '…' : '') : NAME[b.type]), onclick: () => { at = n; draw(); } }); x.dataset.part = 'block:' + id; x.dataset.says = NAME[b.type]; if (n === at) x.setAttribute('aria-current', 'true'); return x; })); { const c = $('list').querySelector('[aria-current]'); if (c) { c.scrollIntoView({ block: 'nearest' }); if (had) c.focus(); } } $('list').hidden = l.length < 2;
$('turn').hidden = l.length < 2; $('count').textContent = at + 1 + ' of ' + l.length; $('prev').disabled = !at; $('next').disabled = at >= l.length - 1;
const p = $('pane'); wear(document.body, fonts['p:' + page.id] || fonts.pages || fonts.all); if (!l.length) { p.replaceChildren(el('p', { className: 'wait', textContent: page.order.length ? 'Everything on this page is hidden.' : 'This page is ready for its first block.' })); delete p.dataset.part; wear(p, null); return; }
const [id, b] = l[at], made = MAKE[b.type] ? MAKE[b.type](b) : []; p.replaceChildren(el('div', {}, ...made)); if (!p.textContent.trim() && !p.querySelector('img')) p.replaceChildren(el('p', { className: 'wait', textContent: 'Fill in this block and it shows here.' })); p.dataset.part = 'block:' + id; p.dataset.says = NAME[b.type]; p.style.setProperty('--z', [.86, 1, 1.24][b.size ?? 1]); wear(p, fonts['b:' + id]); p.scrollTop = keep ? y : 0; };
$('back').onclick = () => parent.postMessage({ go: 'home' }, '*'); $('prev').onclick = () => { at--; draw(); }; $('next').onclick = () => { at++; draw(); }; addEventListener('keydown', (e) => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d && page) { at += d; draw(); } });
addEventListener('message', (e) => { if (e.source !== parent) return; const m = e.data || {}; if (m.face != null) document.body.dataset.face = m.face; if (m.fonts) fonts = m.fonts; if (m.sky != null) { $('sky').style.backgroundImage = 'url(sky/' + (m.sky === 6 ? 'day' : SKY[m.sky]) + '-big.jpg)'; document.body.classList.toggle('dark', [2, 3, 4].includes(m.sky)); }
if (m.page) { const same = page && page.id === m.page.id; if (!same) at = 0; page = m.page; document.body.classList.toggle('site', !!m.page.back); } if (m.block) { const n = blocks().findIndex(([id]) => id === m.block); if (n >= 0) at = n; } if (page && (m.page || m.block || m.fonts || m.face != null)) draw(!m.block); });
parent.postMessage({ home: 'ready' }, '*');
})();
