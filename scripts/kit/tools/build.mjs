import { transformSync } from 'esbuild';
import { heads, files } from './found.mjs';
import { readFileSync as read, writeFileSync as write, copyFileSync as copy, existsSync, readdirSync, rmSync } from 'node:fs';
const root = new URL('../', import.meta.url).pathname, src = root + 'source/site/', adm = root + 'source/admin/', withAdmin = process.argv.includes('--admin');
const place = JSON.parse(read(root + 'source/website.json', 'utf8'));
const swap = (t, a, b) => { if (!t.includes(a)) throw new Error('Not found: ' + a.slice(0, 60)); return t.replace(a, () => b); };
const pack = (t, loader) => transformSync(t, { loader, minifyWhitespace: true, minifySyntax: true, charset: 'utf8', legalComments: 'inline' }).code.trim();
const shader = (t) => t.replace(/\/\*(?!!)[\s\S]*?\*\//g, '').replace(/^[ \t]*\/\/[^\n]*\n/gm, '');
const page = (t) => t.replace(/(<style[^>]*>)([\s\S]*?)(<\/style>)/g, (_, a, b, c) => a + pack(b, 'css') + c)
  .replace(/(<script(?![^>]*(?:src=|json))[^>]*>)([\s\S]*?)(<\/script>)/g, (_, a, b, c) => a + pack(b, 'js') + c)
  .replace(/<!--[\s\S]*?-->\s*/g, '');
for (const f of readdirSync(src)) {
  let t = read(src + f, 'utf8');
  if (f.endsWith('.js')) { t = pack(t, 'js'); if (f === 'world.js') t = shader(t); t += '\n'; }
  if (f === 'index.html') {
    t = heads(t, place);
    t = swap(t, 'e.src = s;', "e.src = s + '?v=" + Math.floor(Date.now() / 1000) + "';");
    if (!withAdmin) t = swap(swap(t, "const admin = () => location.hash === '#admin'", 'const admin = () => false'), "if (location.hash !== '#admin') ", '');
  }
  write(root + f, f.endsWith('.html') ? page(t) : t);
}
const extra = existsSync(adm) ? readdirSync(adm) : [];
if (withAdmin) {
  extra.forEach((f) => copy(adm + f, root + f));
  let h = read(src + 'index.html', 'utf8');
  h = swap(h, '<html lang="en">', '<html lang="en" data-admin>');
  h = swap(h, "<script>if (location.hash !== '#admin') document.documentElement.className = 'hold';</script>\n", '');
  const s = h.lastIndexOf('</style>'); h = h.slice(0, s) + '.preview header{display:none}\n' + h.slice(s);
  const a = h.indexOf('<script>\n{ const admin'), b = h.indexOf('</script>', a) + 9;
  h = h.slice(0, a) + ['data', 'rule', 'three.min', 'world', 'kit', 'edit', 'site'].map((n) => `<script src="${n}.js"></script>`).join('') + h.slice(b);
  write(root + 'home.html', h);
} else [...extra, 'home.html'].forEach((f) => rmSync(root + f, { force: true }));
for (const [f, t] of Object.entries(files(place, read(root + 'data.js', 'utf8'), JSON.parse(read(root + 'files/c/map.json', 'utf8'))))) t === null ? rmSync(root + f, { force: true }) : write(root + f, t);
console.log('Website built' + (withAdmin ? ' with the admin' : ''));
