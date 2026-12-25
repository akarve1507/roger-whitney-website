/* What the website shows, from what is saved in the admin. The website and the preview in the admin both use this */
window.Live = (() => {
const TYPES = { pdf: 'PDF', image: 'Picture', text: 'Text', link: 'Link' };
const today = () => new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Los_Angeles' }).format(new Date());
const notice = (s) => { const n = s.notice; return n && n.on && (n.text || '').trim() && (!n.until || n.until >= today()) ? n.text : ''; };
const code = (c) => (/^[A-Za-z]+\s*\d+[A-Za-z]?/.exec(c.name || '') || [c.name || ''])[0].trim();
const files = (s) => (s.fileOrder || []).map((k) => s.files[k]).filter((x) => x && !x.hidden && x.url && x.cls === s.course.term + ', ' + code(s.course)).map((x) => ({ title: x.title, kind: x.kind, url: x.url, type: TYPES[x.type] || 'File' }));
const own = (s) => (s.pageOrder || []).filter((k) => { const p = s.pages[k], w = p && (s.sites || {})[p.site]; return p && !p.hidden && p.title && w && w.has.includes('home') && (p.order || []).some((b) => p.blocks[b] && !p.blocks[b].hidden && !(window.Kit && window.Kit.empty(p.blocks[b]))); }).map((k) => ({ ...s.pages[k], id: k, home: s.words.name }));
const of = (s, o) => ({ sky: o.sky, water: o.water, light: o.light, film: o.film, face: s.face, fonts: s.fonts, boxes: Object.entries(s.boxes || {}).filter(([, x]) => !x.hidden).map(([id, x]) => ({ ...x, id })), spots: s.spots || {}, notice: notice(s), words: s.words, course: s.course, parts: s.parts, turn: s.turn, way: s.way || 0, nav: s.nav || 0, icons: s.icons || 0, photoSide: s.photoSide || 0, cv: s.cv < 2 ? s.cv : 0, cedit: s.cedit || {}, ...(s.sch ? { sch: s.sch } : {}), pace: s.pace || {}, again: s.again !== false, loop: s.loop || 0, files: files(s), more: own(s), portrait: s.portrait || 'portrait.jpg', sides: ['left', 'right', 'up', 'down'].map((k) => ({ src: s.sides[k].portrait || k + '.jpg', own: !!s.sides[k].portrait, say: s.sides[k].say })) });
return { of };
})();
