// Japanese place names as flash cards, drawn like a station name board.
// All at once: the name in kanji, how it is read, what each piece means and the story of the place. A tap brings another name. The tabs at the bottom keep to 1 kind of place.
// About 22,000 names lie in the person's own GitHub repo, 8 in a file, numbered within their kind: s station, p prefecture, c city, w quarter, n nature, t famous site.
// index.json {num: {kind: [a, b, c]}}: the names 1..a have a story written by hand, a+1..b are the big cities, b+1..c the rest.
// A station also has u: its lines [[line, stop, color, letter, name]]. l/<line>.json {n, r, c: official color ("" if none is known), y: letter, o: 1 for a loop, s: [[id, kanji, romaji, number, [colors of the other lines]]]}.
// The card keeps in m only what the map shows: the line, its two ends and the stops nearby.
// A name: {n: {w: word, k: kana, r: romaji, h: Han Viet}, k: kind, l: {j: kind in Japanese, f: in French, r: region}, f: note on the origin, p: pieces [kanji, reading, Han Viet, French, [other names]], c: the story, a: its picture, q: names that share a kanji}
const SRC = "https://raw.githubusercontent.com/tw9b9c8bpn-code/kanji-catalog/main/names/";
const P = (light, dark) => ({ light, dark });
// The print's inks. In dark mode the bright ones are turned down, so that nothing glares at night.
const INKS = { C: P("#F7EACD", "#83785F"), N: P("#1F3448", "#182938"), D: P("#14222F", "#0F1A24"), R: P("#C94F2F", "#9C3E26"), B: P("#4D7E99", "#3B6176"), L: P("#A3C1C4", "#566B6E"), G: P("#4B7058", "#385543"), Y: P("#E3A63F", "#AE7F31"), P: P("#EBAA9C", "#A97A70"), S: P("#DDC294", "#776950"), W: P("#FFFAEE", "#AAA18C"),
  c: P("#EFDDB4", "#786D55"), n: P("#284460", "#1F354B"), d: P("#1B2E3E", "#152430"), r: P("#D45E3D", "#A84B31"), b: P("#5887A3", "#446A80"), l: P("#B1CCCF", "#5F7679"), g: P("#557C63", "#415F4C"), y: P("#EAB557", "#B98D42"), p: P("#F0B9AD", "#B4867C"), s: P("#E4CDA2", "#807157") };
