// Traditional patterns, tone on tone, behind the thing: paths in 200 x 100 units, each under 200 steps.
const WEAVE = {
  1: () => { const o = []; for (let j = 0; j < 9; j++) for (let i = 0; i < 6; i++) for (const r of [19, 11]) { const x = i * 40 + (j % 2) * 20, y = 10 + j * 12, k = r * 0.55; o.push(`M${x - r} ${y}C${x - r} ${y - k} ${x - k} ${y - r} ${x} ${y - r}C${x + k} ${y - r} ${x + r} ${y - k} ${x + r} ${y}`); } return o; },
  2: () => { const o = [], r = 14; for (let i = 0; i < 11; i++) for (let j = 0; j < 6; j++) { const x = i * 20, y = j * 20, k = r * 0.55; o.push(`M${x - r} ${y}C${x - r} ${y - k} ${x - k} ${y - r} ${x} ${y - r}C${x + k} ${y - r} ${x + r} ${y - k} ${x + r} ${y}C${x + r} ${y + k} ${x + k} ${y + r} ${x} ${y + r}C${x - k} ${y + r} ${x - r} ${y + k} ${x - r} ${y}`); } return o; },
  3: () => [...Array(18)].map((_, i) => { const a = i * Math.PI / 9, b = a + Math.PI / 18, p = t => (100 + Math.cos(t) * 125).toFixed(1) + " " + (46 + Math.sin(t) * 125).toFixed(1); return `M100 46L${p(a)}L${p(b)}Z`; }),
  4: () => [...Array(14)].map((_, i) => `M${i * 15} 0L${i * 15 + 6} 0L${i * 15 + 6} 100L${i * 15} 100Z`),
  5: () => { const o = []; for (let j = 0; j < 7; j++) for (let i = 0; i < 11; i++) { const x = i * 20 - (j % 2) * 10, y = j * 16; o.push(`M${x} ${y + 16}L${x + 10} ${y}L${x + 20} ${y + 16}Z`); } return o; },
  6: () => { const o = []; for (let j = 0; j < 13; j++) for (let i = 0; i < 13; i++) { const x = i * 16 + (j % 2) * 8, y = j * 8 + 2; o.push(`M${x - 2} ${y}L${x} ${y - 2}L${x + 2} ${y}L${x} ${y + 2}Z`); } return o; },
  7: () => [...Array(10)].map((_, j) => { let d = `M0 ${j * 11 + 3}`; for (let i = 0; i < 10; i++) d += `Q${i * 20 + 10} ${j * 11 + 3 + (i % 2 ? 7 : -7)} ${i * 20 + 20} ${j * 11 + 3}`; return d; }),
};
const LINED = [1, 2, 7];
const weave = k => { const out = []; let n = 999; for (const d of WEAVE[k]()) { const m = d.match(/[A-Z]/g).length; if (n + m > 190) { out.push(d); n = m; } else { out[out.length - 1] += d; n += m; } } return out; };
