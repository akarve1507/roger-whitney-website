/* The Remmel-Whitney rule: number the cells of the second shape row by row, right to left.
   Add the numbers to the first shape in order. The next number in a row lands strictly right and weakly above;
   the number one row down lands strictly below and weakly left. Every filling that survives is one term. */
window.expand = (mu, la) => {
const at = [], num = []; let n = 0; la.forEach((len, r) => { num[r] = []; for (let c = len - 1; c >= 0; c--) { num[r][c] = n; at[n++] = [r, c]; } });
const out = [], put = [], sh = [...mu];
const go = (k) => { if (k === n) { out.push({ shape: [...sh], cells: put.map((p) => [...p]) }); return; }
const [r, c] = at[k], prev = c + 1 < la[r] ? put[num[r][c + 1]] : null, above = r > 0 ? put[num[r - 1][c]] : null;
for (let i = 0; i <= sh.length; i++) { const len = sh[i] || 0; if (i > 0 && sh[i - 1] <= len) continue; if (prev && !(len > prev[1] && i <= prev[0])) continue; if (above && !(i > above[0] && len <= above[1])) continue;
const fresh = i === sh.length; if (fresh) sh.push(1); else sh[i]++; put[k] = [i, len]; go(k + 1); if (fresh) sh.pop(); else sh[i]--; } put.length = k; };
go(0); return out; };