// 1 color for each kind of place: station, prefecture, city, quarter, nature, famous site.
const BAND = { s: P("#0B6B52", "#0B5A46"), p: P("#A8321F", "#8A2C1D"), c: P("#1F3F73", "#254A85"), w: P("#8A5200", "#704403"), n: P("#2A6385", "#24556F"), t: P("#6A3D7C", "#5C3670") };
const BOARD = P("#F7F5EE", "#12181F"), INK = P("#16212E", "#EDE8DC"), SOFT = P("#4C5866", "#A9AFB5"), ON = "#FFFFFF";
const FIRST = {"id":"s1","n":{"w":"新御徒町","k":"しんおかちまち","r":"Shin-okachimachi","h":"tân ngự đồ đinh"},"k":"s","l":{"j":"駅","f":"gare","r":"Tokyo"},"f":"","p":[["新","shin","tân","nouveau",["新宿","新橋"]],["御徒","okachi","ngự đồ","soldat à pied",["御茶ノ水","御成門"]],["町","machi","đinh","ville, quartier",["有楽町","浜松町"]]],"c":"Les okachi gardaient le shogun à pied : leur rang ne leur permettait pas d'aller à cheval.","a":"samurai","q":["s1314","s1311","s1889","s512","w5","t27"],"u":[["99301",10,"#CE045B","E","大江戸線"],["99309",1,"#FF3540","","つくばエクスプレス"]],"g":[["M143 87L233 87L233 113L143 113M13 31L121 31L121 54L13 54M11 127L121 127L121 151L11 151M10 85L123 85L123 108L10 108M182 98L210 98L210 232L182 232M53 9L81 9L81 42L53 42M53 107L81 107L81 232L53 232M130 26L163 36Q163 39 157 40L157 110Q157 124 156 140Q155 156 151 172Q147 189 140 205Q132 220 120 233Q118 230 115 226Q111 222 107 219Q103 215 99 214Q110 203 116 190Q122 177 125 163Q128 150 129 136Q130 122 130 110M208 10L231 31Q219 36 205 41Q190 45 175 49Q160 52 146 55Q145 50 143 44Q140 37 137 33Q150 30 163 27Q177 23 188 18Q200 14 208 10M79 152Q82 153 87 157Q92 161 98 165Q103 170 108 174Q113 177 115 179L98 200Q96 196 91 191Q87 186 81 181Q76 176 72 172Q67 167 63 164M25 58L47 53Q50 59 53 67Q55 75 56 81L32 88Q32 82 30 73Q28 65 25 58M84 52L110 57Q107 66 104 73Q101 81 98 86L75 81Q77 77 78 72Q80 67 82 62Q84 57 84 52M53 141L73 148Q68 161 60 174Q51 187 42 199Q32 210 23 218Q19 213 14 207Q8 201 4 197Q13 191 23 182Q32 173 40 162Q48 151 53 141"],["M163 25L217 25L217 50L189 50L189 233L163 233M204 25L229 25L229 172Q229 180 228 186Q226 192 222 195Q217 198 212 200Q207 201 199 200Q198 195 196 187Q194 179 191 174Q195 174 198 174Q200 174 201 174Q204 174 204 171M86 7L111 12Q107 32 100 51Q92 70 84 82Q82 80 78 78Q74 75 69 73Q65 71 62 69Q71 58 77 41Q83 24 86 7M91 31L157 31L157 57L83 57M71 86L157 86L157 112L71 112M120 133L156 133L156 157L120 157M74 125L96 125L96 201L74 206M63 195Q75 194 91 192Q106 190 124 188Q141 186 159 184L160 208Q144 210 128 213Q111 215 96 217Q82 219 69 221M108 42L133 42L133 198L108 202M44 7L70 17Q60 32 46 48Q32 64 19 75Q17 72 15 68Q12 64 9 60Q7 56 4 53Q12 47 20 39Q27 31 34 23Q40 15 44 7M48 58L73 67Q66 81 57 96Q48 111 38 125Q28 138 18 148Q17 145 14 140Q11 135 8 130Q5 125 3 122Q15 110 28 93Q40 76 48 58M32 110L58 84L58 84L58 233L32 233"],["M80 85L233 85L233 110L80 110M92 35L222 35L222 59L92 59M157 139L223 139L223 164L157 164M144 108L172 108L172 212L144 201M142 7L170 7L170 101L142 101M117 158Q121 173 129 181Q136 190 146 195Q155 200 166 202Q178 204 190 204Q193 204 199 204Q205 204 212 204Q219 204 225 203Q232 203 236 203Q234 206 232 211Q230 216 229 221Q228 226 227 229L218 229L188 229Q171 229 157 227Q143 224 131 217Q120 210 110 198Q101 186 95 166M95 127L123 129Q120 163 112 189Q104 216 88 233Q86 231 82 227Q78 224 73 221Q69 217 66 215Q80 201 87 178Q93 155 95 127M58 59L83 68Q75 83 65 97Q54 112 42 125Q31 138 19 148Q18 144 15 139Q12 134 9 129Q6 124 4 121Q14 113 24 103Q34 94 43 82Q51 71 58 59M53 7L79 18Q71 28 62 39Q52 49 42 59Q31 69 21 76Q19 73 16 70Q14 66 11 62Q8 58 6 55Q15 49 24 41Q33 33 40 24Q48 15 53 7M38 111L62 86L65 87L65 233L38 233"],["M32 18L122 18L122 188L32 188L32 163L97 163L97 43L32 43M16 18L40 18L40 206L16 206M29 89L109 89L109 114L29 114M127 34L234 34L234 62L127 62M174 47L203 47L203 199Q203 211 200 218Q197 224 190 228Q182 231 170 232Q159 233 142 233Q142 228 140 223Q138 218 137 213Q135 208 132 204Q140 204 147 204Q154 204 159 204Q165 204 167 204Q171 204 172 203Q174 202 174 199M57 32L79 32L79 173L57 173"]],"s":[["S","M0 0L200 0L200 100L0 100Z"],["R","M62 46C62 25 79 8 100 8C121 8 138 25 138 46C138 67 121 84 100 84C79 84 62 67 62 46Z"],["W","M-7.4 54L35.4 54Q38 54 38 56.6Q38 59.2 35.4 59.2L-7.4 59.2Q-10 59.2 -10 56.6Q-10 54 -7.4 54Z"],["W","M-7.4 59L47.4 59Q50 59 50 61.6Q50 64.2 47.4 64.2L-7.4 64.2Q-10 64.2 -10 61.6Q-10 59 -7.4 59Z"],["W","M-7.4 64L25.4 64Q28 64 28 66.6Q28 69.2 25.4 69.2L-7.4 69.2Q-10 69.2 -10 66.6Q-10 64 -7.4 64Z"],["W","M158.6 20L213.4 20Q216 20 216 22.6Q216 25.2 213.4 25.2L158.6 25.2Q156 25.2 156 22.6Q156 20 158.6 20Z"],["W","M148.6 25L207.4 25Q210 25 210 27.6Q210 30.2 207.4 30.2L148.6 30.2Q146 30.2 146 27.6Q146 25 148.6 25Z"],["W","M166.6 30L221.4 30Q224 30 224 32.6Q224 35.2 221.4 35.2L166.6 35.2Q164 35.2 164 32.6Q164 30 166.6 30Z"],["B","M62 100C62 72 80 65 100 65C120 65 138 72 138 100Z"],["S","M98 54L102 54Q106 54 106 58L106 64Q106 68 102 68L98 68Q94 68 94 64L94 58Q94 54 98 54Z"],["S","M81 42C81 31.5 89.5 23 100 23C110.5 23 119 31.5 119 42C119 52.5 110.5 61 100 61C89.5 61 81 52.5 81 42Z"],["D","M92.1 42C92.1 41.3 92.6 40.7 93.4 40.7C94.1 40.7 94.6 41.3 94.6 42C94.6 42.7 94.1 43.3 93.4 43.3C92.6 43.3 92.1 42.7 92.1 42Z"],["D","M105.4 42C105.4 41.3 105.9 40.7 106.7 40.7C107.4 40.7 108 41.3 108 42C108 42.7 107.4 43.3 106.7 43.3C105.9 43.3 105.4 42.7 105.4 42Z"],["P","M85.8 48.8C85.8 47.7 87.2 46.8 89 46.8C90.8 46.8 92.2 47.7 92.2 48.8C92.2 50 90.8 50.9 89 50.9C87.2 50.9 85.8 50 85.8 48.8Z"],["P","M107.8 48.8C107.8 47.7 109.2 46.8 111 46.8C112.8 46.8 114.3 47.7 114.3 48.8C114.3 50 112.8 50.9 111 50.9C109.2 50.9 107.8 50 107.8 48.8Z"],["R","M95.3 50Q100 54.4 104.8 50",1.3],["D","M80 42C76 14 124 14 120 42C116 32 108 29 100 31C92 29 84 32 80 42Z"],["B","M87 28Q92 22 100 21.5",1.5],["D","M99 8L101 8Q105 8 105 12L105 18Q105 22 101 22L99 22Q95 22 95 18L95 12Q95 8 99 8Z"],["W","M88 64L106 84M112 64L94 84",4],["N","M76 86L124 86L124 100L76 100Z"],["D","M88 35L96 37M112 35L104 37",2.4],["N","M119 60.9L119.9 60.4Q121.6 59.4 122.6 61.2L140.6 92.4Q141.6 94.1 139.9 95.1L139 95.6Q137.3 96.6 136.3 94.9L118.3 63.7Q117.3 61.9 119 60.9Z"],["Y","M122.5 77.4L132.5 71.7Q133.9 70.8 134.8 72.4Q135.7 73.8 134.2 74.7L124.2 80.4Q122.7 81.3 121.8 79.9Q120.9 78.3 122.5 77.4Z"]],"b":[7,"s"],"m":{"l":"99301","n":"大江戸線","r":"Ōedo","c":"#CE045B","y":"E","k":"10","o":0,"i":10,"N":39,"a":"都庁前","z":"光が丘","w":[{"d":-2,"id":"s75","n":"本郷三丁目","r":"Hongō sanchōme","o":"#F62E36","at":8},{"d":-1,"id":"s1788","n":"上野御徒町","r":"Ueno okachimachi","o":"","at":9},{"d":0,"id":"s1","n":"新御徒町","r":"Shin-okachimachi","o":"#FF3540","at":10},{"d":1,"id":"s124","n":"蔵前","r":"Kuramae","o":"#EC6E65","at":11},{"d":2,"id":"s88","n":"両国","r":"Ryōgoku","o":"#FFD400","at":12}]}};

