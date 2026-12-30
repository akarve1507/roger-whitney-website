/* Connects the website and the admin to Supabase. The address and the publishable key come from source/website.json.
   It offers the same calls the admin already uses: db.doc(path).get() and .set(), db.collection(path), assets.upload(blob) */
(() => {
const S = window.STORAGE; if (!S || !S.url || (window.claude && window.claude.use)) return;
const base = S.url.replace(/\/+$/, ''), KEPT = 'whitney-session', admin = !!window.ADMIN_PAGE;
let session = null; if (admin) try { session = JSON.parse(localStorage.getItem(KEPT)); } catch (e) {}
const keep = (s) => { session = s; try { if (s) localStorage.setItem(KEPT, JSON.stringify(s)); else localStorage.removeItem(KEPT); } catch (e) {} };
const from = (t) => ({ access: t.access_token, refresh: t.refresh_token, until: Date.now() + (+t.expires_in || 3600) * 1000 });
const ask = async (path, o = {}) => {
  const r = await fetch(base + path, { ...o, headers: { apikey: S.key, ...(o.body && !(o.body instanceof Blob) ? { 'Content-Type': 'application/json' } : {}), ...o.headers }, cache: 'no-store' });
  const t = await r.text(); let j = null; try { j = t ? JSON.parse(t) : null; } catch (e) {}
  if (!r.ok) throw Object.assign(new Error((j && (j.msg || j.message || j.error_description)) || 'Error ' + r.status), { status: r.status });
  return j;
};
let renewing = null;
const token = async () => {
  if (!session) return null;
  if (session.until - Date.now() > 60000) return session.access;
  renewing = renewing || ask('/auth/v1/token?grant_type=refresh_token', { method: 'POST', body: JSON.stringify({ refresh_token: session.refresh }) }).then((t) => keep(from(t)), (e) => { if (e.status >= 400 && e.status < 500) { keep(null); door(); } throw e; }).finally(() => { renewing = null; });
  await renewing; return session.access;
};
const signed = async (path, o = {}) => { const t = await token(); return ask(path, { ...o, headers: { ...(t ? { Authorization: 'Bearer ' + t } : {}), ...o.headers } }); };
const snap = (path, v) => ({ id: path.split('/').pop(), exists: v !== undefined, data: () => v, metadata: { fromCache: false } });
const db = {
  doc: (path) => {
    const get = async () => { const l = await signed('/rest/v1/items?select=data&path=eq.' + encodeURIComponent(path)); return snap(path, l && l[0] ? l[0].data : undefined); };
    return {
      get,
      set: (data) => signed('/rest/v1/items?on_conflict=path', { method: 'POST', headers: { Prefer: 'resolution=merge-duplicates,return=minimal' }, body: JSON.stringify({ path, data, changed: new Date().toISOString() }) }),
      onSnapshot: (tell) => { let last; const look = async () => { try { const s = await get(), j = JSON.stringify(s.data()); if (j !== last) { last = j; tell(s); } } catch (e) {} }, back = () => { if (!document.hidden) look(); }; look(); document.addEventListener('visibilitychange', back); return () => document.removeEventListener('visibilitychange', back); }
    };
  },
  collection: (path) => { let order = '', most = 1000; const q = { orderBy: (k, way) => { order = '&order=data->' + k + (way === 'desc' ? '.desc' : '.asc'); return q; }, limit: (n) => { most = n; return q; }, get: async () => ({ docs: (await signed('/rest/v1/items?select=path,data&path=like.' + encodeURIComponent(path + '/*') + order + '&limit=' + most)).map((x) => snap(x.path, x.data)) }) }; return q; }
};
const assets = { upload: async (blob) => { const kind = (/^[a-z]+\/([a-z0-9]+)/.exec(blob.type) || [, 'file'])[1], id = Date.now().toString(36) + Math.random().toString(36).slice(2, 8) + '.' + kind; await signed('/storage/v1/object/website/' + id, { method: 'POST', body: blob, headers: { 'Content-Type': blob.type || 'application/octet-stream', 'Cache-Control': 'max-age=31536000' } }); return { id, href: base + '/storage/v1/object/public/website/' + id }; } };

/* The sign-in page. It covers the admin until someone who may change the website has signed in */
let resolve, opened = new Promise((ok) => { resolve = ok; });
const el = (t, p = {}, ...k) => { const e = Object.assign(document.createElement(t), p); e.append(...k); return e; };
const plain = (e) => !e.status ? 'There is no connection. Check the internet and try again.' : e.status === 429 ? 'Too many tries. Wait a few minutes and try again.' : /invalid login/i.test(e.message) ? 'That email and password do not match. Try again.' : /password/i.test(e.message) ? e.message : 'It did not work. Try again in a minute.';
function door(mode = 'in', note = '') {
  const old = document.getElementById('door9'); if (old) old.remove();
  const say = el('p', { id: 'say9', textContent: note }); say.setAttribute('aria-live', 'polite');
  const mail = el('input', { type: 'email', id: 'mail9', autocomplete: 'username', required: true }), pass = el('input', { type: 'password', id: 'pass9', autocomplete: mode === 'new' ? 'new-password' : 'current-password', required: true, minLength: mode === 'new' ? 10 : 1 });
  const go = el('button', { type: 'submit', textContent: mode === 'new' ? 'Save my password' : 'Sign in' });
  const form = el('form', {}, el('h1', { textContent: mode === 'new' ? 'Choose a password' : 'Sign in' }), ...(mode === 'new' ? [] : [el('label', { htmlFor: 'mail9', textContent: 'Email' }), mail]), el('label', { htmlFor: 'pass9', textContent: mode === 'new' ? 'New password, 10 characters or more' : 'Password' }), pass, say, go);
  form.onsubmit = async (e) => { e.preventDefault(); go.disabled = true; say.textContent = 'One moment'; try {
    if (mode === 'new') await signed('/auth/v1/user', { method: 'PUT', body: JSON.stringify({ password: pass.value }) });
    else keep(from(await ask('/auth/v1/token?grant_type=password', { method: 'POST', body: JSON.stringify({ email: mail.value.trim(), password: pass.value }) })));
    if (await signed('/rest/v1/rpc/can_edit', { method: 'POST', body: '{}' })) { location.reload(); return; }
    keep(null); say.textContent = 'This email cannot change the website.';
  } catch (x) { say.textContent = plain(x); } go.disabled = false; };
  const forgot = el('button', { type: 'button', className: 'link', textContent: 'I forgot my password' });
  forgot.onclick = async () => { if (!mail.reportValidity()) return; forgot.disabled = true; say.textContent = 'One moment'; try { await ask('/auth/v1/recover?redirect_to=' + encodeURIComponent(S.home), { method: 'POST', body: JSON.stringify({ email: mail.value.trim() }) }); say.textContent = 'If this email can sign in, a link is on its way. Open it on this computer.'; } catch (x) { say.textContent = plain(x); } forgot.disabled = false; };
  if (mode === 'in') form.append(forgot);
  const box = el('div', { id: 'door9' }, el('style', { textContent: '#door9{position:fixed;inset:0;z-index:99999;display:grid;place-items:center;overflow:auto;padding:20px;background:#B9CDD3;color:#0E2027;font:18px/1.45 Mona,Arial,sans-serif}#door9 form{display:grid;gap:8px;width:min(420px,100%);box-sizing:border-box;background:#F7F6F1;padding:34px 30px;border-radius:8px}#door9 h1{font:400 38px/1.1 Marcellus,Georgia,serif;margin:0 0 12px}#door9 input{font:inherit;height:52px;padding:0 14px;border:1.5px solid #5F7177;border-radius:4px;background:#fff;color:#0E2027;margin-bottom:8px;min-width:0}#door9 button{font:inherit;font-weight:500;min-height:52px;border:0;border-radius:4px;background:#0E2027;color:#fff;cursor:pointer}#door9 .link{background:none;color:#0E2027;text-decoration:underline;text-underline-offset:4px}#door9 :focus-visible{outline:3px solid #1B6B5F;outline-offset:2px}#say9{min-height:26px;margin:0}' }), form);
  document.body.append(box); (mode === 'new' ? pass : mail).focus();
}
window.claude = { use: async (n) => { if (n === 'downloads') return null; if (admin) await opened; return n === 'db' ? db : n === 'assets' && admin ? assets : null; } };
if (!admin) return;
const out = () => { const b = [...document.querySelectorAll('#side button')].find((x) => x.textContent.trim() === 'Larger text'); if (!b || document.getElementById('out9')) return; const c = el('button', { type: 'button', id: 'out9', className: b.className, textContent: 'Sign out' }); c.onclick = async () => { try { await signed('/auth/v1/logout', { method: 'POST' }); } catch (e) {} keep(null); location.reload(); }; b.after(c); };
const begin = async () => {
  let link = null; try { link = sessionStorage.getItem('whitney-link'); sessionStorage.removeItem('whitney-link'); } catch (e) {}
  if (link) { const q = new URLSearchParams(link); if (q.get('access_token')) { keep(from(Object.fromEntries(q))); door('new'); return; } door('in', 'That link is too old. Press "I forgot my password" for a new one.'); return; }
  if (!session) { door(); return; }
  try { if (await signed('/rest/v1/rpc/can_edit', { method: 'POST', body: '{}' })) { resolve(); out(); return; } keep(null); door('in', 'This email cannot change the website.'); } catch (e) { if (!document.getElementById('door9')) door('in', plain(e)); }
};
document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', begin) : begin();
})();
