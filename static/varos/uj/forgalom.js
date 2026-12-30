/* TutorIA Island – 1. város: FORGALOM (autók, buszok, gyalogosok) az úthálózat-gráfon.
 * Szabályok: járművek csak sávon/íven mennek; kereszteződésbe csak akkor hajtanak be, ha az ívük nem ütközik
 * egy bent lévővel ÉS a kijárati sávban van hely; körforgalomba elsőbbségadással; zebránál megállnak, ha gyalogos megy át.
 * Minden autónak célja van (otthon → munka/bolt → otthon), parkolóhelyre áll be, majd továbbmegy. */
(function (root) {
  'use strict';
  function Forgalom(G, T, opt) {
    opt = opt || {}; let seed = opt.seed || 7; const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
    const U = G.util, L = G.lanes, dist = U.dist;
    const CAR_LEN = 4.4, BUS_LEN = 11, GAP = 2.2, NEZIDO = 2.7; const api = {elenk: 1, akadaly: null}; /* akadaly: [[x, z, sugár]] – a szülő és a húzott bőrönd hazaérkezéskor, ezeket a járókelők kikerülik */ // elenk: napszak szerinti élénkség (0–1)
    // ---- kereszteződés-ütközések előre kiszámolva: két ív ütközik, ha metszik egymást vagy ugyanabba a sávba futnak ----
    const conflicts = new Map();
    const DOB = L.map(l => { let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9; for (const p of l.pl) { if (p[0] < x0) x0 = p[0]; if (p[0] > x1) x1 = p[0]; if (p[1] < y0) y0 = p[1]; if (p[1] > y1) y1 = p[1]; } return [x0, x1, y0, y1]; }); // sávonként a befoglaló téglalap (gyors kizáráshoz)
    function crosses(a, b) { const A = DOB[a.id], B = DOB[b.id]; if (A[0] > B[1] + 3.4 || B[0] > A[1] + 3.4 || A[2] > B[3] + 3.4 || B[2] > A[3] + 3.4) return false; for (const p of a.pl) for (const q of b.pl) { const x = p[0] - q[0], y = p[1] - q[1]; if (x * x + y * y < 11.56) return true; } return false; }
    G.J.forEach(j => { const cs = (j.conns || []).map(id => L[id]); cs.forEach(a => { const set = new Set(); cs.forEach(b => { if (a === b) return; if (a.prev[0] === b.prev[0]) return; // ugyanabból a sávból: egymás mögött mennek
      if (a.next[0] === b.next[0] || crosses(a, b)) set.add(b.id); }); conflicts.set(a.id, set); }); });
    // behajtó íveken a „várakozó vonal”: az utolsó pont, ahol a jármű eleje még nem lóg bele a körbe
    L.forEach(c => { if (c.type !== 'behajtas') return; const ring = [L[c.yieldTo], L[c.next[0]]]; let acc = 0, ys = 0;
      for (let i = 0; i < c.pl.length; i++) { if (i) acc += dist(c.pl[i - 1], c.pl[i]); const dm = Math.min(...ring.map(r => U.closestOnPl(r.pl, c.pl[i]).d)); if (dm < 3.4) break; ys = acc; }
      c.yieldS = Math.max(0, ys - .3); });
    // testvér-ívek (ugyanabból a sávból indulnak): hol válnak szét annyira, hogy két autó elfér egymás mellett
    const diverge = new Map();
    L.forEach(l => { if (l.next.length < 2) return; l.next.forEach(a => l.next.forEach(b => { if (a === b) return; const A = L[a], B = L[b]; let acc = 0, ds = A.len;
      for (let i = A.pl.length - 1; i >= 0; i--) { if (U.closestOnPl(B.pl, A.pl[i]).d < 3.0) { ds = 0; for (let k = 1; k <= i; k++) ds += dist(A.pl[k - 1], A.pl[k]); break; } }
      diverge.set(a + ':' + b, ds); })); });
    let time = 0; const occ = new Map(); // ív id -> jármű halmaz
    const waiting = new Set();
    const onLane = L.map(() => []);   // sávonként a járművek
    // ---- zebrák: melyik sáv melyik pontján megy át ----
    const zebra = G.zebras.map((z, i) => ({i, a: z[0], b: z[1], peds: 0, hits: []}));
    zebra.forEach(z => { const ex = Math.abs(z.b[0] - z.a[0]) * .16 + .01, ey = Math.abs(z.b[1] - z.a[1]) * .16 + .01, zx0 = Math.min(z.a[0], z.b[0]) - ex, zx1 = Math.max(z.a[0], z.b[0]) + ex, zy0 = Math.min(z.a[1], z.b[1]) - ey, zy1 = Math.max(z.a[1], z.b[1]) + ey; L.forEach(l => { const D = DOB[l.id]; if (D[0] > zx1 || D[1] < zx0 || D[2] > zy1 || D[3] < zy0) return; for (let i = 1; i < l.pl.length; i++) { const a = l.pl[i - 1], b = l.pl[i]; const r = [b[0] - a[0], b[1] - a[1]], q = [z.b[0] - z.a[0], z.b[1] - z.a[1]], den = r[0] * q[1] - r[1] * q[0]; if (Math.abs(den) < 1e-9) continue;
      const t = ((z.a[0] - a[0]) * q[1] - (z.a[1] - a[1]) * q[0]) / den, u = ((z.a[0] - a[0]) * r[1] - (z.a[1] - a[1]) * r[0]) / den;
      if (t >= 0 && t <= 1 && u >= -.15 && u <= 1.15) { let s = 0; for (let k = 1; k < i; k++) s += dist(l.pl[k - 1], l.pl[k]); z.hits.push({lane: l.id, s: s + dist(a, b) * t}); break; } } }); });
    const zebraOn = L.map(() => []); zebra.forEach(z => z.hits.forEach(h => zebraOn[h.lane].push({z, s: h.s})));
    // ---- elsőbbség: a nagy csomópontokban jelzőlámpa, máshol a mellékútról jövő megáll (STOP) vagy elsőbbséget ad ----
    const LAMPAS = new Set([1, 7, 8, 10, 11, 13, 17, 19, 21, 22]), KAR = new Map(), CSP = [], SARGA = 2.5, URES = 1.5;
    G.J.forEach((j, ji) => { const be = [...new Set((j.conns || []).map(id => L[id].prev[0]))]; if (be.length < 3) return; const ir = be.map(id => { const p = L[id].pl, a = p[Math.max(0, p.length - 4)], b = p[p.length - 1], m = dist(a, b) || 1; return [(b[0] - a[0]) / m, (b[1] - a[1]) / m]; }), fo = be.map(id => L[id].kind === 'fo'), dot = (a, b) => ir[a][0] * ir[b][0] + ir[a][1] * ir[b][1]; let par = [0, 1], bs = -1e9; for (let a = 0; a < be.length; a++) for (let b = a + 1; b < be.length; b++) { const m = (fo[a] && fo[b] ? 3 : fo[a] || fo[b] ? 0 : 1) - dot(a, b); if (m > bs) { bs = m; par = [a, b]; } }
      const lampa = LAMPAS.has(ji), faz = [par.slice()], mar = new Set(par); be.forEach((_, a) => { if (mar.has(a)) return; mar.add(a); const tars = be.findIndex((_, b) => !mar.has(b) && dot(a, b) < -.7); if (tars >= 0) { mar.add(tars); faz.push([a, tars]); } else faz.push([a]); });
      const hossz = faz.map((_, i) => (i ? 7 : 10) + SARGA + URES), ciklus = hossz.reduce((a, b) => a + b, 0), cs = {j: ji, p: j.p, lampa, ciklus, eltol: ji * 4.3, karok: be.map((id, a) => { const l = L[id], zk = zebraOn[id].filter(q => q.s > l.len - 13).sort((x, y) => x.s - y.s)[0], f = faz.findIndex(q => q.includes(a)), rang = lampa ? 'lampa' : par.includes(a) ? 'fo' : (ji * 7 + a * 3) % 5 < 2 || L[id].len < 34 ? 'stop' : 'enged', k = {lane: id, ir: ir[a], rang, f, t0: hossz.slice(0, f).reduce((x, y) => x + y, 0), zold: hossz[f] - SARGA - URES, vonal: rang === 'fo' ? null : zk ? zk.s - 3.6 : l.len - .7, zebra: zk ? zk.z.i : -1}; KAR.set(id, k); return k; })}; cs.karok.forEach(k => { k.cs = cs; if (lampa && k.zebra >= 0) zebra[k.zebra].kar = k; }); CSP.push(cs); });
    // egy kar jelzése most: [Z | S | P, ennyi mp múlva lesz újra zöld]
    const jelzes = k => { const T = ((time + k.cs.eltol) % k.cs.ciklus - k.t0 + k.cs.ciklus) % k.cs.ciklus; return T < k.zold ? ['Z', 0] : T < k.zold + SARGA ? ['S', k.cs.ciklus - T] : ['P', k.cs.ciklus - T]; }, gyalogZold = z => { if (!z.kar) return true; const [a, m] = jelzes(z.kar); return a === 'P' && m > 7 && k0(z.kar) > SARGA + 1; }, k0 = k => ((time + k.cs.eltol) % k.cs.ciklus - k.t0 + k.cs.ciklus) % k.cs.ciklus - k.zold;
    // ---- parkolóhelyek: az épületek melletti útszakaszokon, a menetirány jobb oldalán ----
    const HOME = -1, OBOL = 16, PLEN = 7.5; // PLEN: ennyi úton húzódik ki/be a parkolósávba
    const spots = G.bays.filter(b => !b.allo).map(b => ({lane: b.lane, s: b.s, lat: b.lat, run: b.run, i: b.i, b: L[b.lane].kind === 'mellek' ? HOME : -2, used: null, szom: []}));
    { const al = new Set(G.bays.filter(b => b.allo).map(b => b.run + ':' + b.i)); for (let k = spots.length - 1; k >= 0; k--) { const p = spots[k]; if (al.has(p.run + ':' + (p.i - 1)) || al.has(p.run + ':' + (p.i + 1))) spots.splice(k, 1); }
      const by = new Map(spots.map(p => [p.run + ':' + p.i, p])); spots.forEach(p => [p.i - 1, p.i + 1].forEach(q => { const o = by.get(p.run + ':' + q); if (o) p.szom.push(o); })); }
    const usable = p => !p.used && !p.szom.some(o => o.used); // előtte-mögötte is maradjon hely a ki- és beálláshoz
    const homes = [HOME];
    const work = G.buildings.map((b, i) => i).filter(i => !/Otthon|Házak|Mólóétterem|Bódék/.test(G.buildings[i].nev) && spots.some(p => dist(U.pointAt(L[p.lane].pl, p.s), G.buildings[i].p) < 75));
    const vehicles = []; let vid = 0; const stats = {arrived: 0, collisions: [], stuck: [], busStops: 0, zebraStops: 0};
    function pathTo(fromLane, toLane) { return G.route(fromLane, toLane, false, true); }
    spots.forEach(p => p.pos = U.pointAt(L[p.lane].pl, p.s));
    const nearSpots = G.buildings.map((b, bi) => spots.filter(p => dist(p.pos, b.p) < 75));
    function freeSpot(bi) { const c = (bi === HOME ? spots.filter(p => p.b === HOME) : nearSpots[bi]).filter(usable); if (!c.length) return null; if (bi === HOME) return c[Math.floor(rnd() * c.length)];
      c.sort((a, b) => dist(a.pos, G.buildings[bi].p) - dist(b.pos, G.buildings[bi].p)); return c[Math.floor(rnd() * Math.min(3, c.length))]; }
    function newCar(home) {
      const hs = freeSpot(home); if (!hs) return null;
      const v = {id: vid++, kind: 'auto', len: CAR_LEN, w: 1.9, col: ['#d94c3d', '#2f6fd1', '#f2b23a', '#3aa76d', '#eeeeee', '#333b44', '#8e5bd6', '#e07a2e'][Math.floor(rnd() * 8)],
        home, lane: hs.lane, s: hs.s, v: 0, path: null, pi: 0, parked: hs, wait: 2 + rnd() * 40, goal: null, waited: 0, lat: hs.lat, szog: 0};
      hs.used = v; v.p = U.pointAt(L[v.lane].pl, v.s); vehicles.push(v); return v; }
    function newBus(line, k) { const path = line.path, n = path.length; const start = Math.floor(k * n / 3) % n; const v = {id: vid++, kind: 'busz', len: BUS_LEN, w: 2.5, col: line.szin, line, lane: path[start], s: 0, v: 0, path, pi: start, loop: true, waited: 0, stopT: 0, lat: 0, served: new Set()};
      vehicles.push(v); return v; }
    // ---- gyalogosok ----
    const W = G.walk, wadj = W.nodes.map(() => []); W.links.forEach((k, i) => { wadj[k.a].push([k.b, i]); wadj[k.b].push([k.a, i]); });
    const zebraOfLink = new Map(); W.links.forEach((k, i) => { if (k.type !== 'zebra') return; const a = W.nodes[k.a], b = W.nodes[k.b]; const z = zebra.find(z => (dist(z.a, a) < .1 && dist(z.b, b) < .1) || (dist(z.a, b) < .1 && dist(z.b, a) < .1)); if (z) zebraOfLink.set(i, z); });
    function walkPath(a, b) { const n = W.nodes.length, D = new Float64Array(n).fill(Infinity), P = new Int32Array(n).fill(-1), PL = new Int32Array(n).fill(-1), done = new Uint8Array(n); D[a] = 0; const h = [[0, a]];
      const push = x => { let i = h.length; h.push(x); while (i) { const q = (i - 1) >> 1; if (h[q][0] <= x[0]) break; h[i] = h[q]; i = q; } h[i] = x; };
      const pop = () => { const r = h[0], x = h.pop(); if (h.length) { let i = 0; for (;;) { let c = 2 * i + 1; if (c >= h.length) break; if (c + 1 < h.length && h[c + 1][0] < h[c][0]) c++; if (h[c][0] >= x[0]) break; h[i] = h[c]; i = c; } h[i] = x; } return r; };
      while (h.length) { const [d, u] = pop(); if (done[u]) continue; done[u] = 1; if (u === b) break; wadj[u].forEach(([v, li]) => { const nd = d + W.links[li].len * (W.links[li].type === 'zebra' ? 1.15 : 1); if (nd < D[v]) { D[v] = nd; P[v] = u; PL[v] = li; push([nd, v]); } }); }
      if (!isFinite(D[b])) return null; const out = []; for (let x = b; x !== a; x = P[x]) out.push({n: x, link: PL[x]}); return out.reverse(); }
    // közeledik-e autó a sáv s pontjához (visszafelé 3 sávnyit nézünk), olyan közel, hogy már nem tudna megállni
    function approaching(lane, s0) { const seen = new Set(); const st = [[lane, s0, 0]]; while (st.length) { const [ln, s, depth] = st.pop(); if (seen.has(ln)) continue; seen.add(ln);
        for (const o of onLane[ln]) { if (o.parked) continue; const dd = s - o.s; const need = 4 + o.v * o.v / (2 * 5) + o.v * .6 + o.len / 2; if (dd > -o.len / 2 - 2 && dd < need && (o.v > .3 || dd < o.len / 2 + 2)) return true; }
        if (depth < 3) L[ln].prev.forEach(pid => { const rem = s + L[pid].len; if (rem < 60) st.push([pid, rem, depth + 1]); }); }
      return false; }
    const NB0 = G.buildings.length; // 1232j: a napirend.js házakat is hozzáír a listához; a régi, véletlenszerű választás csak a fő épületekből válogat
    const peds = [];
    api.okB = () => okB;
    const okB = G.buildings.map((b, i) => i).filter(i => G.walk.comp[G.buildings[i].node] === G.walk.comp[G.buildings[0].node] || true);
    api.ujCsomo = (li, u) => { const k = W.links[li], A = W.nodes[k.a], B = W.nodes[k.b], n = W.nodes.length; W.nodes.push([A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u]); wadj.push([]); if (G.walk.comp) G.walk.comp[n] = G.walk.comp[k.a]; const b = k.b, l = k.len, uj = Object.assign({}, k, {a: n, b, len: l * (1 - u)}), ui = W.links.length; W.links.push(uj); wadj[k.a].forEach(q => { if (q[1] === li) q[0] = n; }); wadj[b] = wadj[b].filter(q => q[1] !== li); k.b = n; k.len = l * u; wadj[n].push([k.a, li], [b, ui]); wadj[b].push([n, ui]); return [n, ui]; };
    function newPed() { const from = Math.floor(rnd() * NB0); const p = {id: peds.length, at: G.buildings[from].node, b: from, path: null, k: 0, t: 0, p: W.nodes[G.buildings[from].node].slice(), v: 1.2 + rnd() * .4, inside: rnd() * 30, col: ['#2b4c7e', '#a33', '#2a7a4a', '#7a4a2a', '#5a3d8a'][Math.floor(rnd() * 5)], cross: null}; peds.push(p); return p; }
    // ---- SOFŐR: aki a munkahelyéhez vagy egy bolthoz ért, kiszáll, bemegy, majd visszajön, és csak akkor indul tovább ----
    const jarN = (() => { const m = new Map(); return sp => { if (m.has(sp)) return m.get(sp); let b = -1, bd = 14; W.nodes.forEach((q, i) => { if (G.walk.comp[i] !== G.walk.comp[G.buildings[0].node]) return; const d = dist(q, sp.pos); if (d < bd && wadj[i].some(([, li]) => W.links[li].type === 'jarda')) { bd = d; b = i; } }); m.set(sp, b); return b; }; })();
    const ajtoja = v => [v.c[0] + v.r[0] * 1.6, v.c[1] + v.r[1] * 1.6];
    function kiszall(v) { if (v.goal === null || v.taxi) return; iranyba(v); const n = jarN(v.parked); if (n < 0) return; const p = peds.find(p => !p.player && !p.sofor && p.inside > 0 && !p.elo && !(p.lanc && p.lanc.length)); if (!p) return; const b = G.buildings[v.goal]; if (api.zart && api.zart(b.nev)) return; const ut = walkPath(n, b.node); if (!ut || !ut.length || ut.reduce((a, k) => a + W.links[k.link].len, 0) > 170) return;
      const a = ajtoja(v); Object.assign(p, {sofor: v, autoN: n, at: n, to: v.goal, path: ut, k: 0, t: 0, inside: 0, vissza: false, p: a.slice(), pos: null, elo: {a, b: W.nodes[n].slice(), t: 0}}); v.sofor = p; v.sofT = 0; v.wait = 1e9; stats.soforok = (stats.soforok || 0) + 1; }
    function beszall(p) { p.szat = null; p.lanc = null; const v = p.sofor; if (v) { v.sofor = null; v.wait = .8; } const x = Math.floor(rnd() * NB0); Object.assign(p, {sofor: null, vissza: false, elo: null, path: null, at: G.buildings[x].node, b: x, to: x, inside: 15 + rnd() * 60, vis: false}); }
    // ---- TAXI és BUSZ a gyereknek: valódi jármű viszi, a közlekedési szabályok szerint ----
    let taxi = null; function atrak(v, sp) { const a = onLane[v.lane], i = a.indexOf(v); if (i >= 0) a.splice(i, 1); if (v.parked) v.parked.used = null; if (v.target) v.target.used = null; Object.assign(v, {lane: sp.lane, s: sp.s, lat: sp.lat, parked: sp, target: null, path: null, pi: 0, v: 0, szog: 0, ki: null, wait: 1e9, cel: null, commit: null, resv: null}); sp.used = v; onLane[sp.lane].push(v); iranyba(v); }
    function taxiUt(tol, ig) { if (!taxi) return null; const jo = q => spots.filter(p => usable(p) || p.used === taxi).map(p => [dist(p.pos, q), p]).sort((a, b) => a[0] - b[0]), A = jo(tol).slice(0, 7), B = jo(ig).slice(0, 9); let k = null; for (const [da, a] of A) for (const [db, b] of B) { if (a === b || a.szom.includes(b)) continue; const r = pathTo(a.lane, b.lane); if (!r || (r.length === 1 && b.s <= a.s + 2 * PLEN + 3)) continue; const h = r.reduce((x, l) => x + L[l].len, 0), c = da * 3 + db * 3 + h * .4; if (!k || c < k.c) k = {c, a, b, h}; } if (!k) return null; atrak(taxi, k.a); k.b.used = taxi; taxi.cel = k.b; taxi.wait = 1; taxi.megjott = false; return {v: taxi, tol: k.a.pos, ig: k.b.pos, h: k.h}; }
    // VÁROSNÉZÉS (bevezető): a taxi már menet közben, a tol pont közeléből az ig pont felé; a közvetlenül útban lévő autót félreteszi
    function turaUt(tol, ig, v0) { if (!taxi) return null; const J = (q, max) => { const r = []; L.forEach((l, id) => { if (l.type !== 'sav' || l.len < 26) return; let b = 1e9, bs = 0; for (let s = 5; s < l.len - 9; s += 3) { const d = dist(U.pointAt(l.pl, s), q); if (d < b) { b = d; bs = s; } } if (b < max) r.push([b, id, bs]); }); return r.sort((a, b) => a[0] - b[0]).slice(0, 8); };
      let k = null; const B = J(ig, 90); for (const [da, a, sa] of J(tol, 70)) for (const [db, b] of B) { if (a === b) continue; const r = pathTo(a, b); if (!r) continue; const c = da * 2.5 + db * 2.5 + r.reduce((x, l) => x + L[l].len, 0) - sa; if (!k || c < k.c) k = {c, r, a, sa}; } if (!k) return null; const q = U.pointAt(L[k.a].pl, k.sa), tg = U.tangentAt(L[k.a].pl, k.sa);
      vehicles.forEach(o => { if (o === taxi || !o.p || o.parked || o.kind !== 'auto') return; const dx = o.p[0] - q[0], dz = o.p[1] - q[1], e = dx * tg[0] + dz * tg[1], l = Math.abs(dx * tg[1] - dz * tg[0]); if (Math.hypot(dx, dz) < 12 || (e > 0 && e < 46 && l < 3.4)) { const sp = freeSpot(Math.floor(rnd() * NB0)); if (sp) { atrak(o, sp); o.wait = 8 + rnd() * 20; } } });
      const T = taxi; if (T.parked) { T.parked.used = null; T.parked = null; } if (T.target) { T.target.used = null; T.target = null; } if (T.resv !== undefined && T.resv !== null) { const o = occ.get(T.resv); if (o) o.delete(T); } waiting.delete(T); setLane(T, k.a); Object.assign(T, {s: k.sa, path: k.r, pi: 0, v: v0 || 8, lat: 0, szog: 0, ki: null, wait: 1e9, cel: null, commit: null, resv: null, resvT: 0, wantC: null, wantT: 0, goal: null, waited: 0, stopT: 0, _k: null, megjott: false}); iranyba(T); return T; }
    // parkolóhelyek lezárása (pl. a tűzoltóság kihajtója előtt): az ott álló autó máshová kerül
    function lezar(jo) { spots.forEach(p => { if (!jo(p.pos)) return; const v = p.used; p.used = {lezart: true}; if (v && v.parked === p) { const sp = freeSpot(v.home === undefined ? 0 : v.home) || spots.find(usable); if (sp) { v.parked = null; atrak(v, sp); v.wait = 5 + rnd() * 30; p.used = {lezart: true}; } } }); }
    // a taxi megáll a ponthoz legközelebbi szabad parkolóhelyen
    function taxiAll(ig) { if (!taxi) return null; const sp = spots.filter(p => usable(p) || p.used === taxi).sort((a, b) => dist(a.pos, ig) - dist(b.pos, ig))[0]; if (!sp) return null; atrak(taxi, sp); taxi._k = null; return taxi; }
    function buszUt(tol, ig) { let k = null; G.bus.forEach(l => (l.stops || []).forEach((a, i) => { const da = dist(a.p, tol); if (da > 260) return; l.stops.forEach((b, j) => { if (i === j) return; const c = da + dist(b.p, ig) + ((j - i + l.stops.length) % l.stops.length) * 9; if (!k || c < k.c) k = {c, l, a, b}; }); })); return k ? {line: k.l, a: k.a, b: k.b, buszok: vehicles.filter(v => v.kind === 'busz' && v.line === k.l)} : null; }
    const allB = (v, st) => v.lane === st.lane && Math.abs(v.s - st.s) < .9 && v.v < .3;
    // a hosszú buszút rövidítése: mennyi van még hátra, és áttenni a buszt a célmegálló elé (csak szabad, egyenes útszakaszra)
    function buszTav(v, st) { const P = v.path, n = P.length; let i = v.pi, h = -v.s; for (let k = 0; k <= n; k++) { if (P[i] === st.lane && (k || st.s > v.s)) return h + st.s; h += L[P[i]].len; i = (i + 1) % n; } return 0; }
    function buszUgras(v, st, tav, csakNez) { const P = v.path, n = P.length, cel = P.indexOf(st.lane); if (cel < 0) return false; for (let q = 0; q < 16; q++) { const t = Math.max(48, tav + (q % 2 ? 1 : -1) * Math.ceil(q / 2) * 17); let r = t, i = cel, s = st.s, kk = 0; while (r > s && kk++ < n) { r -= s; i = (i - 1 + n) % n; s = L[P[i]].len; } s -= r; const l = L[P[i]]; if (l.type === 'kanyar' || l.type === 'gyuru' || l.type === 'behajtas' || l.type === 'kihajtas' || s < v.len + 1 || s > l.len - 3) continue; const p = U.pointAt(l.pl, s); if (vehicles.some(o => o !== v && o.p && !o.parked && dist(o.p, p) < 14.5)) continue; if (csakNez) return true;
        if (v.resv !== undefined && v.resv !== null) { const o = occ.get(v.resv); if (o) o.delete(v); v.resv = null; v.resvT = 0; } waiting.delete(v); v.wantC = null; v.wantT = 0; v.commit = null; setLane(v, P[i]); Object.assign(v, {pi: i, s, v: 5, stopT: 0, lat: 0, szog: 0, waited: 0}); v.served.delete(st); iranyba(v); return true; } return false; }
    // ---- autó: következő cél ----
    function depart(v) {
      if (!v.taxi && rnd() > api.elenk) { v.wait = 8 + rnd() * 25; return; } const target = v.goal === null ? work[Math.floor(rnd() * work.length)] : v.home; const sp = v.cel || (v.taxi ? null : freeSpot(target)); if (!sp) { v.wait = 5; return; }
      const r = pathTo(v.lane, sp.lane); if (!r) { v.wait = 10; return; }
      if (r.length === 1 && sp.s <= v.s + 2 * PLEN + 3) { v.wait = 5; return; }
      const behind = (lid, extra) => onLane[lid].some(o => o !== v && !o.parked && ((lid === v.lane && o.s < v.s + o.len && v.s - o.s < 22) || (lid !== v.lane && L[lid].len - o.s + extra < 22)));
      if (behind(v.lane, 0) || L[v.lane].prev.some(pid => behind(pid, v.s) || L[pid].prev.some(pp => behind(pp, v.s + L[pid].len)))) { v.wait = 1.5; return; }
      if (onLane[v.lane].some(o => o !== v && !o.parked && o.s >= v.s && o.s - v.s < (o.len + v.len) / 2 + 2.5)) { v.wait = 1.5; return; } // közvetlenül előtte álló autó mellé nem hajt ki
      v.parked.used = null; v.parked = null; v.path = r; v.pi = 0; v.target = sp; sp.used = v; v.goal = (v.goal === null ? target : null); v.v = 0; v.ki = {s: v.s, lat: v.lat}; }
    // ---- előttünk lévő akadály távolsága a saját útvonalunkon ----
    function aheadDist(v, look) {
      let d = Infinity, lane = v.lane, s = v.s, acc = 0, pi = v.pi;
      // a saját ívemen: a testvér-íven (ugyanonnan indult, más irányba) előttem lévő, még szét nem vált jármű is akadály
      { const cl = L[v.lane]; if (cl.type !== 'sav' && cl.prev.length) L[cl.prev[0]].next.forEach(sid => { if (sid === v.lane) return; const dv = diverge.get(sid + ':' + v.lane) || 0; if (v.s > dv + v.len) return;
          onLane[sid].forEach(o => { if (o === v || o.s <= v.s || o.s - o.len / 2 > dv + 1) return; const gap = o.s - v.s - (o.len + v.len) / 2; if (gap < d) { d = gap; v._why = 'testvér-ív: ' + o.id; } }); }); }
      for (let hop = 0; hop < 6 && acc < look; hop++) {
        const l = L[lane];
        onLane[lane].forEach(o => { if (o === v || o.parked) return; const ds = o.s - s; if (ds > 0 || (ds === 0 && o.id < v.id)) { const gap = acc + ds - (o.len + v.len) / 2; if (gap < d && ds >= 0) { d = gap; v._why = 'előtte: ' + o.id; } } });
        // zebra: ha gyalogos megy át, megállunk előtte
        zebraOn[lane].forEach(z => { if ((z.z.peds > 0 || z.z.ker) && z.s > s + .5 && !(v.zebV > 40 || v.zebV > 16 && !z.z.kozel)) { const gap = acc + z.s - s - 4 - v.len / 2; if (!z.z.peds && gap < v.v * v.v / 9 - .2) return; if (gap < d) { d = gap; v._zebra = true; v._why = 'zebra'; } } });
        if (d < Infinity) break;
        acc += l.len - s; s = 0;
        if (!v.path) break; pi++; if (pi >= v.path.length) { if (v.loop) pi = 0; else break; } lane = v.path[pi];
        // kereszteződés/körforgalom engedély a következő ívre
        const nl = L[lane];
        // aki ugyanebbe a sávba épp becsatlakozik (másik ívről), az előttünk van
        nl.prev.forEach(pid => { if (pid === v.path[pi - 1] || pid === v.lane && pi === v.pi) return; onLane[pid].forEach(o => { if (o === v || o.parked) return; const r = L[pid].len - o.s; const ys = L[pid].yieldS !== undefined ? L[pid].yieldS : L[pid].len - 3; if ((o.s > ys || o.commit === pid) && L[pid].type !== 'sav') { const gap = acc - (o.len + v.len) / 2 + 1 - r; if (gap < d) { d = Math.max(0, gap); v._why = 'becsatlakozó: ' + o.id; } } }); });
        nl.prev.forEach(pid => { if (L[pid].type !== 'behajtas') return; L[pid].prev.forEach(sp => onLane[sp].forEach(o => { if (o === v || o.commit !== pid) return; const gap = acc - (o.len + v.len) / 2 - L[pid].len - (L[sp].len - o.s) + 2; if (gap < d) { d = Math.max(0, gap); v._why = 'becsatlakozó: ' + o.id; } })); });
        // az előttem ugyanarról a sávról MÁSIK ívre kanyarodó is akadály, amíg az ív elején van
        if (nl.type !== 'sav' && nl.prev.length) L[nl.prev[0]].next.forEach(sid => { if (sid === lane) return; const dv = diverge.get(sid + ':' + lane) || 0; onLane[sid].forEach(o => { if (o === v || o.s - o.len / 2 > dv + 1) return; const gap = acc + o.s - (o.len + v.len) / 2; if (gap < d) { d = gap; v._why = 'testvér-ív: ' + o.id; } }); });
        if (nl.type === 'behajtas' && acc < 16) v._slow = true;
        if (nl.type === 'kanyar' && pi === v.pi + 1 && v.resv !== nl.id && acc - v.len / 2 < v.v * v.v / 12 + v.v * .3 + 3 && canEnter(v, nl)) { if (v.resv !== null && v.resv !== undefined && v.resv !== v.lane) { const o = occ.get(v.resv); if (o) o.delete(v); } if (!occ.has(nl.id)) occ.set(nl.id, new Set()); occ.get(nl.id).add(v); v.resv = nl.id; }
        // körforgalomból csak akkor hajt ki, ha a kijárati sávban van hely (nem áll bent a körben félig)
        if (nl.type === 'kihajtas') { const out = L[nl.next[0]]; const room = onLane[out.id].filter(o => o !== v && !o.parked).reduce((m, o) => Math.min(m, o.s - o.len / 2), out.len); if (room < Math.min(v.len + 6, out.len - 1)) { const gap = acc - v.len / 2 - .5; if (gap < d) { d = gap; v._why = 'kijáratnál nincs hely'; } break; } } // foglalás: már elindult a kanyar felé
        if (nl.type === 'behajtas' && v.commit !== nl.id && acc - v.len / 2 < v.v * v.v / 12 + 1.5 && canEnter(v, nl)) v.commit = nl.id; // elindult: már nem áll meg
        if ((nl.type === 'kanyar' || nl.type === 'behajtas') && !(nl.type === 'kanyar' && occ.get(nl.id) && occ.get(nl.id).has(v)) && v.commit !== nl.id && !canEnter(v, nl)) { const gap = acc - v.len / 2 - .5 - (v._adj || 0); if (gap < d) { d = gap; v._why = 'kereszteződés:' + v._cw; } if (gap < 3 && nl.type === 'kanyar') { if (v.wantC !== nl.id) { v.wantC = nl.id; v.wantT = 0; } v.wantFlag = true; } break; }
      }
      return d; }
    // jön-e a körben jármű a becsatlakozási ponthoz (visszafelé több gyűrűszakaszon át nézzük)
    function ringComing(c, v) { let lane = L[c.yieldTo], acc = 0; for (let k = 0; k < 6 && lane && acc < 40; k++) {
        for (const o of onLane[lane.id]) { if (o === v) continue; const dd = acc + lane.len - o.s; if (dd < 12 + o.v * 1.8 + v.len * .5) return true; }
        acc += lane.len; lane = L[lane.prev.find(id => L[id].type === 'gyuru')]; } return false; }
    function canEnter(v, c) {
      const occSet = occ.get(c.id); if (occSet && occSet.size && ![...occSet].every(o => o === v)) { /* ugyanazon az íven valaki már bent van: követjük */ }
      v._adj = 0; const kar = c.type === 'kanyar' ? KAR.get(c.prev[0]) : null;
      if (kar && kar.vonal !== null && !(v.lane === kar.lane && v.s + v.len / 2 > kar.vonal + .3) && v.lane !== c.id) { const tilt = m => { v._cw = m; v._adj = L[kar.lane].len - kar.vonal - .1; return false; };
        if (kar.rang === 'lampa') { const [a] = jelzes(kar); if (a === 'P' || a === 'S' && !(v.lane === kar.lane && kar.vonal - v.s - v.len / 2 < v.v * v.v / 14)) return tilt('piros'); }
        else { if (kar.rang === 'stop' && v.megallt !== kar.lane) { if (v.lane === kar.lane && v.v < .3 && kar.vonal - v.s - v.len / 2 < 3.4) { if (v.allT === undefined || v.allT === null) v.allT = time; if (time - v.allT > .9) { v.megallt = kar.lane; v.allT = null; } } if (v.megallt !== kar.lane) return tilt('stop'); }
          if (!(v.waited > 16)) for (const id of conflicts.get(c.id) || []) { const p2 = L[id].prev[0], k2 = KAR.get(p2); if (!k2 || k2.rang !== 'fo') continue; for (const o of onLane[p2]) { if (o === v || o.parked) continue; const r = L[p2].len - o.s; if (r < 9 + o.v * 2.6 && (!o.path || o.path[o.pi + 1] === undefined || o.path[o.pi + 1] === id) && !(o.v < .3 && o.waited > 3)) return tilt('elsőbbség'); } } } }
      if (c.type === 'kanyar') { const cf0 = conflicts.get(c.id) || new Set();
        // méltányosság: aki 6 mp-nél régebben vár egy ütköző ívre, az előbb mehet

      }
      if (c.type === 'kanyar') { const cf = conflicts.get(c.id) || new Set(); for (const id of cf) { const s = occ.get(id); if (s && [...s].some(o => o !== v)) { v._cw = 'ív foglalt ' + [...s].map(o => o.id); return false; } } }
      if (c.type === 'behajtas') { // elsőbbség a körben haladóknak
        if (ringComing(c, v)) { v._cw = 'körben jön'; return false; }
        const into = L[c.next[0]]; if (onLane[into.id].some(o => o !== v && o.s < 9)) return false;
        const cf = [...(occ.get(c.id) || [])].filter(o => o !== v); if (cf.length) return false; }
      // kijárat: van-e hely a kanyar utáni sávban
      if (c.type === 'behajtas') return true; const out = L[c.next[0]]; const room = onLane[out.id].filter(o => o !== v && !o.parked).reduce((m, o) => Math.min(m, o.s - o.len / 2), out.len); if (room < Math.min(v.len + 2, out.len - 1)) { v._cw = 'nincs hely utána'; return false; }
      return true; }
    function setLane(v, id) { if (L[id].type === 'kanyar') { v.megallt = null; v.allT = null; } const a = onLane[v.lane]; const i = a.indexOf(v); if (i >= 0) a.splice(i, 1); const ol = L[v.lane]; if (ol.type !== 'sav' && ol.type !== 'gyuru') { const s = occ.get(ol.id); if (s) s.delete(v); }
      v.lane = id; onLane[id].push(v); if (L[id].type === 'gyuru') v.commit = null; if (v.resv === id) { v.resv = null; v.resvT = 0; } const nl = L[id]; if (nl.type !== 'sav' && nl.type !== 'gyuru') { if (!occ.has(id)) occ.set(id, new Set()); occ.get(id).add(v); } }
    // ---- létrehozás ----
    const nCars = opt.cars || 60;
    { const c = newCar(HOME); if (c) { c.home = HOME; c.taxi = true; c.col = '#f6f6f2'; c.wait = 1e9; onLane[c.lane].push(c); taxi = c; } }
    for (let i = 0; i < nCars; i++) { const c = newCar(rnd() < .75 ? HOME : work[Math.floor(rnd() * work.length)]); if (c) { c.home = HOME; onLane[c.lane].push(c); } }
    G.bus.forEach((line, li) => { for (let k = 0; k < 2; k++) { const b = newBus(line, k * 1.5 + li * 0.4 + 0.2); onLane[b.lane].push(b); } });
    for (let i = 0; i < (opt.peds || 70); i++) newPed();
    function iranyba(v) { const ln = L[v.lane], d = U.tangentAt(ln.pl, v.s), a = v.szog || 0, c = Math.cos(a), s = Math.sin(a), r = [-d[1], d[0]]; v.p = U.pointAt(ln.pl, v.s); v.r = r; v.dir = [d[0] * c + r[0] * s, d[1] * c + r[1] * s]; v.c = [v.p[0] + r[0] * v.lat, v.p[1] + r[1] * v.lat];
      // az ELSŐ TENGELY a sáv közepén megy (nem a jármű közepe): így a busz orra nem lóg át a szembejövő sávba a kanyarban
      const LT = v.kind === 'busz' ? 3.3 : 1.32; if (v.parked || v.ki || a) { v.f = null; v.rk = null; return; } let i = v.pi, s1 = v.s + LT, l1 = ln; while (s1 > l1.len && v.path && (i + 1 < v.path.length || v.loop)) { s1 -= l1.len; i = (i + 1) % v.path.length; l1 = L[v.path[i]]; } if (s1 > l1.len) { v.f = null; v.rk = null; return; }
      const q = U.pointAt(l1.pl, s1), e = U.tangentAt(l1.pl, s1); v.f = [q[0] - e[1] * v.lat, q[1] + e[0] * v.lat]; let h = v.rk || [v.c[0] - v.dir[0] * LT, v.c[1] - v.dir[1] * LT], hx = v.f[0] - h[0], hz = v.f[1] - h[1], l = Math.hypot(hx, hz) || 1; if (l > LT * 2 + 4) { hx = v.dir[0]; hz = v.dir[1]; l = 1; } v.rk = [v.f[0] - hx / l * LT * 2, v.f[1] - hz / l * LT * 2]; }
    // ---- gyalogosok kikerülik egymást: jobbra tartanak, aki útban van, azt oldalt megkerülik; ha nincs hely, lelassítanak ----
    const SAVOK = [.42, 0, -.42, .8, -.8], VAR = [.45, 1.1, -.15, 1.7], ZSAV = [.5, 1.05, 1.6, .05, -.45]; // zebrán és előtte: mindenki a saját jobb oldalán, a szembejövőknek marad hely
    // 1232f: fatörzsek, pálmák, lámpaoszlopok: aki arra megy, időben átsorol mellettük (eddig nekimentek)
    const torzs = (x, y) => api.torzsek && api.torzsek.kozel(x, y, .32) ? 6 : 0;
    const fak = (p, h, n, c) => { const T = api.torzsek; if (!T) return 0; let k = 0; const tav = p.player ? 3.4 : 2.6; T.korul(p.p[0] + h[0] * 1.2, p.p[1] + h[1] * 1.2, q => { const dx = q[0] - p.p[0], dy = q[1] - p.p[1], el = dx * h[0] + dy * h[1]; if (el < -.7 || el > tav) return; const t = Math.abs(dx * n[0] + dy * n[1] - c), r = q[2] + .36; if (t < r) k += 1.2 + (r - t) * 6; }); return k; };
    function kikerul(dt) { const H = new Map(), key = (x, y) => Math.floor(x / 4) + ',' + Math.floor(y / 4);
      peds.forEach(p => { if (!p.vis) { p.pos = null; p.off = undefined; p.elt = null; return; } const l = p.dir ? Math.hypot(p.dir[0], p.dir[1]) : 0; const d = l > .001 ? [p.dir[0] / l, p.dir[1] / l] : (p.h || [1, 0]);
        if (!p.pos) { p.pos = p.p.slice(); p.h = d; p.off = SAVOK[0]; p.hat = 0; } if (!p.h) { p.h = d; if (p.off === undefined) p.off = SAVOK[0]; p.hat = p.hat || 0; } const k = Math.min(1, dt * 7); p.h = [p.h[0] + (d[0] - p.h[0]) * k, p.h[1] + (d[1] - p.h[1]) * k]; const m = Math.hypot(p.h[0], p.h[1]); p.h = m > .05 ? [p.h[0] / m, p.h[1] / m] : d; const q = key(p.pos[0], p.pos[1]); if (!H.has(q)) H.set(q, []); H.get(q).push(p); });
      peds.forEach(p => { if (!p.pos) return; const h = p.h, n = [-h[1], h[0]], gx = Math.floor(p.pos[0] / 4), gy = Math.floor(p.pos[1] / 4), kozel = [];
        for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) (H.get((gx + i) + ',' + (gy + j)) || []).forEach(o => { if (o === p) return; const dx = o.pos[0] - p.p[0], dy = o.pos[1] - p.p[1], ox = o.pos[0] - p.pos[0], oy = o.pos[1] - p.pos[1]; kozel.push({o, el: ox * h[0] + oy * h[1], abs: dx * h[0] + dy * h[1], old: dx * n[0] + dy * n[1], szembe: o.h[0] * h[0] + o.h[1] * h[1] < -.3, all: !o.megy}); });
        let bc = 1e9, bo = 0, bh = 0; p.fek = 1;
        if (p.var) { // zebránál várók: egymás mellett, majd egymás mögött sorakoznak
          // 1232b: mindenki egyszer választ helyet, és ott meg is áll (eddig minden pillanatban újraválasztott, ezért topogtak ide-oda)
          if (p.vS === p.nezS && p.vB) { bo = p.vB[0]; bh = p.vB[1]; } else { for (let sor = 0; sor < 5; sor++) for (const c of VAR) { const R0 = p.rp || p.pos, ro = (R0[0] - p.p[0]) * n[0] + (R0[1] - p.p[1]) * n[1], rh = -((R0[0] - p.p[0]) * h[0] + (R0[1] - p.p[1]) * h[1]); let k = sor * .12 + torzs(p.p[0] + n[0] * c - h[0] * sor * .75, p.p[1] + n[1] * c - h[1] * sor * .75) + Math.abs(c - .45) * .12 + Math.hypot(c - ro, sor * .75 - rh) * .9; /* 1232d: a hozzá legközelebbi szabad helyen áll meg, nem lépked hátra vagy oldalra */ kozel.forEach(z => { const w = z.o.vP && z.o.var ? z.o.vP : null, a = w ? (w[0] - p.p[0]) * n[0] + (w[1] - p.p[1]) * n[1] : z.old, b = w ? (w[0] - p.p[0]) * h[0] + (w[1] - p.p[1]) * h[1] : z.abs; if (Math.hypot(a - c, b + sor * .75) < .6) k += 5; }); if (k < bc) { bc = k; bo = c; bh = sor * .75; } } const D = p.dir, dl = Math.hypot(D[0], D[1]) || 1; if ((D[0] * h[0] + D[1] * h[1]) / dl > .97) { p.vS = p.nezS; p.vB = [bo, bh]; p.vP = [p.p[0] + n[0] * bo - h[0] * bh, p.p[1] + n[1] * bo - h[1] * bh]; } } }
        else { p.vS = p.vP = null; const elore = p.player ? 4 : 3.2; const SV = p.zeb && !p.player ? ZSAV : SAVOK; for (const c of SV) { let k = Math.abs(c - SV[0]) * (p.zeb ? .12 : .5) + Math.abs(c - p.off) * .35 - (c === p.sB ? .35 : 0) + fak(p, h, n, c); kozel.forEach(z => { if (z.el < -.5 || z.el > elore) return; const t = Math.abs(z.old - c); if (t < .72) k += (.72 - t) * (z.szembe || z.all ? 6 : z.o.v < p.v || z.o.fek < 1 ? 4 : 1.5) * (1.3 - Math.max(0, z.el) / elore); }); if (k < bc) { bc = k; bo = c; } } p.sB = bo; if (p.elo) bo = 0;
          kozel.forEach(z => { const t = Math.abs(z.old - p.off); if (z.el > 0 && z.el < 1.25 && t < .55) p.fek = Math.min(p.fek, z.szembe || z.all ? .62 : Math.max(.62, Math.min(1, z.o.v * (z.o.fek || 1) / p.v * .95))); }); }
        if (p.szunet > 0 && !p.player) { bo = p.off; bh = p.hat || 0; }
        const v = dt * 1.15; p.off += Math.max(-v, Math.min(v, bo - p.off)); p.hat = (p.hat || 0) + Math.max(-v, Math.min(v, bh - (p.hat || 0)));
        // 1232c: aki túl közel van a másikhoz, finoman odébb húzódik, és ott is marad, amíg a másik mellette van (eddig csoportban egymásba lógtak)
        const E = p.elt || (p.elt = [0, 0]); let ko = 0, ex = 0, ey = 0; if (!p.player) kozel.forEach(z => { const A = p.rp || p.pos, B = z.o.rp || z.o.pos, dx = A[0] - B[0], dy = A[1] - B[1], d = Math.hypot(dx, dy); if (d < .82) ko = 1; if (d < .58) { const w = (.58 - d) / .58, a = p.id * 2.4; ex += (d > .03 ? dx / d : Math.cos(a)) * w; ey += (d > .03 ? dy / d : Math.sin(a)) * w; } });
        if (ex || ey) { E[0] += ex * dt * 2.2; E[1] += ey * dt * 2.2; const l = Math.hypot(E[0], E[1]); if (l > .8) { E[0] *= .8 / l; E[1] *= .8 / l; } } else if (!ko && !p.var) { const q = Math.exp(-dt * .9); E[0] *= q; E[1] *= q; }
        if (p.var) { const e = E[0] * h[0] + E[1] * h[1]; if (e > .1) { E[0] -= h[0] * (e - .1); E[1] -= h[1] * (e - .1); } } // az úttest felé nem lép ki
        const cx = p.p[0] + n[0] * p.off - h[0] * p.hat + E[0], cy = p.p[1] + n[1] * p.off - h[1] * p.hat + E[1], k = 1 - Math.exp(-dt * 9); p.uj = [p.pos[0] + (cx - p.pos[0]) * k, p.pos[1] + (cy - p.pos[1]) * k]; });
      peds.forEach(p => { if (p.pos) p.pos = p.uj; }); rajzhely(dt); }
    // 1232d: ahol a néző látja az embert. Aki áll, az ÁLL (a lába sem mozdul), amíg nem kell legalább egy lépésnyit arrébb mennie; aki lép, az rendes lépést tesz, nem araszol.
    function rajzhely(dt) { peds.forEach(p => { if (p.player) return; if (!p.pos) { p.rp = null; return; } if (!p.rp || Math.hypot(p.pos[0] - p.rp[0], p.pos[1] - p.rp[1]) > 3) { p.rp = p.pos.slice(); p.ra = !p.megy; p.rv = 0; return; }
        let cx = p.pos[0], cy = p.pos[1]; if (api.akadaly || p.ao) { const h = p.rh || [1, 0]; let kell = 0; if (api.akadaly) for (const o of api.akadaly) { const ox = o[0] - cx, oy = o[1] - cy, el = ox * h[0] + oy * h[1], ol = oy * h[0] - ox * h[1], R = o[2] + .34; if (el > -1.0 && el < 3.2 && Math.abs(ol) < R) { if (!p.ao) p.as = ol > 0 ? -1 : 1; kell = Math.max(kell, R + ol * p.as); } } p.ao = (p.ao || 0) + Math.max(-.7 * dt, Math.min(1.1 * dt, kell - (p.ao || 0))); if (Math.abs(p.ao) < .004 && !kell) p.ao = 0; cx -= h[1] * p.ao * (p.as || 1); cy += h[0] * p.ao * (p.as || 1); }
        if (p.megy && p.ep) { const a = p.pos[0] - p.ep[0], b = p.pos[1] - p.ep[1], q = Math.hypot(a, b); if (q > 1e-4 && q < 1) { const h = p.rh || (p.rh = [a / q, b / q]), k = Math.min(1, dt * 4); h[0] += (a / q - h[0]) * k; h[1] += (b / q - h[1]) * k; const m = Math.hypot(h[0], h[1]) || 1; h[0] /= m; h[1] /= m; } } p.ep = p.pos.slice();
        if (p.megy) p.ro = null; else if (p.ro) { cx += p.ro[0]; cy += p.ro[1]; } // két álló ember nem állhat egymásban: a későbbi egyszer arrébb áll, és ott marad
        if (p.ra && !p.megy && p.rt > .5) for (const o of peds) if (o !== p && o.ra && o.rp && o.id < p.id) { const ax = p.rp[0] - o.rp[0]; if (ax > .42 || ax < -.42) continue; const ay = p.rp[1] - o.rp[1], q = Math.hypot(ax, ay); if (q < .42) { const a = p.id * 2.4, ux = q > .04 ? ax / q : Math.cos(a), uy = q > .04 ? ay / q : Math.sin(a), r = p.ro || (p.ro = [0, 0]); if (Math.hypot(r[0], r[1]) < 1.1) { r[0] += p.rp[0] + ux * (.54 - q) - cx; r[1] += p.rp[1] + uy * (.54 - q) - cy; cx = p.pos[0] + r[0]; cy = p.pos[1] + r[1]; p.ra = false; p.rt = 0; } break; } }
        const dx = cx - p.rp[0], dy = cy - p.rp[1], d = Math.hypot(dx, dy); p.rt = (p.rt || 0) + dt;
        if (p.ra) { p.rv = 0; if ((p.megy && d > .12) || (d > .34 && p.rt > 1.2)) { p.ra = false; p.rt = 0; } return; }
        const cel = p.megy ? p.v * (p.fek || 1) : 0, sp = Math.max(.62, Math.min(2.4, cel + d * 2.2)); p.rv += (sp - p.rv) * Math.min(1, dt * 8); const l = Math.min(d, p.rv * dt); if (d > 1e-6) { p.rp[0] += dx / d * l; p.rp[1] += dy / d * l; }
        for (const o of peds) if (o !== p && o.rp) { const ax = p.rp[0] - o.rp[0]; if (ax > .5 || ax < -.5) continue; const ay = p.rp[1] - o.rp[1], q = Math.hypot(ax, ay); if (q < .5 && q > .01) { const f = (.5 - q) / .5 * dt * 2.6 / q; p.rp[0] += ax * f; p.rp[1] += ay * f; } } // elhaladáskor vállban kitér
        if (!p.megy && d - l < .05) { p.ra = true; p.rt = 0; } }); }
    function step(dt) {
      time += dt;
      zebra.forEach(z => { z.peds = 0; z.ker = z.ujker || false; z.ujker = false; z.kozel = false; });
      // gyalogosok
      peds.forEach(p => {
        p.var = false; p.megy = false;
        if (p.player) { p.vis = true; p.moving = false; if (p.all && !(p.path && p.t > 0 && p.zeb)) { p.typ = p.typ === 'zebra' && !p.zeb ? 'jarda' : p.typ; return; } // kérdés van a képernyőn: a járdán megvárja a választ
          if (!p.path || p.k >= p.path.length) { if (p.path && p.path.length) p.at = p.path[p.path.length - 1].n; p.path = null; if (p.pending !== null && p.pending !== undefined) { p.path = walkPath(p.at, p.pending); p.k = 0; p.t = 0; p.pending = null; if (p.path && !p.path.length) p.path = null; } if (!p.path) { p.p = W.nodes[p.at].slice(); return; } }
          if (p.t > 0 && !p.zeb && p.pending !== null && p.pending !== undefined && p.path[p.k]) { // séta közben új cél: azonnal fordul, nem megy el a szakasz végéig
            const st = p.path[p.k], from = p.k ? p.path[p.k - 1].n : p.at, np = walkPath(st.n, p.pending); if (np) { if (np.length && np[0].n === from) { p.at = st.n; p.path = np; p.t = 1 - p.t; } else { p.at = from; p.path = [st].concat(np); } p.k = 0; p.pending = null; } }
          if (p.t === 0 && p.pending !== null && p.pending !== undefined) { p.at = p.k ? p.path[p.k - 1].n : p.at; p.path = walkPath(p.at, p.pending); p.k = 0; p.pending = null; if (!p.path || !p.path.length) { p.path = null; return; } } }
        if (p.elo) { const e = p.elo, h = dist(e.a, e.b) || .01; e.t += p.v * dt / h; const t = Math.min(1, e.t); p.p = [e.a[0] + (e.b[0] - e.a[0]) * t, e.a[1] + (e.b[1] - e.a[1]) * t]; p.dir = [e.b[0] - e.a[0], e.b[1] - e.a[1]]; p.vis = true; p.megy = true; p.typ = 'auto'; p.zeb = false; if (e.o) { if (e.ki || t > .3 || !e.tovabb) { e.o.cel = 1; e.o.emb = .5; } e.o.arva = 0; } if (e.t >= 1 && e.szun > 0) { e.szun -= dt; p.megy = false; p.nezI = e.nez; p.klipS = e.klip || 'fog'; if (e.szun <= 0) { p.klipS = null; p.nezI = undefined; if (e.utana) e.utana(p); } return; } if (e.t >= 1) { p.elo = null; if (e.vege) beszall(p); else if (e.tovabb) p.elo = Object.assign({}, e, {a: e.b.slice(), b: e.tovabb, t: 0, tovabb: null, szun: 0, vege: e.vege || e.vege2}); else if (e.bent) { p.vis = false; p.at = G.buildings[p.to].node; p.b = p.to; p.p = W.nodes[p.at].slice(); p.inside = api.bent ? api.bent(p) : 6 + rnd() * 30; if (api.belepett) api.belepett(p); } else if (e.ki) p.p = W.nodes[p.at].slice(); } return; }
        if (p.inside > 0 && !p.player) { p.inside -= dt; if (p.inside <= 0 && p.sofor) { if (api.zart && api.zart(G.buildings[p.b].nev)) { beszall(p); return; } p.path = walkPath(p.at, p.autoN); p.k = 0; p.t = 0; p.vissza = true; if (!p.path) beszall(p); p.vis = false; return; } if (p.inside <= 0 && !p.kihiv && !(p.lanc && p.lanc.length) && rnd() > api.elenk) p.inside = 8 + rnd() * 25; if (p.inside <= 0 && api.terv) { const q = api.terv(p, peds.find(q => q.player)); if (!(q > 0)) { const A = api.ajtok && api.ajtok.get(p.b), ut = walkPath(p.at, G.buildings[p.to].node); if (!A || !ut || !ut.length) { p.inside = 3 + rnd() * 6; p.lanc = null; } else if (peds.some(o => o !== p && o.vis && o.elo && o.b === p.b && o.elo.ki)) p.inside = .8 + rnd() * 1.4; else { p.path = ut; p.k = 0; p.t = 0; p.vis = true; p.pos = null; p.rp = null; p.elo = {a: A.be, b: A.ki, tovabb: W.nodes[p.at].slice(), t: 0, ki: 1, o: A.o, yf: A.yf}; A.o.cel = 1; api.indul && api.indul(p); } } else p.inside = q; p.vis = false; return; } if (p.inside <= 0) { const pl = peds.find(q => q.player), kozel = (r0, r1) => { const l = okB.filter(i => { const b = G.buildings[i], d = dist(W.nodes[b.node], pl.p); return d > r0 && d < r1 && !(api.zart && api.zart(b.nev)); }); return l.length ? l[Math.floor(rnd() * l.length)] : -1; }; /* 12-25: élet a gyerek körül – aki messze jönne ki, a közeli házak egyikéből lép ki, és többnyire a környéken marad */ if (pl && !p.sofor && rnd() < .8 && dist(W.nodes[G.buildings[p.b].node], pl.p) > 170) { const i = kozel(35, 160); if (i >= 0) { p.b = i; p.at = G.buildings[i].node; p.p = W.nodes[p.at].slice(); } } let to = pl && rnd() < .72 ? kozel(25, 260) : -1; if (to === p.b) to = -1; if (to < 0) do { to = Math.floor(rnd() * NB0); } while (to === p.b); if (!okB.includes(to)) to = okB[Math.floor(rnd() * okB.length)]; p.path = api.zart && api.zart(G.buildings[to].nev) || !okB.includes(p.b) ? null : walkPath(p.at, G.buildings[to].node); p.k = 0; p.t = 0; p.to = to; if (!p.path) p.inside = 20; else if (peds.some(o => o !== p && o.vis && o.pos && Math.abs(o.pos[0] - p.p[0]) < 1.3 && Math.abs(o.pos[1] - p.p[1]) < 1.3)) { p.path = null; p.inside = .8 + rnd() * 1.4; } else { const A = api.ajtok && api.ajtok.get(p.b); if (A && p.path) { p.vis = true; p.pos = null; p.rp = null; p.elo = {a: A.be, b: A.ki, tovabb: W.nodes[p.at].slice(), t: 0, ki: 1, o: A.o, yf: A.yf}; A.o.cel = 1; } } /* 1232c: egyszerre csak egy ember lép ki az ajtón */ } p.vis = false; return; }
        if (p.sofor && p.vissza && (!p.path || p.k >= p.path.length)) { p.vis = true; p.path = null; { const v = p.sofor, aj = ajtoja(v), L2 = v.len / 2 + .42, far = [v.c[0] - v.dir[0] * L2 + v.r[0] * .55, v.c[1] - v.dir[1] * L2 + v.r[1] * .55]; p.elo = p.szat ? {a: W.nodes[p.autoN].slice(), b: far, tovabb: aj, szun: 2.2, nez: Math.atan2(v.dir[0] - v.r[0] * .4, v.dir[1] - v.r[1] * .4), klip: 'fog', utana: q => { q.szat = null; }, t: 0, vege2: true} : {a: W.nodes[p.autoN].slice(), b: aj, t: 0, vege: true}; } return; }
        p.vis = true; if (!p.player && (!p.path || p.k >= p.path.length)) { const A = api.ajtok && api.ajtok.get(p.to); if (A && p.path) { /* 1232f: az ajtón megy be (eddig az ajtó előtt vagy a falon át tűnt el) */ p.path = null; p.zeb = false; p.elo = {a: p.p.slice(), b: A.ki, tovabb: A.be, t: 0, bent: 1, o: A.o, yf: A.yf}; return; } p.at = G.buildings[p.to].node; p.b = p.to; p.inside = api.bent ? api.bent(p) : 6 + rnd() * 30; return; }
        if (p.szunet > 0 && !p.player) { p.szunet -= p.zeb ? 99 : dt; if (p.szunet <= 0) { p.klipS = null; p.nezI = undefined; p.partner = null; } return; } // 1232j: beszélget vagy kirakatot néz
        const st = p.path[p.k], a = W.nodes[p.k ? p.path[p.k - 1].n : p.at], b = W.nodes[st.n], seg = dist(a, b) || .01; const z = zebraOfLink.get(st.link);
        if (z && p.t === 0) { // zebra: megáll, körbenéz, és csak akkor lép le, ha nincs közel autó
          if (p.nezS !== st) { p.nezS = st; p.nez = 0; } p.nez += dt;
          const danger = z.hits.some(h => approaching(h.lane, h.s)) || z.hits.some(h => onLane[h.lane].some(o => !o.parked && ((o.s < h.s && ((h.s - o.s < 6 + o.v * 1.2 + o.len / 2 && o.v > .3) || (h.s - o.s < 12 && o.waited > 3 && !z.ker && !z.kar))) || (o.s >= h.s && o.s - h.s < o.len / 2 + 2.5) || Math.abs(o.s - h.s) < o.len / 2 + 1.5)) || L[h.lane].prev.some(pid => onLane[pid].some(o => !o.parked && o.v > .3 && L[pid].len - o.s + h.s < 6 + o.v * 1.2 + o.len / 2))); if (danger || (z.kar && !gyalogZold(z)) || p.nez < (p.player ? NEZIDO : .9)) { p.p = a.slice(); p.dir = [b[0] - a[0], b[1] - a[1]]; p.var = true; p.varT = (p.varT || 0) + dt; if (p.player && !z.kar && p.varT > 1.5 && p.varT % 14 < 9 && !(root.VAROS && root.VAROS.utazik)) z.ujker = true; /* 1232r: aki taxiban vagy buszon ül, az nem vár a zebránál (ezért állt a saját taxija öt percig) */ return; } p.varT = 0; } // a gyereknek 1,5 mp után elsőbbséget adnak az autók (időnként elengedi őket, hogy ne legyen dugó)
        if (z) { z.peds++; p.zebT = (p.zebT || 0) + dt; if (p.t > .12 && p.t < .92) z.kozel = true; } else p.zebT = 0; if (p.player) p.moving = true;
        p.dir = [b[0] - a[0], b[1] - a[1]]; p.zeb = !!z; p.megy = true; p.typ = W.links[st.link].type;
        p.t += (p.player && z ? 1.75 : p.v) * (p.fek === undefined ? 1 : z && p.zebT > 6 ? Math.max(.85, p.fek) : p.fek) * dt / seg; if (p.t >= 1) { p.t = 0; if (p.player) p.at = st.n; p.k++; p.p = b.slice(); return; } // pontosan az útpontra ér (nem ugrik vissza!)
        const t = p.t; p.p = [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]; });
      kikerul(dt);
      // járművek
      vehicles.forEach(v => {
        if (v.parked) { v.wait -= dt; if (v.sofor) { v.sofT += dt; if (v.sofT > 480) { const p = v.sofor; beszall(p); } } if (v.wait <= 0) depart(v); return; }
        // foglalás feloldása: ha a megálló vonal előtt áll 2 mp-nél tovább, elengedi az ívet (ne zárja el a többieket)
        if (v.resv !== undefined && v.resv !== null && v.lane !== v.resv) { if (v.v < .2) { v.resvT = (v.resvT || 0) + dt; if (v.resvT > 2) { const o = occ.get(v.resv); if (o) o.delete(v); v.resv = null; v.resvT = 0; } } else v.resvT = 0; }
        const l = L[v.lane];
        let vmax = l.kind === 'fo' ? 11 : 7; if (l.type === 'kanyar') vmax = l.fordul === 'egyenes' ? 8 : 5; if (l.type === 'gyuru' || l.type === 'behajtas' || l.type === 'kihajtas') vmax = 6; if (v.kind === 'busz') vmax = Math.min(vmax, 9);
        v.szog = 0; // ki- és beállás a parkolósávba: ívben, a kocsi orra is fordul
        if (v.ki) { const x = (v.s - v.ki.s) / PLEN; if (x >= 1 || x < 0) { v.lat = 0; v.ki = null; } else { v.lat = v.ki.lat * (1 - x * x * (3 - 2 * x)); v.szog = -Math.atan(v.ki.lat * 6 * x * (1 - x) / PLEN); vmax = Math.min(vmax, 3.5); } }
        else if (v.target && v.path && v.pi === v.path.length - 1) { const x = 1 - (v.target.s - v.s) / PLEN; if (x > 0) { const y = Math.min(1, x); v.lat = v.target.lat * y * y * (3 - 2 * y); v.szog = Math.atan(v.target.lat * 6 * y * (1 - y) / PLEN); vmax = Math.min(vmax, 3.5); } }
        // busz: a megállónál szépen kihúzódik a járda mellé, aztán visszasorol (st.lat: mennyire)
        if (v.kind === 'busz') { v.lat = 0; for (const st of v.line.stops || []) if (st.lane === v.lane && !st.allomas) { const g = v.s - st.s, x = 1 - Math.abs(g) / OBOL; if (x > 0) { const la = st.lat === undefined ? 2.3 : st.lat; v.lat = la * x * x * (3 - 2 * x); v.szog = -Math.sign(g) * Math.atan(la * 6 * x * (1 - x) / OBOL); if (x < .95) vmax = Math.min(vmax, 5.5); } } }
        if (v._zebra && v.v < .3) v.zebV = (v.zebV || 0) + dt; else if (v.v > 2.5) v.zebV = 0; v._zebra = false; v._why = ''; v._slow = false; v.wantFlag = false; let d = aheadDist(v, 40), dT = Infinity;
        if (v._slow) vmax = Math.min(vmax, v.kind === 'busz' ? 3.5 : 4.5);
        // zebrán nem állunk meg: ha a megállási pont a zebrára esne, előtte állunk meg
        if (d < 40) for (const z of zebraOn[v.lane]) { const stopC = v.s + Math.max(0, d); if (z.s > v.s + v.len / 2 - .5 && stopC + v.len / 2 > z.s - 2 && stopC - v.len / 2 < z.s + 2.5) { const g = z.s - v.s - v.len / 2 - 2; if (g > -.3 && g < d) { d = Math.max(0, g); v._why = 'zebra előtt vár'; } } }
        // körforgalomba behajtó: amíg nincs bent, enged a körben érkezőnek
        if (l.type === 'behajtas') { const r = l.len - v.s; if (v.s < l.yieldS && v.commit !== l.id) {           if (ringComing(l, v)) { const g = l.yieldS - v.s; if (g < d) { d = g; v._why = 'enged a körben'; } } } }
        // busz: megálló
        if (v.kind === 'busz') { const st = (v.line.stops || []).find(st => st.lane === v.lane && st.s > v.s && !v.served.has(st)); if (st) { const g = st.s - v.s; dT = Math.min(dT, g); if (g < .6 && v.v < .3) { v.stopT += dt; if (v.stopT > (st.allomas ? 10 : 4)) { v.served.add(st); v.stopT = 0; stats.busStops++; } } } }
        // parkolás: a célhely előtt lassít, odaáll
        if (v.target && v.pi === v.path.length - 1) { const g = v.target.s - v.s; dT = Math.min(dT, g); if (g < .8 && v.v < .5) { v.s = v.target.s; v.parked = v.target; v.target = null; v.path = null; v.v = 0; v.lat = v.parked.lat; v.szog = 0; v.wait = 20 + rnd() * 60; stats.arrived++; if (v.taxi) { v.wait = 1e9; v.cel = null; v.megjott = true; v.goal = null; } else kiszall(v); return; } }
        const want = Math.min(vmax, Math.sqrt(Math.max(0, 2 * 4 * (d - GAP))), (dT < .35 ? 0 : Math.sqrt(4 * dT))); // biztonságos megállási távolság; célhelyre pontosan odaáll
        v.v = want > v.v ? Math.min(want, v.v + 2.5 * dt) : Math.max(want, v.v - 7 * dt);
        if (v._zebra && v.v < .2) stats.zebraStops++;
        if (v.wantFlag) { v.wantT += dt; waiting.add(v); } else if (waiting.has(v)) { waiting.delete(v); v.wantC = null; v.wantT = 0; }
        v.s += v.v * dt; v.waited = v.v < .1 ? v.waited + dt : 0;
        if (v.waited > 120 && !v.flagged) { v.flagged = true; stats.stuck.push({id: v.id, k: v.kind, t: Math.round(time), p: U.pointAt(l.pl, v.s).map(Math.round), lane: v.lane, type: l.type, why: v._why}); }
        while (v.s >= L[v.lane].len) { const over = v.s - L[v.lane].len; if (!v.path) { v.s = L[v.lane].len; break; } v.pi++; if (v.pi >= v.path.length) { if (v.loop) { v.pi = 0; v.served.clear(); } else { v.s = L[v.lane].len; v.pi--; break; } }
          setLane(v, v.path[v.pi]); v.s = over; }
        iranyba(v); });
      vehicles.forEach(v => { if (v.parked) iranyba(v); });
    }
    // ---- ütközés-ellenőrzés (forgatott téglalapok) ----
    function corners(v) { let d = v.dir || [1, 0], c = v.c || v.p; if (v.f && v.rk) { const x = v.f[0] - v.rk[0], z = v.f[1] - v.rk[1], l = Math.hypot(x, z) || 1; d = [x / l, z / l]; c = [(v.f[0] + v.rk[0]) / 2, (v.f[1] + v.rk[1]) / 2]; } const r = [-d[1], d[0]]; const hl = v.len / 2, hw = v.w / 2;
      return [[c[0] + d[0] * hl + r[0] * hw, c[1] + d[1] * hl + r[1] * hw], [c[0] + d[0] * hl - r[0] * hw, c[1] + d[1] * hl - r[1] * hw], [c[0] - d[0] * hl - r[0] * hw, c[1] - d[1] * hl - r[1] * hw], [c[0] - d[0] * hl + r[0] * hw, c[1] - d[1] * hl + r[1] * hw]]; }
    function sep(A, B) { for (const P of [A, B]) for (let i = 0; i < 4; i++) { const a = P[i], b = P[(i + 1) % 4], n = [b[1] - a[1], a[0] - b[0]]; let amin = Infinity, amax = -Infinity, bmin = Infinity, bmax = -Infinity; A.forEach(q => { const x = q[0] * n[0] + q[1] * n[1]; amin = Math.min(amin, x); amax = Math.max(amax, x); }); B.forEach(q => { const x = q[0] * n[0] + q[1] * n[1]; bmin = Math.min(bmin, x); bmax = Math.max(bmax, x); }); if (amax < bmin || bmax < amin) return true; } return false; }
    function checkCollisions() { const mv = vehicles.filter(v => v.p); for (let i = 0; i < mv.length; i++) for (let j = i + 1; j < mv.length; j++) { const a = mv[i], b = mv[j]; if (dist(a.p, b.p) > 14) continue; if (!sep(corners(a), corners(b))) stats.collisions.push({t: Math.round(time * 10) / 10, a: a.id, b: b.id, p: a.p.map(Math.round), la: L[a.lane].type, lb: L[b.lane].type}); } }
    function addPlayer(node) { const p = {id: peds.length, player: true, at: node, path: null, k: 0, t: 0, p: W.nodes[node].slice(), v: 3.2, inside: 0, col: '#e84a5f', pending: null, vis: true}; peds.push(p); return p; }
    function goTo(p, node) { if (node === p.at && !p.path) return; p.pending = node; }
    Object.assign(api, {walkPath, NEZIDO, step, vehicles, peds, zebra, spots, stats, checkCollisions, corners, addPlayer, goTo, taxiUt, turaUt, taxiAll, lezar, csp: CSP, jelzes, gyalogZold, buszUt, buszTav, buszUgras, allB, get taxi() { return taxi; }}); Object.defineProperty(api, 'time', {get: () => time}); return api;
  }
  if (typeof module !== 'undefined' && module.exports) module.exports = Forgalom; else root.Forgalom = Forgalom;
})(this);