const FULL = { maxWidth: "infinity", maxHeight: "infinity" }, LEFT = { maxWidth: "infinity", frameAlign: "leading" };
const t = (s, font, weight, color, o = {}) => Text(String(s), { font, weight, color, lineLimit: 1, ...o });
// The kind's color as ink: brighter on the dark board.
const TINT = { s: P("#0B6B52", "#58B99C"), p: P("#A8321F", "#EE8A74"), c: P("#1F3F73", "#8FB1EA"), w: P("#8A5200", "#E3A85A"), n: P("#2A6385", "#7FBAD9"), t: P("#6A3D7C", "#C79ADB") };
// "ville, quartier" becomes "ville": the first word is enough in a short line.
const word = s => s.split(",")[0];
const brief = x => x.p.filter(p => !p[3].startsWith("(") || x.p.length < 3).map(p => word(p[3])).join(" + ");
// "M0 0L1 1Z" in units to the steps of a Path in a frame of w x h units, moved by dx, dy.
const steps = (d, w, h, dx = 0, dy = 0) => [...d.matchAll(/([MLQCZ])([^MLQCZ]*)/g)].map(m => [m[1], ...(m[2].trim() ? m[2].trim().split(/\s+/).map((v, i) => Math.round((i % 2 ? (+v - dy) / h : (+v - dx) / w) * 1e4) / 1e4) : [])]);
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
const behind = x => x.b && WEAVE[x.b[0]] ? weave(x.b[0]).map(d => [x.b[1], d, LINED.includes(x.b[0]) ? 1.1 : undefined]) : [];
// The print: fills w x h points. It keeps the middle of the picture and cuts the sides or the top and foot.
const print = (x, w, h) => {
  const k = Math.max(w / 200, h / 100), uw = w / k, uh = h / k, dx = (200 - uw) / 2, dy = (100 - uh) / 2;
  return ZStack({ width: w, height: h, label: "Image", cornerRadius: 0 }, [x.s[0], ...behind(x), ...x.s.slice(1, 120)].map(([c, d, sw]) => Path({ d: steps(d, uw, uh, dx, dy), width: w, height: h, ...(sw ? { stroke: INKS[c], lineWidth: Math.max(0.5, sw * k), lineCap: "round" } : { fill: INKS[c] }) })));
};
// The name in Noto Sans JP Bold (SIL Open Font License), drawn from its outlines, so that each iPhone shows the Japanese forms.
const board = (x, size) => HStack({ spacing: 0, label: x.n.w + ", " + x.n.k }, x.g.slice(0, 8).map(ps => ZStack({ width: size, height: size }, ps.slice(0, 5).map(d => Path({ d: steps(d, 240, 240), width: size, height: size, fill: INK, accentable: true })))));

