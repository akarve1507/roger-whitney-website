/* The look can change by itself: shuffled, or his own combinations in turn. The same moment always gives the same look, everywhere */
window.Mix = (() => {
const N = { sky: 7, film: 10, light: 5, water: 4, turn: 6 }, visit = Math.floor(Math.random() * 1e6), clock = new Intl.DateTimeFormat('en-US', { timeZone: 'America/Los_Angeles', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', hourCycle: 'h23' });
const slot = (every, t) => { if (every === 'visit') return visit; const p = {}; clock.formatToParts(t).forEach((x) => { p[x.type] = +x.value; }); if (every === 'month') return p.year * 12 + p.month; const day = Date.UTC(p.year, p.month - 1, p.day) / 864e5; return every === 'hours' ? day * 12 + Math.floor(p.hour / 2) : every === 'week' ? Math.floor((day + 3) / 7) : day; };
const rnd = (a) => () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
/* Every choice gets its turn before one comes back, and the same one never comes twice in a row */
const order = (n, round, salt) => { const f = rnd(round * 7919 + salt * 104729), l = [...Array(n).keys()]; for (let i = n - 1; i > 0; i--) { const j = Math.floor(f() * (i + 1)); [l[i], l[j]] = [l[j], l[i]]; } return l; };
const pick = (n, k, salt) => { const round = Math.floor(k / n), l = order(n, round, salt); if (l[0] === order(n, round - 1, salt)[n - 1]) [l[0], l[1]] = [l[1], l[0]]; return l[((k % n) + n) % n]; };
const look = (s, t, ahead = 0) => { const o = {}; for (const k in N) o[k] = s[k] || 0; const m = s.mix; if (!m || !m.on) return o; const k = slot(m.every, t) + ahead; if (m.how === 1) { const l = m.items || []; if (l.length) { const x = l[((k % l.length) + l.length) % l.length]; for (const q in N) o[q] = x[q] || 0; } return o; } Object.keys(N).forEach((q, n) => { if (m.parts[q] !== false) o[q] = pick(N[q], k, n + 1); }); return o; };
const next = (every, t) => { if (every === 'visit') return null; const a = slot(every, t); let x = Math.floor(t / 36e5) * 36e5; for (let n = 0; n < 800; n++) { x += 36e5; if (slot(every, x) !== a) return x; } return null; };
return { N, look, next, slot };
})();
