import re,json
old=open('/home/claude/print3/widget.js').read()
a=old.index('// "M0 0L1 1Z" in units');b=old.index('// The print: fills')
draw=old[a:b]
first=open('/home/claude/mega/first.json').read()
src='''// Japanese place names as flash cards, drawn like a station name board.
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
const FIRST = %s;

const FULL = { maxWidth: "infinity", maxHeight: "infinity" }, LEFT = { maxWidth: "infinity", frameAlign: "leading" };
const t = (s, font, weight, color, o = {}) => Text(String(s), { font, weight, color, lineLimit: 1, ...o });
%s// The print: fills w x h points. It keeps the middle of the picture and cuts the sides or the top and foot.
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
const tapped = (ctx, f) => { const s = (ctx.state.shown || {})[f]; return s && s.day === dayOf(ctx) && /^[spcwnt]\\d+$/.test(s.id) ? s : null; };
const KINDS = ["s", "p", "c", "w", "n", "t"];
// The name of a size: the one that a tap brought today, else the name of the day, out of those with a story.
const idOf = (ctx, d = 0, f = sizeOf(ctx)) => {
  const num = ctx.state.num, s = d ? null : tapped(ctx, f);
  if (!num) return "s1";
  if (s) return s.id;
  const k = tabOf(ctx, f), list = k === "all" ? KINDS : [k], total = list.reduce((a, q) => a + num[q][0], 0);
  let at = (dayOf(ctx, d) * 131 + START[f] * 61) %% total;
  for (const q of list) { if (at < num[q][0]) return q + (at + 1); at -= num[q][0]; }
};
const cardOf = ctx => whole((ctx.state.p || {})[idOf(ctx)]) || FIRST;
// What the other sizes show now: they share 1 state, so each keeps its card here.
const others = (ctx, but) => ["medium", "small", "large", "extraLarge", "extraWide"].filter(f => f !== but).map(f => idOf(ctx, 0, f));
const file = async path => { const r = await fetch(SRC + path + ".json"); if (!r.ok) throw new Error("HTTP " + r.status + " for a place: " + (await r.text()).slice(0, 200)); return r.json(); };
const get = async (id, line) => {
  const at = +id.slice(1) - 1, all = await file(id[0] + "/" + Math.floor(at / 8)), x = all.c[at %% 8], art = await file("art/" + x.a);
  const card = { ...x, s: art.s, b: art.b, g: [...x.n.w].map(c => all.g[c]) };
  if (x.k !== "s") return card;
  // Its first line is the subway, if it has one. A station with many lines now and then shows up on another one.
  const u = x.u || [], on = !u.length ? null : line ? u.find(q => q[0] === line) || u[0] : u[Math.random() < 0.6 ? 0 : Math.floor(Math.random() * u.length)];
  return { ...card, m: on ? near(on[0], await file("l/" + on[0]), on[1]) : null };
};
// The 5 stops around stop i of a line. A loop goes round; near an end the window stays on the line, so that the map is always full.
const near = (id, l, i) => {
  const N = l.s.length, w = [], lo = l.o ? -2 : Math.max(0, Math.min(i - 2, N - 5)) - i;
  for (let d = lo; d < lo + 5; d++) { const at = l.o ? (i + d + N) %% N : i + d, s = l.s[at]; if (s) w.push({ d, at, id: s[0], n: s[1], r: s[2], o: s[4].join(",") }); }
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
const draw = (ctx, n) => {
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
  const next = s.next && s.next.k === k ? [...s.next.ids] : [], id = next.shift() || draw(ctx, 1)[0] || from;
  if (!whole((s.p || {})[id])) await bring(ctx, [id, ...others(ctx, f)]);
  s.shown = { ...(s.shown || {}), [f]: { id, day } };
  s.seen = [...(s.seen || []).filter(q => /^[spcwnt]\\d/.test(q)), from, id].slice(-300);
  if (next.length) { s.next = { k, ids: next }; return; }
  const more = draw(ctx, 3);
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
    const k = tabOf(ctx), q = ctx.state.next, next = q && q.k === k ? q.ids.filter(id => /^[spcwnt]\\d/.test(id)) : [];
    ctx.state.next = { k, ids: next.length ? next : draw(ctx, 3) };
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
      do { i = l.o ? (i + go + l.s.length) %% l.s.length : i + go; n++; } while (l.s[i] && !l.s[i][0] && n < l.s.length);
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
      const at = TABS.findIndex(q => q[0] === tab), now = TABS[at], then = TABS[(at + 1) %% TABS.length];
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
        ...rows.map(p => HStack({ spacing: 10, align: "top", height: p[4].length ? 38 : 21, ...LEFT }, t(p[0], 17, "bold", color === BAND.s ? P("#0B6B52", "#58B99C") : TINT[x.k], { width: side, frameAlign: "leading", minScale: 0.8 }),
          VStack({ align: "leading", spacing: 2, ...LEFT }, t(((a, b) => (a.length > 38 ? b : a))([p[1], p[2], p[3]].filter(Boolean).join(" · "), [p[2], p[3]].join(" · ")), 13, "semibold", INK, { ...LEFT, minScale: 0.6 }), p[4].length ? t("aussi " + p[4].join(", "), 13, "regular", SOFT, { ...LEFT, minScale: 0.8 }) : null))),
        Spacer({ minLength: 6 }), t(x.c, story, "regular", INK, { ...LEFT, lineLimit: lines + 1, minScale: 0.87 })));
    };
    // A station: the head of the line in its color, the name with its pieces and story, and the map at the foot.
    const metro = (w, h, pad) => {
      const room = w - pad - 20, on = onRail(m.c), long = n > 5, size = long ? fit(30, room * 0.5) : fit(36, (room - 52) * (x.n.r.length > 16 ? 0.4 : 0.55)), lines = Math.ceil([...x.c].reduce((a, c) => a + (c > "\u2e80" ? 15 : 7.1), 0) / room + 0.22), base = 48 + 10 + 40 + 8 + 6 + lines * 18.5 + 8 + FOOT, cut = x.p.length > 7 ? x.p.slice(0, 7) : x.p;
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
'''
extra='''// The kind's color as ink: brighter on the dark board.
const TINT = { s: P("#0B6B52", "#58B99C"), p: P("#A8321F", "#EE8A74"), c: P("#1F3F73", "#8FB1EA"), w: P("#8A5200", "#E3A85A"), n: P("#2A6385", "#7FBAD9"), t: P("#6A3D7C", "#C79ADB") };
// "ville, quartier" becomes "ville": the first word is enough in a short line.
const word = s => s.split(",")[0];
const brief = x => x.p.filter(p => !p[3].startsWith("(") || x.p.length < 3).map(p => word(p[3])).join(" + ");
'''
src=src%(first,extra+draw)
src=src.replace('const draw = (ctx, n)','const pick = (ctx, n)').replace(': draw(ctx, 3)',': pick(ctx, 3)').replace('|| draw(ctx, 1)','|| pick(ctx, 1)').replace('= draw(ctx, 3)','= pick(ctx, 3)')
src=src.replace('color === BAND.s ? P("#0B6B52", "#58B99C") : TINT[x.k]','TINT[x.k] || INK').replace('return answerCard(card, answer(W, H, 20));','return card(VStack, answer(W, H, 20));')
open('widget.js','w').write(src)
json.dump({"name":"Japanese Places","prompt":"Learn Japanese kanji from the names on the map. Flash cards of official place names (stations, prefectures, cities, quarters, nature, famous sites), color coded by kind of place. All in one go, with no tap to reveal: the name in kanji, how it is read, what each piece means with Han Viet and French, and a short story about the culture behind the name. A tap anywhere brings another random name. About 22,000 names: every station of Japan, every city and ward, the quarters of the 12 biggest cities, mountains, rivers, islands and famous sites. Tabs at the bottom to focus on 1 kind: all, stations, prefectures, cities, quarters, nature, famous sites. Stations look like a subway map: the line in its official color, the stops before and after, where the line ends, station number and transfers; a tap on the map rides to the next station, a tap on another line changes trains. Dark mode that does not burn the eyes. No sound.","look":{"level":3,"style":"Station board","idea":"What this Japanese place name really means","hero":"The name in big sign kanji","verdict":"all in one card","archetype":"picture","palette":"#F7F5EE board, #16212E ink, 1 band color per kind; dark #12181F, #EDE8DC","type":"default"},"hosts":["raw.githubusercontent.com"],"location":False,"settings":[],"connector":None,"updates":[{"kind":"clock","origin":"inferred","every":1440},{"kind":"poll","origin":"inferred","minutes":720}]},open('widget.json','w'),ensure_ascii=False,indent=1)
