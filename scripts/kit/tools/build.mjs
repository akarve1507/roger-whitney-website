import { transformSync } from 'esbuild';
import { heads, files } from './found.mjs';
import { readFileSync as read, writeFileSync as write, copyFileSync as copy, existsSync, readdirSync, rmSync } from 'node:fs';
const root = new URL('../', import.meta.url).pathname, src = root + 'source/site/', adm = root + 'source/admin/';
const place = JSON.parse(read(root + 'source/website.json', 'utf8'));
const store = place.storage || {}, joined = !!(store.url && store.key), withAdmin = joined || process.argv.includes('--admin');
if (joined && !/^https:\/\/[a-z0-9-]+\.supabase\.co\/?$/.test(store.url) && !process.env.TEST_STORAGE) throw new Error('source/website.json: the storage url looks like https://abcd.supabase.co');
if (joined && /^sb_secret_/.test(store.key)) throw new Error('source/website.json: that is the secret key. Use the publishable key, and replace the secret one in Supabase now');
if (joined && store.key.startsWith('eyJ') && JSON.parse(Buffer.from(store.key.split('.')[1], 'base64url')).role !== 'anon') throw new Error('source/website.json: that key is private. Use the publishable key');
if (joined && !place.address) throw new Error('source/website.json: fill in "address" too');
const settings = joined ? `window.STORAGE=${JSON.stringify({ url: store.url, key: store.key, home: place.address }).replace(/</g, '\\u003c')};` : '';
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
  if (f === 'cloud.js' && !joined) { rmSync(root + f, { force: true }); continue; }
  if (f === 'cloud.js') t = settings + t;
  if (f === 'index.html' && joined) {
    t = swap(t, "for (const s of ['data.js'", "for (const s of ['cloud.js', 'data.js'");
    t = t.replace('<script>', () => `<script>{ const h = location.hash; if (/^#(access_token|error)=/.test(h)) { try { sessionStorage.setItem('whitney-link', h.slice(1)); } catch (e) {} location.replace('#admin'); } }</script>\n<script>`);
  }
  write(root + f, f.endsWith('.html') ? page(t) : t);
}
const extra = existsSync(adm) ? readdirSync(adm) : [];
if (withAdmin) {
  extra.forEach((f) => copy(adm + f, root + f));
  if (joined) write(root + 'admin.html', swap(read(adm + 'admin.html', 'utf8'), '<script src="data.js"></script>', '<script>window.ADMIN_PAGE = true;</script><script src="cloud.js"></script><script src="data.js"></script>'));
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
