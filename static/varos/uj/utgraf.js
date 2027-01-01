/* TutorIA Island – 1. város: ÚTHÁLÓZAT-GRÁF (1. lépés)
 * A tervrajz adataiból (terv_adat.js) felépíti:
 *  - az autós sávhálózatot (jobb oldali közlekedés, két sáv, egyirányú utca),
 *  - a kereszteződések kanyarodó íveit (U-fordulás csak körforgalomban),
 *  - a körforgalmak gyűrűjét (óramutatóval ellentétes irány, be- és kijáratok),
 *  - a járdákat, zebrákat, gyalogutakat és a biciklis hálózatot,
 * és ELLENŐRZI a szabályokat (nincs zsákutca, minden sáv mindenhonnan elérhető,
 * a buszjáratok csak főúton mennek, minden épület gyalog elérhető).
 * Böngészőben és Node-ban is fut. Koordináták: a tervrajz egységei (kb. 1 egység ≈ 1 m), y lefelé nő. */
(function (root) {
  'use strict';
  const W = 1200, H = 800;
  const OFF_MAIN = 2.9, OFF_LOCAL = 1.8;      // sáv középvonala az út közepétől
  const WALK_MAIN = 10.5, WALK_LOCAL = 7.6;      // járda középvonala az út közepétől
  const JR = 11;                               // ennyivel áll meg a sáv a kereszteződés közepe előtt
  const RING_W = 6;                            // körforgalom: a sáv a zöld sziget szélétől ennyire

  // ---------- geometria ----------
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1]], add = (a, b) => [a[0] + b[0], a[1] + b[1]], mul = (a, k) => [a[0] * k, a[1] * k];
  const len = a => Math.hypot(a[0], a[1]), dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
  const norm = a => { const l = len(a) || 1; return [a[0] / l, a[1] / l]; };
  const right = d => [-d[1], d[0]];             // y lefelé: a menetirány jobb oldala
  function cubic(p0, c0, c1, p1, n) { const out = []; for (let i = 0; i <= n; i++) { const t = i / n, u = 1 - t;
    out.push([u*u*u*p0[0] + 3*u*u*t*c0[0] + 3*u*t*t*c1[0] + t*t*t*p1[0], u*u*u*p0[1] + 3*u*u*t*c0[1] + 3*u*t*t*c1[1] + t*t*t*p1[1]]); } return out; }
  // ugyanaz a görbe, mint a tervrajzon (Catmull-Rom → Bézier, t = 0.18)
  function smoothPts(pts) {
    const n = pts.length, P = i => pts[Math.max(0, Math.min(n - 1, i))]; let out = [pts[0].slice()];
    for (let i = 0; i < n - 1; i++) { const p0 = P(i - 1), p1 = P(i), p2 = P(i + 1), p3 = P(i + 2), t = 0.18;
      const c0 = [p1[0] + (p2[0] - p0[0]) * t, p1[1] + (p2[1] - p0[1]) * t], c1 = [p2[0] - (p3[0] - p1[0]) * t, p2[1] - (p3[1] - p1[1]) * t];
      const seg = cubic(p1, c0, c1, p2, Math.max(4, Math.ceil(dist(p1, p2) / 2))); out = out.concat(seg.slice(1)); }
    return resample(out, 2);
  }
  function plLen(pl) { let s = 0; for (let i = 1; i < pl.length; i++) s += dist(pl[i - 1], pl[i]); return s; }
  function resample(pl, step) { const D = [0]; let L = 0; for (let i = 1; i < pl.length; i++) L += D[i] = dist(pl[i - 1], pl[i]); if (L < 1e-6) return [pl[0].slice()]; const n = Math.max(1, Math.round(L / step)), out = [];
    kov: for (let i = 0; i <= n; i++) { let s = L * i / n; if (s <= 0) { out.push(pl[0].slice()); continue; } for (let j = 1; j < pl.length; j++) { const d = D[j]; if (s <= d) { const k = d ? s / d : 0; out.push([pl[j-1][0] + (pl[j][0] - pl[j-1][0]) * k, pl[j-1][1] + (pl[j][1] - pl[j-1][1]) * k]); continue kov; } s -= d; } out.push(pl[pl.length - 1].slice()); } return out; }
  function pointAt(pl, s) { if (s <= 0) return pl[0].slice(); for (let i = 1; i < pl.length; i++) { const d = dist(pl[i - 1], pl[i]); if (s <= d) { const k = d ? s / d : 0; return [pl[i-1][0] + (pl[i][0] - pl[i-1][0]) * k, pl[i-1][1] + (pl[i][1] - pl[i-1][1]) * k]; } s -= d; } return pl[pl.length - 1].slice(); }
  function sliceS(pl, s0, s1) { const out = [pointAt(pl, s0)]; let acc = 0; for (let i = 1; i < pl.length; i++) { acc += dist(pl[i - 1], pl[i]); if (acc > s0 + 1e-6 && acc < s1 - 1e-6) out.push(pl[i].slice()); } out.push(pointAt(pl, s1)); return out; }
  function tangentAt(pl, s) { const L = plLen(pl), a = pointAt(pl, Math.max(0, s - 1)), b = pointAt(pl, Math.min(L, s + 1)); return norm(sub(b, a)); }
  function offsetPl(pl, off) { const out = []; for (let i = 0; i < pl.length; i++) { const a = pl[Math.max(0, i - 1)], b = pl[Math.min(pl.length - 1, i + 1)]; const r = right(norm(sub(b, a))); out.push(add(pl[i], mul(r, off))); } return out; }
  function closestOnPl(pl, p) { let best = {d: 1e9, s: 0, q: null}, acc = 0;
    for (let i = 1; i < pl.length; i++) { const a = pl[i - 1], b = pl[i], ab = sub(b, a), L2 = ab[0] * ab[0] + ab[1] * ab[1]; let t = L2 ? ((p[0] - a[0]) * ab[0] + (p[1] - a[1]) * ab[1]) / L2 : 0; t = Math.max(0, Math.min(1, t));
      const q = [a[0] + ab[0] * t, a[1] + ab[1] * t], d = dist(p, q); const sl = Math.sqrt(L2); if (d < best.d) best = {d, s: acc + sl * t, q}; acc += sl; }
    return best; }
  function segX(a, b, c, d) { const r = sub(b, a), s = sub(d, c), den = r[0] * s[1] - r[1] * s[0]; if (Math.abs(den) < 1e-9) return null;
    const t = ((c[0] - a[0]) * s[1] - (c[1] - a[1]) * s[0]) / den, u = ((c[0] - a[0]) * r[1] - (c[1] - a[1]) * r[0]) / den;
    return (t >= 0 && t <= 1 && u >= 0 && u <= 1) ? {t, u, p: add(a, mul(r, t))} : null; }
  // ellipszis (körforgalom): param a → pont
  function ell(rb, a, extra) { const c = Math.cos(rb.rot), s = Math.sin(rb.rot), x = (rb.rx + extra) * Math.cos(a), y = (rb.ry + extra) * Math.sin(a); return [rb.x + x * c - y * s, rb.y + x * s + y * c]; }
  function ellParam(rb, p) { const c = Math.cos(-rb.rot), s = Math.sin(-rb.rot), dx = p[0] - rb.x, dy = p[1] - rb.y, x = dx * c - dy * s, y = dx * s + dy * c; return Math.atan2(y / rb.ry, x / rb.rx); }
  function inEll(rb, p, extra) { const c = Math.cos(-rb.rot), s = Math.sin(-rb.rot), dx = p[0] - rb.x, dy = p[1] - rb.y, x = dx * c - dy * s, y = dx * s + dy * c; return (x / (rb.rx + extra)) ** 2 + (y / (rb.ry + extra)) ** 2 < 1; }
  const wrap = a => { while (a <= -Math.PI) a += 2 * Math.PI; while (a > Math.PI) a -= 2 * Math.PI; return a; };

  function build(T, FEL) {
    FEL = FEL || (T.FELULET === undefined ? null : T.FELULET);
    const errors = [], warns = [];
    const RB = T.ROUNDABOUTS.map((r, i) => ({i, x: r[0], y: r[1], rx: r[2], ry: r[3], rot: r[4] * Math.PI / 180, nev: r[5], palma: r[6], arms: []}));
    // ---------- csomópontok és utcák (a tervrajz úthálózata: NODES + STREETS) ----------
    const NODES = T.NODES, deg = {};
    T.STREETS.forEach(st => { deg[st[0]] = (deg[st[0]] || 0) + 1; deg[st[1]] = (deg[st[1]] || 0) + 1; });
    const J = []; const jIdx = {};
    Object.keys(NODES).forEach(k => { const n = NODES[k]; if (n.rb === null || n.rb === undefined) { if (!n.x) { jIdx[k] = J.length; J.push({id: J.length, key: k, p: n.p.slice(), deg: deg[k] || 0}); } } });
    Object.keys(NODES).forEach(k => { if (!deg[k]) warns.push('Használatlan csomópont: ' + k); });
    // csomópontonként a legkisebb szög az utcák között (hegyes szögnél több hely kell a kanyarhoz)
    const minAng = {};
    Object.keys(NODES).forEach(k => { const dirs = []; T.STREETS.forEach(st => { if (st[0] !== k && st[1] !== k) return; const pts = [NODES[st[0]].p].concat(st[3].via || []).concat([NODES[st[1]].p]); const pl = smoothPts(pts); dirs.push(st[0] === k ? tangentAt(pl, 0) : mul(tangentAt(pl, plLen(pl)), -1)); });
      let m = 180; for (let a = 0; a < dirs.length; a++) for (let b = a + 1; b < dirs.length; b++) m = Math.min(m, Math.acos(Math.max(-1, Math.min(1, dirs[a][0] * dirs[b][0] + dirs[a][1] * dirs[b][1]))) * 180 / Math.PI); minAng[k] = m; });
    const jr = k => { const anyMain = T.STREETS.some(st => (st[0] === k || st[1] === k) && st[2] === 'fo'); if (deg[k] <= 2) return 6; const base = anyMain ? JR : 8; return base + (minAng[k] < 60 ? 9 : minAng[k] < 75 ? 5 : 0); };
    const edges = [];
    T.STREETS.forEach((st, si) => {
      const [ka, kb, kind, o] = st; const A = NODES[ka], B = NODES[kb];
      if (!A || !B) { errors.push('Ismeretlen csomópont: ' + ka + '–' + kb); return; }
      let pl = smoothPts([A.p].concat(o.via || []).concat([B.p]));
      let ea, eb;
      // körforgalom: levágjuk a gyűrű külső széléig
      const clipRb = (pl, rb, fromStart) => { const r = RB[rb]; if (fromStart) { let k = 0; while (k < pl.length - 1 && inEll(r, pl[k], 12)) k++; let a2 = pl[k], b2 = pl[Math.max(0, k - 1)]; for (let it = 0; it < 24; it++) { const m = mul(add(a2, b2), .5); if (inEll(r, m, 12)) b2 = m; else a2 = m; } return [a2].concat(pl.slice(k + 1)); }
        return clipRb(pl.slice().reverse(), rb, true).reverse(); };
      if (A.rb !== null && A.rb !== undefined) { pl = clipRb(pl, A.rb, true); ea = {type: 'rb', id: A.rb}; }
      if (B.rb !== null && B.rb !== undefined) { pl = clipRb(pl, B.rb, false); eb = {type: 'rb', id: B.rb}; }
      pl = resample(pl, 2); let L = plLen(pl), s0 = 0, s1 = L;
      if (!ea) { if (A.x) ea = {type: 'kijarat'}; else if (deg[ka] < 2) ea = {type: 'vege'}; else { ea = {type: 'j', id: jIdx[ka]}; s0 = jr(ka); } }
      if (!eb) { if (B.x) eb = {type: 'kijarat'}; else if (deg[kb] < 2) eb = {type: 'vege'}; else { eb = {type: 'j', id: jIdx[kb]}; s1 = L - jr(kb); } }
      if (s1 - s0 < 6) { errors.push('Túl rövid utca: ' + ka + '–' + kb); return; }
      edges.push({id: edges.length, road: ka + '–' + kb, kind, bike: !!o.bike, oneway: !!o.oneway, ovaros: !!o.ovaros, busz: !!o.busz, allomas: !!o.allomas, pl: resample(sliceS(pl, s0, s1), 2), full: pl, A: ea, B: eb});
    });
    edges.forEach(e => { ['A', 'B'].forEach(k => { if (e[k].type === 'vege') errors.push('ZSÁKUTCA: ' + e.road); }); });
    // utcák nem keresztezhetik egymást csomópont nélkül
    for (let a = 0; a < edges.length; a++) for (let b = a + 1; b < edges.length; b++) { const A = edges[a].pl, B = edges[b].pl; let hit = null;
      for (let i = 1; i < A.length && !hit; i++) for (let j = 1; j < B.length && !hit; j++) { const x = segX(A[i - 1], A[i], B[j - 1], B[j]); if (x) hit = x.p; }
      if (hit) errors.push('KERESZTEZÉS CSOMÓPONT NÉLKÜL: ' + edges[a].road + ' × ' + edges[b].road + ' itt: ' + hit.map(Math.round).join(',')); }
    // csomópontban a beérkező utcák szöge ne legyen túl hegyes
    J.forEach(j => { const dirs = []; edges.forEach(e => { if (e.A.type === 'j' && e.A.id === j.id) dirs.push({d: tangentAt(e.full, 0), r: e.road}); if (e.B.type === 'j' && e.B.id === j.id) dirs.push({d: mul(tangentAt(e.full, plLen(e.full)), -1), r: e.road}); });
      for (let a = 0; a < dirs.length; a++) for (let b = a + 1; b < dirs.length; b++) { const ang = Math.acos(Math.max(-1, Math.min(1, dirs[a].d[0] * dirs[b].d[0] + dirs[a].d[1] * dirs[b].d[1]))) * 180 / Math.PI; if (ang < 35) warns.push('Hegyes szög (' + Math.round(ang) + '°) itt: ' + j.key + ' – ' + dirs[a].r + ' / ' + dirs[b].r); } });
    // ---------- sávok ----------
    const lanes = [];
    const mkLane = o => { o.id = lanes.length; o.len = plLen(o.pl); o.next = []; o.prev = []; lanes.push(o); return o; };
    edges.forEach(e => { const off = e.oneway ? 0 : (e.kind === 'fo' ? OFF_MAIN : OFF_LOCAL);
      e.fw = mkLane({type: 'sav', edge: e.id, kind: e.kind, busz: e.busz, pl: offsetPl(e.pl, off), from: e.A, to: e.B, dir: 1});
      if (!e.oneway) e.bw = mkLane({type: 'sav', edge: e.id, kind: e.kind, pl: offsetPl(e.pl.slice().reverse(), off), from: e.B, to: e.A, dir: -1}); });
    const link = (a, b) => { if (!a.next.includes(b.id)) { a.next.push(b.id); b.prev.push(a.id); } };
    function connector(a, b, type, extra) { // a sáv végéből b sáv elejébe sima ív
      const p0 = a.pl[a.pl.length - 1], p1 = b.pl[0], ta = tangentAt(a.pl, a.len), tb = tangentAt(b.pl, 0), d = dist(p0, p1);
      // a két érintő metszéspontja felé húzzuk az ívet (lekerekített sarok), így a kanyar sugara a lehető legnagyobb
      let k0 = d * 0.45, k1 = d * 0.45; const den = ta[0] * tb[1] - ta[1] * tb[0];
      if (Math.abs(den) > 0.05) { const w = sub(p1, p0), t = (w[0] * tb[1] - w[1] * tb[0]) / den, u = (w[0] * ta[1] - w[1] * ta[0]) / den; if (t > 0 && u > 0) { k0 = t * 0.6; k1 = u * 0.6; } }
      k0 = Math.max(1.5, Math.min(k0, d * 1.2)); k1 = Math.max(1.5, Math.min(k1, d * 1.2));
      const pl = resample(cubic(p0, add(p0, mul(ta, k0)), sub(p1, mul(tb, k1)), p1, 30), 1.2);
      const c = mkLane(Object.assign({type, kind: a.kind === 'fo' && b.kind === 'fo' ? 'fo' : 'mellek', pl}, extra || {})); link(a, c); link(c, b); return c; }
    // kereszteződések
    J.forEach(j => {
      const ins = lanes.filter(l => l.type === 'sav' && l.to.type === 'j' && l.to.id === j.id), outs = lanes.filter(l => l.type === 'sav' && l.from.type === 'j' && l.from.id === j.id);
      j.ins = ins.map(l => l.id); j.outs = outs.map(l => l.id); j.conns = [];
      ins.forEach(a => outs.forEach(b => { if (a.edge === b.edge) return; // U-fordulás kereszteződésben TILOS
        const ta = tangentAt(a.pl, a.len), tb = tangentAt(b.pl, 0), cr = ta[0] * tb[1] - ta[1] * tb[0], dt = ta[0] * tb[0] + ta[1] * tb[1];
        const fordul = dt > 0.7 ? 'egyenes' : (cr > 0 ? 'jobbra' : 'balra');
        if (dt < -0.6) return; // 127°-nál élesebb kanyar (majdnem visszafordulás): tilos – ilyenkor a következő körforgalomban fordul
        const c = connector(a, b, 'kanyar', {j: j.id, fordul}); j.conns.push(c.id); }));
    });
    // körforgalmak
    RB.forEach(rb => {
      const R0 = RING_W; const pts = []; // {a, kind:'be'|'ki', lane}
      lanes.filter(l => l.type === 'sav').forEach(l => {
        if (l.to.type === 'rb' && l.to.id === rb.i) { const e = l.pl[l.pl.length - 1]; rb.arms.push(e); const a = ellParam(rb, e); pts.push({a: wrap(a - 0.0), kind: 'be', lane: l}); }
        if (l.from.type === 'rb' && l.from.id === rb.i) { const e = l.pl[0]; const a = ellParam(rb, e); pts.push({a: wrap(a), kind: 'ki', lane: l}); } });
      if (!pts.length) return;
      // gyűrű pontjai a menetirány (csökkenő paraméter) szerint; a be- és kijáratot kicsit eltoljuk a sávhoz
      const dl = 10 / ((rb.rx + rb.ry) / 2 + R0); pts.forEach(p => { p.ra = wrap(p.kind === 'be' ? p.a - dl : p.a + dl); });
      pts.sort((x, y) => y.ra - x.ra);
      // gyűrű-szakaszok: minden ponttól a következőig (csökkenő irány)
      const ringNodes = pts.map(p => ({p, pos: ell(rb, p.ra, R0)}));
      const segs = ringNodes.map((n, k) => { const m = ringNodes[(k + 1) % ringNodes.length]; let a0 = n.p.ra, a1 = m.p.ra; if (a1 >= a0) a1 -= 2 * Math.PI; if (ringNodes.length === 1) a1 = a0 - 2 * Math.PI;
        const pl = []; const N = Math.max(4, Math.ceil((a0 - a1) * (rb.rx + R0) / 2)); for (let i = 0; i <= N; i++) pl.push(ell(rb, a0 + (a1 - a0) * i / N, R0));
        return mkLane({type: 'gyuru', rb: rb.i, kind: 'fo', pl: resample(pl, 1.5)}); });
      segs.forEach((s, k) => link(s, segs[(k + 1) % segs.length]));
      ringNodes.forEach((n, k) => { const into = segs[k], from = segs[(k - 1 + segs.length) % segs.length];
        if (n.p.kind === 'be') { // behajtás: jobbra kanyarodva a gyűrűbe (elsőbbségadás!)
          const c = connector(n.p.lane, into, 'behajtas', {rb: rb.i, elsobbseg: true}); c.yieldTo = from.id; }
        else { connector(from, n.p.lane, 'kihajtas', {rb: rb.i}); } });
      rb.ringLanes = segs.map(s => s.id);
    });
    // ---------- ellenőrzések: autós hálózat ----------
    lanes.forEach(l => { if (!l.next.length && !(l.to && l.to.type === 'kijarat')) errors.push('ELAKADÓ SÁV: ' + l.type + ' #' + l.id + ' vége ' + l.pl[l.pl.length - 1].map(Math.round).join(',')); });
    // erős összefüggőség (a kijáratokat virtuálisan összekötjük: kimegy a városból, és visszajön)
    const sinks = lanes.filter(l => l.to && l.to.type === 'kijarat').map(l => l.id), sources = lanes.filter(l => l.from && l.from.type === 'kijarat').map(l => l.id);
    const adj = lanes.map(l => l.next.slice()); sinks.forEach(s => sources.forEach(t => adj[s].push(t)));
    const radj = lanes.map(() => []); adj.forEach((ns, i) => ns.forEach(n => radj[n].push(i)));
    const bfs = (start, g) => { const seen = new Uint8Array(lanes.length), q = [start]; seen[start] = 1; while (q.length) { const x = q.pop(); g[x].forEach(y => { if (!seen[y]) { seen[y] = 1; q.push(y); } }); } return seen; };
    const s0 = lanes.findIndex(l => l.type === 'sav' && l.kind === 'fo'); const f = bfs(s0, adj), b = bfs(s0, radj);
    const unreach = lanes.filter(l => !(f[l.id] && b[l.id]));
    if (unreach.length) errors.push('NEM MINDEN SÁV ÉRHETŐ EL MINDENHONNAN: ' + unreach.length + ' sáv (pl. #' + unreach.slice(0, 5).map(l => l.id).join(', #') + ')');
    // élesség: kanyarív legkisebb sugara
    lanes.filter(l => l.type !== 'sav').forEach(l => { let minR = 1e9; for (let i = 2; i < l.pl.length; i++) { const a = l.pl[i - 2], bb = l.pl[i - 1], c = l.pl[i]; const ab = dist(a, bb), bc = dist(bb, c), ca = dist(c, a); const ar = Math.abs((bb[0] - a[0]) * (c[1] - a[1]) - (bb[1] - a[1]) * (c[0] - a[0])) / 2; if (ar > 1e-6) minR = Math.min(minR, ab * bc * ca / (4 * ar)); }
      l.minR = minR; if (minR < 2.5) warns.push('Éles ív (' + l.type + ' #' + l.id + ', sugár ' + minR.toFixed(1) + ')'); });
    // ---------- útvonaltervező ----------
    function route(fromLane, toLane, onlyMain, car) {
      const D = new Float64Array(lanes.length).fill(Infinity), P = new Int32Array(lanes.length).fill(-1), done = new Uint8Array(lanes.length);
      D[fromLane] = 0; const heap = [[0, fromLane]];
      while (heap.length) { heap.sort((x, y) => y[0] - x[0]); const [d, u] = heap.pop(); if (done[u]) continue; done[u] = 1; if (u === toLane) break;
        lanes[u].next.forEach(v => { if (onlyMain && lanes[v].kind !== 'fo') return; if (car && (lanes[v].busz || (lanes[v].next.length === 1 && lanes[lanes[v].next[0]].busz))) return; const nd = d + lanes[v].len; if (nd < D[v]) { D[v] = nd; P[v] = u; heap.push([nd, v]); } }); }
      if (!isFinite(D[toLane])) return null; const path = []; for (let x = toLane; x !== -1; x = P[x]) path.push(x); return path.reverse(); }
    function nearestLane(p, filter) { let best = null; lanes.forEach(l => { if (l.type !== 'sav' || (filter && !filter(l))) return; const c = closestOnPl(l.pl, p); if (!best || c.d < best.d) best = {lane: l.id, s: c.s, d: c.d}; }); return best; }
    // ---------- buszjáratok: csomópontok sorozata; csak főúton, körforgalomban fordulhat ----------
    const laneOf = (ka, kb) => { const e = edges.find(e => e.road === ka + '–' + kb || e.road === kb + '–' + ka); if (!e) return null; const fw = e.road === ka + '–' + kb; return fw ? e.fw : (e.oneway ? null : e.bw); };
    const bus = (T.BUSLINES || []).map(bl => {
      const ut = bl.ut, seq = [];
      for (let i = 0; i < ut.length - 1; i++) { if (NODES[ut[i]].rb !== null && NODES[ut[i]].rb !== undefined && NODES[ut[i + 1]].rb !== null && NODES[ut[i + 1]].rb !== undefined && false) continue;
        const l = laneOf(ut[i], ut[i + 1]); if (!l) { errors.push('Busz ' + bl.nev + ': nincs út ' + ut[i] + '→' + ut[i + 1]); return {szin: bl.szin, nev: bl.nev, ok: false, path: []}; }
        if (l.kind !== 'fo') errors.push('Busz ' + bl.nev + ': mellékutcán menne (' + ut[i] + '→' + ut[i + 1] + ')'); seq.push(l.id); }
      let path = [seq[0]];
      for (let i = 0; i < seq.length - 1; i++) { const r = route(seq[i], seq[i + 1], true); if (!r) { errors.push('Busz ' + bl.nev + ': nem jut át ' + ut[i + 1] + '-n'); return {szin: bl.szin, nev: bl.nev, ok: false, path: []}; }
        path = path.concat(r.slice(1)); }
      // a végén a fordulóban visszaér az elejére (körjárat)
      const back = route(seq[seq.length - 1], seq[0], true); if (!back) errors.push('Busz ' + bl.nev + ': a fordulóból nem tud újraindulni'); else path = path.concat(back.slice(1, -1));
      // megállók: minden 2. útszakasz közepén, mindkét irányban (a menetirány jobb oldalán)
      const stops = []; seq.forEach((lid, i) => { const l = lanes[lid]; if (edges[l.edge].allomas) stops.push({lane: lid, s: l.len * 0.6, p: pointAt(l.pl, l.len * 0.6), allomas: true}); else if (!l.busz && l.len > 40 && i % 2 === 0) stops.push({lane: lid, s: l.len * 0.55, p: pointAt(l.pl, l.len * 0.55)}); });
      return {szin: bl.szin, nev: bl.nev, ok: true, path, stops};
    });
    const laneBB = lanes.map(l => { let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; l.pl.forEach(p => { x0 = Math.min(x0, p[0]); y0 = Math.min(y0, p[1]); x1 = Math.max(x1, p[0]); y1 = Math.max(y1, p[1]); }); return [x0 - 1.5, y0 - 1.5, x1 + 1.5, y1 + 1.5]; });
    function crossesLane(a, b) { const bx0 = Math.min(a[0], b[0]), by0 = Math.min(a[1], b[1]), bx1 = Math.max(a[0], b[0]), by1 = Math.max(a[1], b[1]);
      for (let k = 0; k < lanes.length; k++) { const bb = laneBB[k]; if (bb[0] > bx1 || bb[2] < bx0 || bb[1] > by1 || bb[3] < by0) continue; const pl = lanes[k].pl;
        for (let i = 1; i < pl.length; i++) { if (segX(a, b, pl[i - 1], pl[i])) return true; } } return false; }
    function nearLane(p, r) { for (let k = 0; k < lanes.length; k++) { const bb = laneBB[k]; if (p[0] < bb[0] - r || p[0] > bb[2] + r || p[1] < bb[1] - r || p[1] > bb[3] + r) continue; if (closestOnPl(lanes[k].pl, p).d < r) return true; } return false; }
    // ---------- gyalogos hálózat: a kész felületből (felulet_adat.js, készíti: eszkozok/varos_teszt/felulet.py) ----------
    // A járda közepe = az aszfalt széle párhuzamosan eltolva, ezért sosem lóg az útra; átkelés csak zebrán; a bejárat az épület ajtaja előtt van.
    if (!FEL) return {W, H, RB, J, edges, lanes, errors, warns}; // csak az úthálózat (a felület elkészítéséhez)
    const walk = {nodes: FEL.pontok.map(p => p.slice()), links: FEL.utak.map(u => ({a: u[0], b: u[1], type: FEL.tipus[u[2]], len: dist(FEL.pontok[u[0]], FEL.pontok[u[1]])}))};
    // PALLÓK a homokon: egyenes vonalban, a sétánytól a víz felé (a gyalogút pontjai rákerülnek a palló közepére)
    const PALLO = []; { const N = walk.nodes, v = (ids, a, b) => ids.forEach((i, k) => { const u = ids.length > 1 ? k / (ids.length - 1) : 0; N[i] = [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u]; }), itt = (i, x, y) => N[i] && Math.hypot(N[i][0] - x, N[i][1] - y) < .6;
      if (itt(187, 180, 450) && itt(9, 147, 342) && itt(490, 243, 520) && itt(165, 216, 566)) { v([190, 189, 188, 187], [187.6, 447.35], [163.2, 455.4]); v([191, 192, 193, 194, 195, 196], [187.8, 447.3], [173.5, 452]); v([9, 10, 11, 28, 25, 26, 27], [146, 342], [153, 342]); v([38, 37, 36, 35, 34, 33, 32, 31, 30, 29], [153.4, 342], [165.4, 341.6]); v([39, 40, 41], [156.5, 342.1], [165.6, 341.4]); v([493, 492, 491, 490], [236.4, 530.6], [238.3, 512.2]);
        v([457, 456, 455, 454, 422, 423, 424, 425, 426, 427, 428, 429, 430, 431, 432, 433, 434, 435, 436, 437], [241.5, 540.7], [215.2, 520.9]); v([170, 171], [215.8, 566.9], [212.6, 566]); v([172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186], [210.4, 566], [178.4, 566]); v([165, 166, 167, 168, 169], [216.2, 566.2], [210.4, 585.4]); v([351, 352, 353, 354], [211.0, 585.8], [212.8, 586.9]);
        PALLO.push({nev: 'strand', P: [[188.6, 447.0], [161.4, 456.0]], w: 2.6, kor: 1, veg: 4.6}, {nev: 'molo1', P: [[166.0, 342], [142.5, 342]], w: 3.0, kor: 1, y: [.16, .16, .66]}, {nev: 'steg', P: [[243.0, 541.8], [213.4, 519.6]], w: 2.6, kor: 1, veg: 4.6, viz: 1}, {nev: 'bode', P: [[206.6, 474.7]].concat(Array.from({length: 24}, (_, i) => { const t = (69 - i * 3) * Math.PI / 180; return [210.5 + 27 * Math.cos(t), 504 - 27 * Math.sin(t)]; }), [[237.5, 537.8]]), w: 4.3}, {nev: 'molo2', P: [[218.2, 566], [211.2, 566]], w: 3.0, y: [.16, .16, .66]}, {nev: 'ut2', P: [169, 354, 355, 356, 357, 358, 359, 360].map(i => N[i].slice()), w: 2.6}, {nev: 'molout', P: [[216.6, 564.9], [210.0, 586.8]], w: 2.5, kor: 1}); walk.links.forEach(k => { k.len = dist(N[k.a], N[k.b]); }); } }
    // a hosszú móló oldalából a vízbe vezető, sehova nem érő ösvény kimarad; a templom sarkánál az út kijjebb kerül a faltól
    { const N = walk.nodes, viz = p => p[0] > 166.5 && p[0] < 177.6 && p[1] > 559 && p[1] < 565.6; walk.links = walk.links.filter(l => !(viz(N[l.a]) || viz(N[l.b]))); N.forEach(p => { if (Math.hypot(p[0] - 327.9, p[1] - 211.4) < 3.6) { p[0] -= .22; p[1] += .75; } }); }
    // LAKÓPARKOK: a házak közötti ösvények is járhatók (park_adat.js)
    // 1234a: széles fasétány a pálmás sétány végétől egyenesen a bódék előtt a mólóig
    const bodeUt = () => { const N = walk.nodes; if (!N[493] || !N[257] || dist(N[490], [238.3, 512.2]) > 1.5 || dist(N[257], [205, 474]) > 1.5) return; [[490, 511], [491, 518], [492, 524.5], [493, 531]].forEach(([i, z]) => { N[i] = [237.5, z]; }); let e = 490; [[237.5, 504.5], [236.58, 497], [233.88, 490.5], [229.59, 484.9], [224, 480.62], [217.5, 477.92], [211.5, 476.1]].forEach(q => { N.push(q); walk.links.push({a: e, b: N.length - 1, type: 'gyalogut', len: dist(N[e], q)}); e = N.length - 1; }); walk.links.push({a: e, b: 257, type: 'gyalogut', len: dist(N[e], N[257])}); walk.links.forEach(k => { if ([490, 491, 492, 493].includes(k.a) || [490, 491, 492, 493].includes(k.b)) k.len = dist(N[k.a], N[k.b]); }); };
    { const PK = root.PARKOK; if (PK && !root.PARK_NE) { const N = walk.nodes, uj = q => N.push(q.slice()) - 1, el = (a, b) => walk.links.push({a, b, type: 'park', len: dist(N[a], N[b])}), vonal = (a, b, q0, q1) => { const n = Math.max(1, Math.round(dist(q0, q1) / 6)); let e = a; for (let i = 1; i < n; i++) { const m = uj([q0[0] + (q1[0] - q0[0]) * i / n, q0[1] + (q1[1] - q0[1]) * i / n]); el(e, m); e = m; } el(e, b); }; PK.forEach(p => { const hu = p.kis ? null : p.h.map(uj);
      // a tér közepén (szökőkút, napóra, pergola, fa) NEM megyünk át: körben, a tárgy és a padok közötti gyűrűn lehet járni
      const rr = p.R * (p.kis ? .9 : p.R > 5 ? .66 : .74), sz = q => Math.atan2(q[1] - p.c[1], q[0] - p.c[0]), gy = []; const gyuru = a => { const v = gy.find(q => Math.abs(Math.atan2(Math.sin(q.a - a), Math.cos(q.a - a))) < .12); if (v) return v.n; const n = uj([p.c[0] + Math.cos(a) * rr, p.c[1] + Math.sin(a) * rr]); gy.push({a, n}); return n; };
      if (hu) { hu.forEach((a, i) => el(a, hu[(i + 1) % hu.length])); p.ku.forEach(k => { const c = gyuru(sz(p.h[k])); vonal(c, hu[k], N[c], p.h[k]); }); }
      p.be.forEach(b => { let e = b.n; for (let i = 1; i < b.P.length - 1; i++) { const m = uj(b.P[i]); el(e, m); e = m; } const v = hu ? hu[b.h] : gyuru(sz(b.P[b.P.length - 2])); el(e, v); });
      for (let i = 0; i < 12; i++) gyuru(-Math.PI + (i + .5) / 12 * Math.PI * 2); gy.sort((a, b) => a.a - b.a); gy.forEach((q, i) => el(q.n, gy[(i + 1) % gy.length].n)); }); } }
    if (walk.nodes.length > 493) bodeUt();
    // 1232c: a hibakereső szerint ez a három ösvényszakasz házon vagy bódén menne át: arra ne vezessen út
    { const N = walk.nodes, ROSSZ = [[594.5, 568.71], [411.41, 557.71], [293.05, 206.28]]; walk.links = walk.links.filter(l => { if (l.type !== 'park' && l.type !== 'sikator') return true; const a = N[l.a], b = N[l.b], L = dist(a, b) || .01; return !ROSSZ.some(q => { const t = Math.max(0, Math.min(1, ((q[0] - a[0]) * (b[0] - a[0]) + (q[1] - a[1]) * (b[1] - a[1])) / L / L)); return Math.hypot(a[0] + (b[0] - a[0]) * t - q[0], a[1] + (b[1] - a[1]) * t - q[1]) < .15; }); }); }
    const zebras = walk.links.filter(k => k.type === 'zebra').map(k => [walk.nodes[k.a], walk.nodes[k.b]]);
    const buildings = FEL.epuletek.map(b => ({emo: b.emo, nev: b.nev, p: b.p.slice(), targy: b.targy, node: b.pont, rot: b.rot})); buildings.forEach(b => { if (b.nev === 'Templom') { b.p[0] -= .5; b.p[1] -= 2.6; } }); // a tornya ne lógjon a mellette vezető sikátorba
    // gyalogos összefüggőség
    const wadj = walk.nodes.map(() => []); walk.links.forEach(k => { wadj[k.a].push(k.b); wadj[k.b].push(k.a); });
    const comp = new Int32Array(walk.nodes.length).fill(-1); const csize = []; for (let i = 0; i < walk.nodes.length; i++) { if (comp[i] >= 0) continue; const c = csize.length; let n = 0; const q = [i]; comp[i] = c; while (q.length) { const x = q.pop(); n++; wadj[x].forEach(y => { if (comp[y] < 0) { comp[y] = c; q.push(y); } }); } csize.push(n); }
    const big = csize.indexOf(Math.max(...csize)); const ws = comp.map(c => c === big ? 1 : 0); walk.comp = comp; walk.big = big;
    buildings.forEach(bd => { if (!ws[bd.node]) errors.push('GYALOG NEM ÉRHETŐ EL: ' + bd.nev); });
    const islands = walk.nodes.filter((_, i) => !ws[i]).length; if (islands) warns.push(islands + ' járdapont külön szigeten (pl. a térkép szélén)');
    // ---------- parkolósáv: kijelölt helyek az út szélén (kereszteződéstől, zebrától, buszmegállótól távol) ----------
    const FEL_UT = {fo: 7.25, mellek: 6.0}, BAY = 6; const parkLat = l => FEL_UT[l.kind] - 1.2 - (l.kind === 'fo' ? OFF_MAIN : OFF_LOCAL);
    const bays = []; let pr = 4711; const prnd = () => { pr = (pr * 16807) % 2147483647; return pr / 2147483647; };
    lanes.forEach(l => { if (l.type !== 'sav' || l.busz || edges[l.edge].oneway || edges[l.edge].ovaros || l.len < 32) return;
      const tilt = [[-1, 13], [l.len - 13, l.len + 1]]; FEL.zebrak.forEach(z => { if (z.el !== l.edge) return; const s = closestOnPl(l.pl, z.p).s; tilt.push([s - 7.5, s + 5.5]); }); (FEL.bicajAt || []).forEach(z => { if (z.el !== l.edge) return; const s = closestOnPl(l.pl, z.p).s; tilt.push([s - 5, s + 5]); });
      bus.forEach(b => (b.stops || []).forEach(st => { if (st.lane === l.id) tilt.push([st.s - 11, st.s + 11]); })); tilt.sort((a, b) => a[0] - b[0]);
      let c = 0; const run = (a, b) => { const n = Math.floor((b - a) / BAY); if (n < 1) return; const s0 = (a + b - n * BAY) / 2; const id = bays.length; for (let i = 0; i < n; i++) bays.push({lane: l.id, s: s0 + (i + .5) * BAY, run: id, i, n, allo: false, lat: parkLat(l)}); };
      tilt.forEach(t => { if (t[0] > c) run(c, t[0]); c = Math.max(c, t[1]); }); });
    // néhány helyen mindig áll autó (a lakóké); a többi szabad az éppen érkezőknek
    bays.forEach((b, k) => { if (prnd() < .3) b.allo = true; });
    // ---------- bicikli ----------
    const bike = edges.filter(e => e.bike || e.kind === 'mellek').map(e => e.id);
    return {W, H, RB, J, edges, lanes, walk, PALLO, zebras, buildings, bus, bike, errors, warns, route, nearestLane, crossesLane, bays, util: {pointAt, plLen, dist, tangentAt, closestOnPl}};
  }
  const API = {build};
  if (typeof module !== 'undefined' && module.exports) module.exports = API; else root.UTGRAF = API;
})(typeof globalThis !== 'undefined' ? globalThis : this);