// The tabs: every place, or only 1 kind.
const TABS = [["all", "全", "tout"], ["s", "駅", "gares"], ["p", "県", "préfectures"], ["c", "市", "villes"], ["w", "街", "quartiers"], ["n", "山", "nature"], ["t", "名", "sites connus"]];
const START = { medium: 0, small: 1, large: 2, extraLarge: 3, extraWide: 4 };
const sizeOf = ctx => ctx.family in START ? ctx.family : "medium";   // the Lock Screen follows medium
const dayOf = (ctx, d = 0) => Math.floor((ctx.now - new Date(ctx.now).getTimezoneOffset() * 60000) / 86400000) + d;
const tabOf = (ctx, f = sizeOf(ctx)) => (ctx.state.tab || {})[f] || "all";
const tapped = (ctx, f) => { const s = (ctx.state.shown || {})[f]; return s && s.day === dayOf(ctx) && /^[spcwnt]\d+$/.test(s.id) ? s : null; };
const KINDS = ["s", "p", "c", "w", "n", "t"];
// The name of a size: the one that a tap brought today, else the name of the day, out of those with a story.
const idOf = (ctx, d = 0, f = sizeOf(ctx)) => {
  const num = ctx.state.num, s = d ? null : tapped(ctx, f);
  if (!num) return "s1";
  if (s) return s.id;
  const k = tabOf(ctx, f), list = k === "all" ? KINDS : [k], total = list.reduce((a, q) => a + num[q][0], 0);
  let at = (dayOf(ctx, d) * 131 + START[f] * 61) % total;
  for (const q of list) { if (at < num[q][0]) return q + (at + 1); at -= num[q][0]; }
};
const cardOf = ctx => whole((ctx.state.p || {})[idOf(ctx)]) || FIRST;
// What the other sizes show now: they share 1 state, so each keeps its card here.
const others = (ctx, but) => ["medium", "small", "large", "extraLarge", "extraWide"].filter(f => f !== but).map(f => idOf(ctx, 0, f));
const file = async path => { const r = await fetch(SRC + path + ".json"); if (!r.ok) throw new Error("HTTP " + r.status + " for a place: " + (await r.text()).slice(0, 200)); return r.json(); };
const get = async (id, line) => {
  const at = +id.slice(1) - 1, all = await file(id[0] + "/" + Math.floor(at / 8)), x = all.c[at % 8], art = await file("art/" + x.a);
  const card = { ...x, s: art.s, b: art.b, g: [...x.n.w].map(c => all.g[c]) };
  if (x.k !== "s") return card;
  // Its first line is the subway, if it has one. A station with many lines now and then shows up on another one.
  const u = x.u || [], on = !u.length ? null : line ? u.find(q => q[0] === line) || u[0] : u[Math.random() < 0.6 ? 0 : Math.floor(Math.random() * u.length)];
  return { ...card, m: on ? near(on[0], await file("l/" + on[0]), on[1]) : null };
};
// The 5 stops around stop i of a line. A loop goes round; near an end the window stays on the line, so that the map is always full.
const near = (id, l, i) => {
  const N = l.s.length, w = [], lo = l.o ? -2 : Math.max(0, Math.min(i - 2, N - 5)) - i;
  for (let d = lo; d < lo + 5; d++) { const at = l.o ? (i + d + N) % N : i + d, s = l.s[at]; if (s) w.push({ d, at, id: s[0], n: s[1], r: s[2], o: s[4].join(",") }); }
  return { l: id, n: l.n, r: l.r, c: l.c, y: l.y, k: l.s[i][3], o: l.o, i, N, a: l.s[0][1], z: l.s[N - 1][1], w };
};
// A station kept from an older version of this widget has no line yet: it is fetched anew.
const whole = x => x && (x.k !== "s" || x.m !== undefined) ? x : null;
// Fetches the cards that are not here yet, and keeps the first that fit in the state. Only the first one must come: a gap in the net costs no more than the others.
const bring = async (ctx, want) => {
  const have = ctx.state.p || {}, list = [...new Set(want)], got = await Promise.all(list.map((id, i) => whole(have[id]) || get(id).catch(e => { if (!i) throw e; return null; })));
  const keep = {}; let size = 0;
  for (const [id, x] of [...list.map((id, k) => [id, got[k]]), ...Object.entries(have)]) { if (!whole(x) || keep[id]) continue; const n = JSON.stringify(x).length * 1.25; if (size + n > 52000) continue; keep[id] = x; size += n; }
  ctx.state.p = keep;
};
// The next n names of the open tab. About half share a kanji with the one before, so that the pieces come back; of the others half have a story, a third come from the big cities. None of those seen last.
const pick = (ctx, n) => {
  const k = tabOf(ctx), num = ctx.state.num, out = [], seen = ctx.state.seen || [], any = a => a[Math.floor(Math.random() * a.length)];
  const list = k === "all" ? KINDS : [k], few = list.reduce((a, q) => a + num[q][0], 0), no = new Set([...seen.slice(-Math.min(300, Math.floor(few * 0.65))), ...others(ctx)]);
  const kin = (cardOf(ctx).q || []).filter(id => k === "all" || id[0] === k);
  for (let go = 0; out.length < n && go < 200; go++) {
    const q = any(list), [a, b, c] = num[q], r = Math.random(), near = kin.length && Math.random() < 0.45;
    const id = near ? any(kin) : r < 0.5 || b === a ? q + (1 + Math.floor(Math.random() * a)) : r < 0.85 || c === b ? q + (a + 1 + Math.floor(Math.random() * (b - a))) : q + (b + 1 + Math.floor(Math.random() * (c - b)));
    if (!no.has(id)) { no.add(id); out.push(id); }
  }
  return out;
};
// Shows a name of the open tab. The next ones wait in state.next, with the tab that they are for.
const step = async ctx => {
  const s = ctx.state, f = sizeOf(ctx), day = dayOf(ctx), k = tabOf(ctx), from = idOf(ctx);
  const next = s.next && s.next.k === k ? [...s.next.ids] : [], id = next.shift() || pick(ctx, 1)[0] || from;
  if (!whole((s.p || {})[id])) await bring(ctx, [id, ...others(ctx, f)]);
  s.shown = { ...(s.shown || {}), [f]: { id, day } };
  s.seen = [...(s.seen || []).filter(q => /^[spcwnt]\d/.test(q)), from, id].slice(-300);
  if (next.length) { s.next = { k, ids: next }; return; }
  const more = pick(ctx, 3);
  await bring(ctx, [id, ...others(ctx), ...more]);
  s.next = { k, ids: more.filter(q => s.p[q]) };
};

// The subway map. A line has its official color, a little dimmed at night; a line with no color of its own is slate.
const rgb = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16));
const dusk = c => "#" + rgb(c).map(v => Math.round(v * 0.84).toString(16).padStart(2, "0")).join("");
const railOf = c => P(c || "#5D6B78", dusk(c || "#5D6B78"));
const lum = c => rgb(c).map(v => (v /= 255) <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4).reduce((a, v, i) => a + v * [0.2126, 0.7152, 0.0722][i], 0);
const onRail = c => (lum(c || "#5D6B78") > 0.27 ? "#10161D" : "#FFFFFF");   // white on a deep line, ink on a pale one, as on the signs
// The ground under small white words: the line's color, a shade deeper where white would not read.
const deep = c => { let k = c || "#5D6B78"; if (onRail(k) === "#FFFFFF") while (1.05 / (lum(k) + 0.05) < 4.55) k = "#" + rgb(k).map(v => Math.floor(v * 0.96).toString(16).padStart(2, "0")).join(""); return P(k, dusk(k)); };
// The stops nearby: the line runs on to the edge, and stops short where it ends. side: how many stops on each side. big: with romaji and the colors of the other lines.
const rail = (m, w, side, big) => {
  const count = Math.min(2 * side + 1, m.N), cell = (w - 24) / (2 * side + 1), gap = (w - cell * count) / 2, lo = m.o ? -side : Math.max(0, Math.min(m.i - side, m.N - count)) - m.i, c = railOf(m.c), thick = big ? 10 : 8, H = big ? 26 : 14;
  const from = m.o || m.i + lo > 0 ? 0 : gap + cell / 2, to = m.o || m.i + lo + count < m.N ? w : w - gap - cell / 2;
  const cells = [...Array(count).keys()].map(i => m.w.find(q => q.d === lo + i) || null);
  const row = (h, make) => HStack({ spacing: 0, width: w, height: h, align: "top" }, cells.map(q => ZStack({ width: cell, height: h }, q ? make(q) : null)));
  return VStack({ spacing: big ? 2 : 0, width: w },
    ZStack({ width: w, height: H }, HStack({ spacing: 0, width: w }, Rectangle({ width: from, height: thick, fill: "clear" }), Rectangle({ width: to - from, height: thick, fill: c }), Rectangle({ width: w - to, height: thick, fill: "clear" })),
      row(H, q => q.d ? Circle({ width: big ? 14 : 10, height: big ? 14 : 10, fill: BOARD, border: { color: INK, width: 2 }, cornerRadius: 7 }) : Capsule({ width: big ? 18 : 12, height: big ? H : 12, fill: BOARD, border: { color: INK, width: 3 }, cornerRadius: big ? 9 : 7 }))),
    row(16, q => t(q.n, 13, q.d ? "regular" : "bold", q.d ? SOFT : INK, { minScale: q.n.length > 7 ? 0.3 : 0.4, lineLimit: q.n.length > 7 ? 2 : 1, textAlign: "center", width: cell - 5, height: 16 })),
    big ? row(27, q => t(q.r.length > 28 ? "" : q.r, 13, "regular", q.d ? SOFT : INK, { minScale: 0.42, width: cell - 3, lineLimit: /[ -]/.test(q.r) || q.r.length > 13 ? 2 : 1, textAlign: "center" })) : null,
    big ? row(8, q => HStack({ spacing: 3 }, q.o ? q.o.split(",").map(o => Circle({ width: 7, height: 7, fill: railOf(o) })) : null)) : null);
};
// The round sign of a station: letter over number. With neither, the front of a train.
const sign = (m, size, solid) => { const ink = solid ? onRail(m.c) : INK, o = { lineLimit: 1, minScale: 0.7, width: size - 11 }; return ZStack({ width: size, height: size, clip: "circle", ...(solid ? { background: deep(m.c) } : { background: BOARD, border: { color: railOf(m.c), width: 4 } }) }, m.y || m.k ? VStack({ spacing: -3 }, m.y ? t(m.y, 13, "bold", ink, o) : null, m.k ? t(m.k, m.y ? 13 : 15, "bold", ink, o) : null) : Icon("train-simple", { font: 17, style: "fill", color: ink, label: "train" })); };
const short = n => n.replace(/^(近鉄|阪急|京急|東武|西武|小田急|東急|名鉄|南海|京阪|相鉄)/, "").replace("神戸新交通", "").replace("本線", "線");
const lineName = m => m.n.length * 15 + m.r.length * 9 > 215 ? m.n : m.n + " " + m.r;

widget = {
  layout: 2,
  leftOut: { small: ["change"], medium: ["change"], large: ["change"] },   // the other lines of a station have room from extraLarge on, and in large if the name is short
  initialState: { num: null, p: {}, shown: {}, tab: {}, next: null, seen: [] },
  refreshMinutes: 720,
  timeline(ctx) { const d = new Date(ctx.now); return [1, 2].map(i => ({ at: new Date(d.getFullYear(), d.getMonth(), d.getDate() + i).getTime() + 1000, state: {} })); },
  async load(ctx) {
    ctx.state.num = (await file("index")).num;
    const k = tabOf(ctx), q = ctx.state.next, next = q && q.k === k ? q.ids.filter(id => /^[spcwnt]\d/.test(id)) : [];
    ctx.state.next = { k, ids: next.length ? next : pick(ctx, 3) };
    await bring(ctx, [idOf(ctx), ...others(ctx), ...ctx.state.next.ids, idOf(ctx, 1)]);
  },
  actions: {
    // A tap anywhere: another name of the open tab. The next ones are fetched ahead, so most taps answer at once.
    async tap(ctx) { if (!ctx.state.num) await widget.load(ctx); await step(ctx); },
    // The train: 1 stop back or on along the line of the map, past stops that have no card.
    async ride(ctx, args) {
      const s = ctx.state, f = sizeOf(ctx), from = idOf(ctx), m = cardOf(ctx).m;
      let go = args?.go < 0 ? -1 : 1;
      if (!m) return;
      if (!m.o && m.i === (go < 0 ? 0 : m.N - 1)) go = -go;   // at the end of the line the train turns round
      const soon = m.w.find(q => q.d === go), guess = soon && soon.id, have = whole((s.p || {})[guess]);
      const [l, early] = await Promise.all([file("l/" + m.l), guess && !have ? get(guess, m.l) : have]);
      let i = m.i, n = 0;
      do { i = l.o ? (i + go + l.s.length) % l.s.length : i + go; n++; } while (l.s[i] && !l.s[i][0] && n < l.s.length);
      if (!l.s[i] || !l.s[i][0]) return;
      const id = l.s[i][0], x = id === guess ? early : whole((s.p || {})[id]) || await get(id, m.l);
      s.p = { ...(s.p || {}), [id]: { ...x, m: near(m.l, l, i) } };
      await bring(ctx, [id, ...others(ctx, f), ...(s.next ? s.next.ids : [])]);
      s.shown = { ...(s.shown || {}), [f]: { id, day: dayOf(ctx) } };
      s.seen = [...(s.seen || []), from, id].slice(-300);
      s.go = go;
    },
    // Change trains: the same station on another of its lines.
    async change(ctx, args) {
      const s = ctx.state, id = idOf(ctx), x = cardOf(ctx), u = (x.u || []).find(q => q[0] === args?.l);
      if (!u) return;
      s.p = { ...(s.p || {}), [id]: { ...x, m: near(u[0], await file("l/" + u[0]), u[1]) } };
      s.shown = { ...(s.shown || {}), [sizeOf(ctx)]: { id, day: dayOf(ctx) } };
      s.go = 0;
    },
    // A tab: from now on only this kind, starting with a new name.
    async focus(ctx, args) {
      const f = sizeOf(ctx), k = TABS.some(x => x[0] === args?.k) ? args.k : "all";
      if (!ctx.state.num) await widget.load(ctx);
      ctx.state.tab = { ...(ctx.state.tab || {}), [f]: k };
      await step(ctx);
    },
  },
  extraWide: ctx => widget.render(ctx),
  lockScreen: {
    circular: ctx => { const n = cardOf(ctx).n; return VStack({ spacing: 0 }, Text(n.w, { font: n.w.length > 2 ? 15 : 20, weight: "bold", lineLimit: 1, minScale: 0.4 }), n.w.length > 5 ? null : Text(n.k, { font: 11, lineLimit: 1, minScale: 0.45 })); },
    rectangular: ctx => { const x = cardOf(ctx); return VStack({ align: "leading", spacing: 0, maxWidth: "infinity", frameAlign: "leading" }, Text(x.n.w, { font: 15, weight: "semibold", lineLimit: 1 }), Text(x.n.r, { font: 15, lineLimit: 1, minScale: 0.6 }), Text(brief(x).length > 27 ? x.n.h : brief(x), { font: 15, color: "secondary", lineLimit: 1, minScale: 0.6 })); },
    inline: ctx => { const n = cardOf(ctx).n; return Text(n.w.length * 2 + n.r.length > 24 ? n.r : n.w + " " + n.r); },
  },
  render(ctx) {
    const f = ctx.family, W = ctx.width, H = ctx.height, x = cardOf(ctx), n = x.g.length, m = x.m || null, color = m ? P("#1B2530", "#232E39") : BAND[x.k] || BAND.s;
    const root = { containerBackground: { linear: [BOARD, BOARD] }, tint: INK, color: INK, fullBleed: true, padding: 0, spacing: 0, ...FULL };
    // The controls lie over the content, at the same places for every name. A tap brings another name. At a station the 2 halves of the map, at the foot, ride 1 stop back or on; chips lie over the map, where there are any.
    const big = f !== "small" && f !== "medium", FOOT = big ? 84 : 38;
    const face = (w, h, content, chips = null) => {
      const half = Math.floor((w - 26) / 2), none = "#00000001", clear = () => Rectangle({ fill: none, ...FULL }), more = (width, height) => Button({ action: "tap", style: "plain", label: "Un autre nom", width, height, background: none, cornerRadius: "concentric" }, clear());
      const go = (d, label) => m ? Button({ action: "ride", args: { go: d }, style: "plain", label, width: half, height: FOOT - 4, background: none }, clear()) : more(half, FOOT - 4);
      return ZStack({ width: w, height: h, align: "top" }, content, VStack({ spacing: 8, width: w, height: h, padding: { top: 9, bottom: 4 } }, more(w - 18, h - 17 - FOOT - (big ? 40 : 0)), big ? chips || more(w - 18, 32) : null, HStack({ spacing: 8, height: FOOT - 4 }, go(-1, "Station d'avant"), go(1, "Station d'après"))));
    };
    const moved = { id: "rail" + (m ? m.l + "-" + m.i : ""), transition: ctx.state.go < 0 ? "push:leading" : ctx.state.go > 0 ? "push:trailing" : "opacity" };
    const tab = tabOf(ctx), BAR = 44, PILL = P("#FFFFFF", "#EDE8DC");
    // The band of the board, in the color of the place, holds the tabs. The open one is solid, and under "all" the kind of this place has a line around it.
    const bar = w => HStack({ spacing: 8, height: BAR, width: w, background: color, padding: { leading: 16, trailing: 16, top: 4, bottom: 8 } }, TABS.map(([k, c, fr]) => Button({ action: "focus", args: { k }, style: "plain", label: fr + (k === tab ? ", ouvert" : k === x.k ? ", ce lieu" : ""), width: Math.floor((w - 80) / 7), height: 32, cornerRadius: 11, background: k === tab ? PILL : "#FFFFFF24", border: k === x.k && k !== tab ? { color: PILL, width: 2 } : { color: "clear", width: 0 } }, t(c, 15, "bold", k === tab ? color : ON))));
    const fit = (size, room) => Math.min(size, Math.floor(room / n));
    // The Han Viet stands behind the kana where the line has room for it.
    const reading = room => x.n.k + (x.n.h && x.n.k.length * 13 + x.n.h.length * 6.9 + 12 < room / 0.76 ? " · " + x.n.h : "");

    if (f === "small") {
      // No room for 7 tabs: 1 button at the right goes from kind to kind.
      const at = TABS.findIndex(q => q[0] === tab), now = TABS[at], then = TABS[(at + 1) % TABS.length];
      const g = brief(x).length > 62 ? x.l.f + " · " + x.l.r : brief(x), lines = Math.min(3, Math.ceil(g.length * 7.2 / 118)), one = x.n.k.length * 13 + x.n.r.length * 7.6 + 14 < 122, row = (q, w, c, m) => t(q, 13, w, c, { ...LEFT, minScale: m });
      const pick = HStack({ spacing: 6, height: BAR, width: W, background: color, padding: { leading: 20, trailing: 12, top: 4, bottom: 8 } }, t(now[1], 15, "bold", ON), t(now[2], 15, "regular", ON, { ...LEFT, minScale: 0.7 }),
          Button({ action: "focus", args: { k: then[0] }, style: "plain", label: then[2], width: 36, height: 32, cornerRadius: 11, background: PILL }, Icon("caret-right", { font: 17, style: "bold", color: m ? "#1B2530" : color })));
      if (m) return ZStack(root, VStack({ spacing: 0, ...FULL }, face(W, H - BAR, VStack({ align: "leading", spacing: 0, ...FULL, frameAlign: "topLeading", padding: { top: 11 } },
        VStack({ align: "leading", spacing: 1, width: W, height: 76, frameAlign: "topLeading", padding: { leading: 20, trailing: 20 } }, HStack({ spacing: 6, height: 25, ...LEFT }, board(x, fit(26, m.y || m.k ? 72 : 122)), m.y || m.k ? t(m.y + m.k, 13, "bold", onRail(m.c), { background: deep(m.c), width: Math.min(44, (m.y + m.k).length * 9 + 12), height: 22, cornerRadius: 6, minScale: 0.6 }) : null),
          one ? row(x.n.k + " · " + x.n.r, "semibold", INK, 0.85) : row(x.n.r, "semibold", INK, 0.52), one || lines > 1 ? null : row(x.n.k, "regular", SOFT, 0.6), t(g.length > 46 ? x.l.f + " · " + x.l.r : g, 13, "regular", INK, { ...LEFT, lineLimit: one ? 2 : lines > 1 ? 2 : 1, minScale: 0.7 })),
        ZStack({ ...moved, width: W }, rail(m, W, 1)))), pick));
      return ZStack(root, VStack({ spacing: 0, ...FULL }, face(W, H - BAR, VStack({ align: "leading", spacing: lines > 1 ? 2 : 4, ...FULL, frameAlign: "topLeading", padding: { top: 11, leading: 20, trailing: 20 } }, board(x, fit(lines > 2 ? 18 : lines > 1 || !one ? 22 : 28, 122)),
        ...(one ? [row(x.n.k + " · " + x.n.r, "semibold", INK, 0.85)] : [lines > 1 || x.n.k.length > 13 ? null : row(x.n.k, "regular", SOFT, 0.7), (x.n.r.includes(" ") && x.n.r.length > 17 ? t(x.n.r, 13, "semibold", INK, { ...LEFT, lineLimit: 2, minScale: 0.75 }) : row(x.n.r, "semibold", INK, 0.65))]), x.n.h && x.n.h.length < 30 && !(lines > 1 && x.n.r.length > 17) ? row(x.n.h, "regular", SOFT, 0.55) : null, t(g, 13, "regular", INK, { ...LEFT, lineLimit: lines, minScale: 0.7 }))),
        pick));
    }
    if (f === "medium") {
      const size = fit(n > 3 ? 30 : 34, x.n.r.length > 22 ? 108 : 132), room = 290 - size * n, own = x.f.includes("son") ? " (pour le son)" : "", full = x.p.map(p => p[0] + " " + word(p[3])).join(" + ") + own, sum = full.length <= 50 ? full : brief(x).length > 66 && x.n.h ? x.n.h : brief(x) + own;
      const wide = x.n.r.length < 11 ? 20 : 15, where = x.l.j + " · " + x.l.r, fits = x.n.r.length * wide * 0.6 + 24 + where.length * 8 < room;
      if (m) {
        const wd = 302 - 44 - size * n, name = m.n.length > 9 ? m.r : m.n;
        return ZStack(root, VStack({ spacing: 0, ...FULL }, face(W, H - BAR, VStack({ spacing: 0, ...FULL, frameAlign: "topLeading", padding: { top: 8 } },
          VStack({ align: "leading", spacing: 0, width: W, height: 80, frameAlign: "topLeading", padding: { leading: 20, trailing: 20 } },
            HStack({ spacing: 8, align: "center", height: 31, ...LEFT }, sign(m, 31, true), board(x, fit(30, 120)), VStack({ align: "leading", spacing: 0, ...LEFT }, t(x.n.r, wide, "semibold", INK, { ...LEFT, height: wide === 20 ? 20 : 18, minScale: 0.52 }), t(x.n.k.length * 13 + name.length * 13 + 20 < 290 - 44 - fit(30, 120) * n ? x.n.k + " · " + name : x.n.k, 13, "regular", SOFT, { ...LEFT, minScale: 0.6 }))),
            t(sum, 13, "semibold", INK, { ...LEFT, height: 16, minScale: 0.55 }), t(x.c, 13, "regular", INK, { ...LEFT, height: 31, lineLimit: 2, minScale: 0.7 })),
          ZStack({ ...moved, width: W }, rail(m, W, 2)))), bar(W)));
      }
      return ZStack(root, VStack({ spacing: 0, ...FULL }, face(W, H - BAR, VStack({ align: "leading", spacing: 4, ...FULL, frameAlign: "topLeading", padding: { top: 11, leading: 20, trailing: 20 } },
        HStack({ spacing: 12, align: "center", height: 36, ...LEFT }, board(x, size), VStack({ align: "leading", spacing: 0, ...LEFT }, HStack({ spacing: 8, ...LEFT }, t(x.n.r, wide, "semibold", INK, { ...LEFT, minScale: 0.62 }), fits ? t(where, 13, "regular", SOFT, { fixedSize: true }) : null), t(reading(room), 13, "regular", SOFT, { ...LEFT, minScale: 0.6 }))),
        t(sum, 13, "semibold", INK, { ...LEFT, minScale: 0.55 }), t(x.c, 13, "regular", INK, { ...LEFT, lineLimit: 3, minScale: 0.85 }))), bar(W)));
    }

    // Large and up: every piece has its row, with other names that use it, and the print fills what is left.
    const answer = (w, h, pad, bare) => {
      const room = w - pad - 20, rows = x.p.length > 4 ? x.p.slice(0, 7).map(p => [...p.slice(0, 4), []]) : x.p, big = fit(38, room * (x.n.r.length > 16 ? 0.38 : 0.52)), lines = Math.ceil(x.c.length * 7.1 / room + 0.22), note = x.l.j + " " + x.l.f + " · " + x.l.r + (x.f ? " · " + x.f : "");
      const need = 10 + 38 + 7 + 19 + rows.reduce((s, p) => s + (p[4].length ? 38 : 21), 0) + 7 + lines * 18.5 + 10, left = Math.floor(h - need), pic = !bare && left >= 46, story = !pic && left >= 24 ? 17 : 15, side = Math.max(...rows.map(p => p[0].length)) * 17 + 14;
      return VStack({ spacing: 0, width: w, height: h }, pic ? print(x, w, left) : null, VStack({ align: "leading", spacing: 0, ...FULL, padding: { top: pic ? 10 : 18, leading: pad, trailing: 20, bottom: 10 } },
        HStack({ spacing: 14, align: "center", height: 38, ...LEFT }, board(x, big), VStack({ align: "leading", spacing: 2, ...LEFT }, t(x.n.r, x.n.r.length < 14 ? 20 : x.n.r.length < 20 ? 17 : 15, "semibold", INK, { ...LEFT, minScale: 0.62 }), t(reading(room - 14 - big * n), 13, "regular", SOFT, { ...LEFT, minScale: 0.7 }))),
        Spacer({ minLength: 5 }), t(note, 13, "regular", SOFT, { ...LEFT, height: 19, minScale: 0.75 }),
        ...rows.map(p => HStack({ spacing: 10, align: "top", height: p[4].length ? 38 : 21, ...LEFT }, t(p[0], 17, "bold", TINT[x.k] || INK, { width: side, frameAlign: "leading", minScale: 0.8 }),
          VStack({ align: "leading", spacing: 2, ...LEFT }, t(((a, b) => (a.length > 38 ? b : a))([p[1], p[2], p[3]].filter(Boolean).join(" · "), [p[2], p[3]].join(" · ")), 13, "semibold", INK, { ...LEFT, minScale: 0.6 }), p[4].length ? t("aussi " + p[4].join(", "), 13, "regular", SOFT, { ...LEFT, minScale: 0.8 }) : null))),
        Spacer({ minLength: 6 }), t(x.c, story, "regular", INK, { ...LEFT, lineLimit: lines + 1, minScale: 0.87 })));
    };
    // A station: the head of the line in its color, the name with its pieces and story, and the map at the foot.
    const metro = (w, h, pad) => {
      const room = w - pad - 20, on = onRail(m.c), long = n > 5, size = long ? fit(30, room * 0.5) : fit(36, (room - 52) * (x.n.r.length > 16 ? 0.4 : 0.55)), lines = Math.ceil([...x.c].reduce((a, c) => a + (c > "⺀" ? 15 : 7.1), 0) / room + 0.22), base = 48 + 10 + 40 + 8 + 6 + lines * 18.5 + 8 + FOOT, cut = x.p.length > 7 ? x.p.slice(0, 7) : x.p;
      const spare = h - base, full = cut.reduce((s, p) => s + (p[4].length ? 38 : 21), 0) <= spare, rows = full ? cut : cut.map(p => [...p.slice(0, 4), []]), two = !full && rows.length > 2 && rows.length * 21 > spare, tall = two ? Math.ceil(rows.length / 2) * 21 : rows.reduce((s, p) => s + (p[4].length ? 38 : 21), 0), left = spare - tall, also = (x.u || []).filter(q => q[0] !== m.l), chips = also.length > 0 && left >= 42, rest = left - (chips ? 42 : 0), pic = rest >= 60, side = Math.max(...rows.map(p => p[0].length)) * 17 + 14;
      // Each chip is another line of this station: a tap changes trains.
      // They stand in turn after the line of the map, so that tap after tap goes through all of them.
      const label = q => q[3] && short(q[4]).length < 6 ? q[3] + " " + short(q[4]) : short(q[4]), wide = Math.floor((room - 16) / 3), at = (x.u || []).findIndex(q => q[0] === m.l), show = [...(x.u || []).slice(at + 1), ...(x.u || []).slice(0, at)].slice(0, 3);
      return face(w, h, VStack({ spacing: 0, width: w, height: h },
        HStack({ spacing: 10, width: w, height: 48, background: deep(m.c), padding: { leading: pad, trailing: 20 } }, VStack({ align: "leading", spacing: 0, ...LEFT }, t(lineName(m), 15, "bold", on, { ...LEFT, minScale: 0.6 }), t((long && m.y + m.k ? m.y + m.k + " · " : "") + "arrêt " + (m.i + 1) + " sur " + m.N, 13, "regular", on, LEFT)), VStack({ align: "trailing", spacing: 0 }, ...(m.o ? [t("ligne en boucle", 13, "semibold", on)] : [t("← " + m.a, 13, "semibold", on, { minScale: 0.6, maxWidth: 130, frameAlign: "trailing" }), t(m.z + " →", 13, "semibold", on, { minScale: 0.6, maxWidth: 130, frameAlign: "trailing" })]))),
        pic ? print(x, w, Math.floor(rest)) : null,
        VStack({ align: "leading", spacing: 0, ...FULL, padding: { top: 10, leading: pad, trailing: 20, bottom: 0 } },
          HStack({ spacing: 12, align: "center", height: 40, ...LEFT }, long ? null : sign(m, 40), board(x, size), VStack({ align: "leading", spacing: 1, ...LEFT }, t(x.n.r, x.n.r.length < 12 ? 20 : x.n.r.length < 18 ? 17 : 15, "semibold", INK, { ...LEFT, minScale: 0.52 }), t(reading(room - (long ? 12 : 64) - size * n), 13, "regular", SOFT, { ...LEFT, minScale: 0.65 }))),
          Spacer({ minLength: 3 }), ...(two ? [...Array(Math.ceil(rows.length / 2)).keys()].map(i => HStack({ spacing: 10, height: 21, ...LEFT }, [rows[2 * i], rows[2 * i + 1]].map(p => p ? HStack({ spacing: 7, width: Math.floor((room - 10) / 2), frameAlign: "leading" }, t(p[0], 17, "bold", INK, { minScale: 0.7, layoutPriority: 1 }), t([[p[1], p[2], word(p[3])], [p[1], word(p[3])], [word(p[3])]].map(q => q.filter(Boolean).join(" · ")).find((q, i) => i === 2 || q.length <= (130 - 17 * p[0].length) / 4.3), 13, "semibold", INK, { ...LEFT, minScale: 0.55 })) : null))) : rows).map(p => !Array.isArray(p) ? p : HStack({ spacing: 10, align: "top", height: p[4].length ? 38 : 21, ...LEFT }, t(p[0], 17, "bold", INK, { width: side, frameAlign: "leading", minScale: 0.8 }),
            VStack({ align: "leading", spacing: 2, ...LEFT }, t(((a, b) => (a.length > 38 ? b : a))([p[1], p[2], p[3]].filter(Boolean).join(" · "), [p[2], p[3]].join(" · ")), 13, "semibold", INK, { ...LEFT, minScale: 0.6 }), p[4].length ? t("aussi " + p[4].join(", "), 13, "regular", SOFT, { ...LEFT, minScale: 0.8 }) : null))),
          Spacer({ minLength: 3 }), t(x.c, 15, "regular", INK, { ...LEFT, lineLimit: lines + 1, minScale: 0.8 }), Spacer({ minLength: 3 }), chips ? Rectangle({ fill: "clear", width: 1, height: 36 }) : null),
        ZStack({ ...moved, width: w, height: FOOT, align: "top" }, rail(m, w, 2, true))),
        chips ? HStack({ spacing: 8, height: 32, width: w, frameAlign: "leading", padding: { leading: pad, trailing: 20 } }, ...show.map(q => Button({ action: "change", args: { l: q[0] }, style: "plain", label: "Changer pour " + q[4], width: wide, height: 32, cornerRadius: 10, background: deep(q[2]) }, t(label(q), 13, "bold", onRail(q[2]), { minScale: 0.6 })))) : null);
    };
    if (f === "extraWide" && m) return ZStack(root, HStack({ spacing: 0, ...FULL }, print(x, H, H), VStack({ spacing: 0, width: W - H, height: H }, metro(W - H, H - BAR, 28), bar(W - H))));
    if (m) return ZStack(root, VStack({ spacing: 0, ...FULL }, metro(W, H - BAR, 20), bar(W)));
    if (f === "extraWide") return ZStack(root, HStack({ spacing: 0, ...FULL }, print(x, H, H), VStack({ spacing: 0, width: W - H, height: H }, face(W - H, H - BAR, answer(W - H, H - BAR, 28, true)), bar(W - H))));
    return ZStack(root, VStack({ spacing: 0, ...FULL }, face(W, H - BAR, answer(W, H - BAR, 20)), bar(W)));
  },
};
