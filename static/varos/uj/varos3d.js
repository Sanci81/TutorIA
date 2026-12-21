/* TutorIA Island – 1. város, 3D nézet (2. lépés eleje).
 * Az úthálózat (utgraf.js) és a forgalom (forgalom.js) ugyanaz, mint a felülnézetben – itt 3D-ben rajzoljuk:
 * utak, járdák, zebrák, körforgalmak pálmával, óváros macskaköves sikátorokkal, házak, parkok, autók, buszok, gyalogosok.
 * A házak egyszerű formák (később Meshy-modellekre cseréljük őket ugyanezeken a helyeken). */
(async function () {
  'use strict';
  const THREE = await import(window.THREE_URL || URL.createObjectURL(new Blob([document.getElementById('threesrc').textContent], {type: 'text/javascript'})));
  const T = window.TERV, FEL = T.FELULET, G = UTGRAF.build(T), F = Forgalom(G, T, {cars: 90, peds: 110, seed: 7});
  const U = G.util;
  const homeB = G.buildings.find(b => b.nev === 'Otthon') || G.buildings[0]; const player = F.addPlayer(homeB.node);
  // ---------- alap ----------
  const cv = document.getElementById('c');
  const renderer = new THREE.WebGLRenderer({canvas: cv, antialias: true, logarithmicDepthBuffer: true, preserveDrawingBuffer: !!window.FIX});
  renderer.setPixelRatio(window.FIX ? 1 : Math.min(2, devicePixelRatio));
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
  const scene = new THREE.Scene(); scene.background = new THREE.Color('#a9d4f2'); scene.fog = new THREE.Fog('#bfe0f5', 900, 4200);
  const camera = new THREE.PerspectiveCamera(45, 16 / 9, 1.5, 120000);
  function size() { const w = window.FIX ? 1280 : innerWidth, h = window.FIX ? 720 : innerHeight; renderer.setSize(w, h, false); cv.style.width = w + 'px'; cv.style.height = h + 'px'; camera.aspect = w / h; camera.updateProjectionMatrix(); }
  size(); addEventListener('resize', size);
  scene.add(new THREE.HemisphereLight('#eaf6ff', '#8a9a6a', 1.15));
  const sun = new THREE.DirectionalLight('#fff4e0', 2.2); sun.position.set(380, 420, 120); sun.target.position.set(620, 0, 420);
  sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); const sc = sun.shadow.camera; sc.left = -560; sc.right = 560; sc.top = 560; sc.bottom = -560; sc.near = 50; sc.far = 1400; sun.shadow.bias = -0.0006; sun.shadow.normalBias = 1.2;
  scene.add(sun, sun.target);
  const M = (c, o) => new THREE.MeshStandardMaterial(Object.assign({color: c, roughness: .9, metalness: 0}, o || {}));
  // ---------- textúrák (kódból rajzolt, nem kell letölteni) ----------
  function canvasTex(w, h, draw, rep) { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); } return t; }
  const rnd = (() => { let s = 99; return () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; }; })();
  const cobble = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#b9a98c'; g.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 16) for (let x = (y / 16) % 2 ? 8 : 0; x < w; x += 16) { g.fillStyle = `hsl(35,${18 + rnd() * 10}%,${58 + rnd() * 14}%)`; g.beginPath(); g.ellipse(x + 8, y + 8, 7, 6.5, 0, 0, 7); g.fill(); } }, [1, 1]);
  const grassT = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#9cc47a'; g.fillRect(0, 0, w, h); for (let i = 0; i < 2500; i++) { g.fillStyle = `hsla(${88 + rnd() * 20},45%,${36 + rnd() * 18}%,.35)`; g.fillRect(rnd() * w, rnd() * h, 2, 2); } }, [180, 180]);
  function wallTex(base, rows, cols, door, shutter) { return canvasTex(256, 256, (g, w, h) => { g.fillStyle = base; g.fillRect(0, 0, w, h);
    const cw = w / cols, rh = h / rows; for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { const x = c * cw + cw * .28, y = r * rh + rh * .22, ww = cw * .44, hh = rh * .5;
      if (door && r === rows - 1 && c === Math.floor(cols / 2)) { g.fillStyle = door; g.fillRect(c * cw + cw * .3, r * rh + rh * .25, cw * .4, rh * .75); continue; }
      g.fillStyle = '#3d4b57'; g.fillRect(x, y, ww, hh); if (shutter) { g.fillStyle = shutter; g.fillRect(x - ww * .32, y, ww * .3, hh); g.fillRect(x + ww * 1.02, y, ww * .3, hh); } g.fillStyle = 'rgba(255,255,255,.25)'; g.fillRect(x, y, ww * .45, hh * .4); } }); }
  const TEX = {ovaros: wallTex('#fbfaf6', 2, 2, '#2e6da4', '#2f7a4a'), ovaros2: wallTex('#fbf8f0', 2, 2, '#8a3b2a', null), ovaros3: wallTex('#f7f1e3', 3, 2, '#2f7a4a', '#2e6da4'), lakas: wallTex('#efe3c8', 4, 4, null, null), lakas2: wallTex('#f2f2ee', 4, 3, null, '#c98a3a'), csaladi: wallTex('#f7efe1', 2, 3, '#7a4a2a', null), part: wallTex('#fdfbf6', 2, 2, '#2e86c1', '#2e86c1'), part2: wallTex('#fbf3e4', 2, 2, '#e07a2e', null), csaladi2: wallTex('#eef3f6', 2, 2, '#2f6fd1', null)};
  // ---------- talaj, tenger, part ----------
  function shapeOf(pts) { const sh = new THREE.Shape(); pts.forEach((p, i) => i ? sh.lineTo(p[0], -p[1]) : sh.moveTo(p[0], -p[1])); return sh; }
  function smoothClosed(pts, n) { const out = [], N = pts.length; for (let i = 0; i < N; i++) { const p0 = pts[(i - 1 + N) % N], p1 = pts[i], p2 = pts[(i + 1) % N], p3 = pts[(i + 2) % N]; for (let k = 0; k < n; k++) { const t = k / n, t2 = t * t, t3 = t2 * t; out.push([.5 * (2 * p1[0] + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3), .5 * (2 * p1[1] + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)]); } } return out; }
  function inPoly0(p, poly) { let c = false; for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) { const a = poly[i], b = poly[j]; if ((a[1] > p[1]) !== (b[1] > p[1]) && p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0]) c = !c; } return c; }
  function segDist0(p, a, b) { const ab = [b[0] - a[0], b[1] - a[1]], L2 = ab[0] * ab[0] + ab[1] * ab[1]; let t = L2 ? ((p[0] - a[0]) * ab[0] + (p[1] - a[1]) * ab[1]) / L2 : 0; t = Math.max(0, Math.min(1, t)); return Math.hypot(p[0] - a[0] - ab[0] * t, p[1] - a[1] - ab[1] * t); }
  const flat = (geo, y) => { geo.rotateX(-Math.PI / 2); geo.translate(0, y, 0); return geo; };
  const sea = new THREE.Mesh(flat(new THREE.PlaneGeometry(200000, 200000), -1.1), M('#2f86c4', {roughness: .25, metalness: .1})); sea.position.set(15000, 0, -5000); sea.receiveShadow = true; scene.add(sea);
  const islandPts = smoothClosed(T.ISLAND, 8);
  // a sziget többi része kelet felé (hegyek a távolban)
  // ---------- az egész TutorIA Island (a város a délnyugati csücsökben) ----------
  const BIG = smoothClosed(T.SZIGET, 6); let terrainH = () => 0;
  { // sekély víz a part körül
    const cxm = BIG.reduce((a, p) => a + p[0], 0) / BIG.length, czm = BIG.reduce((a, p) => a + p[1], 0) / BIG.length;
    const off = BIG.map((p, i) => { const a = BIG[(i - 1 + BIG.length) % BIG.length], b = BIG[(i + 1) % BIG.length]; let nx = b[1] - a[1], nz = -(b[0] - a[0]); const l = Math.hypot(nx, nz) || 1; nx /= l; nz /= l; if ((p[0] - cxm) * nx + (p[1] - czm) * nz < 0) { nx = -nx; nz = -nz; } return [p[0] + nx * (p[0] < 450 && p[1] > -60 && p[1] < 900 ? 26 : 60), p[1] + nz * (p[0] < 450 && p[1] > -60 && p[1] < 900 ? 26 : 60)]; });
    const sh = new THREE.Mesh(flat(new THREE.ShapeGeometry(shapeOf(off)), -0.45), M('#5fb8de', {roughness: .3})); scene.add(sh);
  }
  { // domborzat: a városban sík, kelet felé dombok és hegyek a sziget gerincén, körben homokos part
    const X0 = -400, X1 = 30300, Z0 = -14700, Z1 = 4200, ST = 95; const nx = Math.round((X1 - X0) / ST), nz = Math.round((Z1 - Z0) / ST);
    const geo = new THREE.PlaneGeometry(X1 - X0, Z1 - Z0, nx, nz); geo.rotateX(-Math.PI / 2); geo.translate((X0 + X1) / 2, 0, (Z0 + Z1) / 2);
    const pa = geo.getAttribute('position'), cols = [], uvs = [], c = new THREE.Color();
    const edgeD = p => { let m = 1e9; for (let i = 0; i < BIG.length; i++) { const a = BIG[i], b = BIG[(i + 1) % BIG.length]; m = Math.min(m, segDist0(p, a, b)); } return m; };
    const sstep = (a, b, x) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
    const HILLS = T.SZIGET_HEGYEK || [];
    const HGT = (x, z, dc) => { const cityD = Math.max(0, x - 1250) + Math.max(0, -60 - z) + Math.max(0, z - 880); const flatMask = sstep(250, 1200, cityD) * sstep(80, 900, dc);
      let hill = 0; for (const hh of HILLS) { const d2 = ((x - hh[0]) ** 2 + (z - hh[1]) ** 2) / (hh[2] * hh[2]); hill = Math.max(hill, Math.exp(-d2) * (330 + hh[2] * .12)); }
      return flatMask * (hill * (.8 + .35 * nzF(x * .5, z * .5)) + 30 * (nzF(x * .35, z * .35) + 1)); };
    terrainH = (x, z) => Math.max(0, HGT(x, z, edgeD([x, z])));
    const nzF = (x, z) => Math.sin(x * .006) * Math.cos(z * .007) * .5 + Math.sin(x * .013 + 1.3) * Math.sin(z * .011 + .7) * .3 + Math.sin(x * .031 + z * .027) * .15 + Math.cos(z * .019 - x * .009) * .2;
    const sstep0 = (a, b, x) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
    for (let i = 0; i < pa.count; i++) { const x = pa.getX(i), z = pa.getZ(i), p = [x, z]; const inside = inPoly0(p, BIG); let h, col;
      if (!inside) { h = -6; col = '#d9c89a'; }
      else { const dc = edgeD(p); h = HGT(x, z, dc);
        col = dc < 45 && !(x < 1250 && z > -60 && z < 860) ? '#ecdcaa' : h < 8 ? '#a5c784' : h < 60 ? '#9cb873' : h < 160 ? '#93a86a' : h < 260 ? '#a8956c' : h < 360 ? '#9a8866' : '#d9d3c7'; if (h < .3) h = -.6; }
      pa.setY(i, h); c.set(col); cols.push(c.r, c.g, c.b); uvs.push(x / 7, z / 7); }
    geo.setAttribute('color', new THREE.Float32BufferAttribute(cols, 3)); geo.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2)); geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({vertexColors: true, map: grassT, roughness: 1, flatShading: false})); m.receiveShadow = true; scene.add(m); }
  function roadOnTerrain(pts, w) { const pl = []; for (let i = 0; i < pts.length - 1; i++) { const a = pts[i], b = pts[i + 1], n = Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / 20); for (let k = 0; k < n; k++) pl.push([a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n]); } pl.push(pts[pts.length - 1]);
    const pos = [], idx = []; pl.forEach((p, i) => { const a = pl[Math.max(0, i - 1)], b = pl[Math.min(pl.length - 1, i + 1)], d = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, nx = -(b[1] - a[1]) / d, nz = (b[0] - a[0]) / d; const y = terrainH(p[0], p[1]) + .35;
      pos.push(p[0] + nx * w / 2, y, p[1] + nz * w / 2, p[0] - nx * w / 2, y, p[1] - nz * w / 2); if (i) { const k = i * 2; idx.push(k - 2, k, k - 1, k - 1, k, k + 1); } });
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); const m = new THREE.Mesh(g, M('#5d676f')); m.receiveShadow = true; scene.add(m); }
  ['FOUT', 'FOUT2', 'FOUT3', 'FOUT4'].forEach(k => T[k] && roadOnTerrain(T[k], 9));
  [['VAROS2', '2. város – középiskola (később)'], ['VAROS3', '3. város – egyetem (később)']].forEach(([k, t]) => { const p = T[k]; if (!p) return; const y = terrainH(p[0], p[1]);
    for (let i = 0; i < 40; i++) { const a = rnd() * 6.28, r = 30 + rnd() * 160; const x = p[0] + Math.cos(a) * r, z = p[1] + Math.sin(a) * r; const hh = 5 + rnd() * 6; const m = new THREE.Mesh(new THREE.BoxGeometry(9, hh, 9), M('#f2ede2')); m.position.set(x, terrainH(x, z) + hh / 2, z); m.rotation.y = rnd() * 3; m.castShadow = true; scene.add(m); const r2 = new THREE.Mesh(new THREE.ConeGeometry(7, 3, 4), M('#c4643f')); r2.position.set(x, terrainH(x, z) + hh + 1.5, z); r2.rotation.y = Math.PI / 4 + m.rotation.y; scene.add(r2); }
    const c = document.createElement('canvas'); c.width = 1024; c.height = 128; const g = c.getContext('2d'); g.fillStyle = 'rgba(255,255,255,.92)'; g.beginPath(); g.roundRect(8, 16, 1008, 96, 40); g.fill(); g.fillStyle = '#1d2b36'; g.font = 'bold 54px Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(t, 512, 66);
    const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; const sp = new THREE.Sprite(new THREE.SpriteMaterial({map: tx})); sp.scale.set(1600, 200, 1); sp.position.set(p[0], y + 400, p[1]); scene.add(sp); });
  // ---------- szalagok (utak, járdák) ----------
  function ribbon(pl, w, y, off) { const pos = [], idx = []; off = off || 0;
    for (let i = 0; i < pl.length; i++) { const a = pl[Math.max(0, i - 1)], b = pl[Math.min(pl.length - 1, i + 1)], d = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, nx = -(b[1] - a[1]) / d, nz = (b[0] - a[0]) / d;
      const cxp = pl[i][0] + nx * off, czp = pl[i][1] + nz * off; pos.push(cxp + nx * w / 2, y, czp + nz * w / 2, cxp - nx * w / 2, y, czp - nz * w / 2); if (i) { const k = i * 2; idx.push(k - 2, k, k - 1, k - 1, k, k + 1); } }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g; }
  function mergeAdd(geos, mat, opt) { if (!geos.length) return; const pos = [], idx = []; let base = 0; geos.forEach(g => { const p = g.getAttribute('position').array; for (let i = 0; i < p.length; i++) pos.push(p[i]); const ix = g.getIndex().array; for (let i = 0; i < ix.length; i++) idx.push(ix[i] + base); base += p.length / 3; });
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
    if (opt && opt.uvScale) { const uv = []; for (let i = 0; i < pos.length; i += 3) uv.push(pos[i] / opt.uvScale, pos[i + 2] / opt.uvScale); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); }
    const m = new THREE.Mesh(g, mat); m.receiveShadow = true; scene.add(m); return m; }
  function disc(x, z, rx, ry, rot, y) { const g = new THREE.CircleGeometry(1, 48); g.scale(rx, ry, 1); g.rotateZ(-rot); g.rotateX(-Math.PI / 2); g.translate(x, y, z); g.setIndex(g.getIndex() || null); return g; }
  const ASF = M('#5d676f', {roughness: .95}), JARDA = M('#ddd8cc'), JARDA2 = M('#cfc9bb'), WHITE = M('#f6f6f2'), SARGA = M('#f2c94c'), ZOLD = M('#3fae5a'), KOVES = M('#f2ece0', {map: cobble}), SETANY = M('#e2cfa6', {map: cobble});
  // Az aszfalt, a járda és a biciklisáv EGYETLEN kiszámolt felületből jön (felulet_adat.js) – hézag és átfedés nélkül illeszkednek.
  const JY = .24, AY = .10;   // járda és aszfalt magassága
  const inLayer = (polys, p) => polys.some(rs => inPoly0(p, rs[0]) && !rs.slice(1).some(h => inPoly0(p, h)));
  function layer(polys, y, mat) { const shs = polys.map(rs => { const sh = shapeOf(rs[0]); rs.slice(1).forEach(h => { const q = new THREE.Path(); h.forEach((p, i) => i ? q.lineTo(p[0], -p[1]) : q.moveTo(p[0], -p[1])); sh.holes.push(q); }); return sh; }); const m = new THREE.Mesh(flat(new THREE.ShapeGeometry(shs, 1), y), mat); m.receiveShadow = true; scene.add(m); return m; }
  function szegely(polys, y0, y1, mat) { const pos = [], idx = []; polys.forEach(rs => rs.forEach(r => r.forEach((a, i) => { const b = r[(i + 1) % r.length], k = pos.length / 3; pos.push(a[0], y0, a[1], b[0], y0, b[1], b[0], y1, b[1], a[0], y1, a[1]); idx.push(k, k + 1, k + 2, k, k + 2, k + 3); }))); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); scene.add(new THREE.Mesh(g, mat)); }
  // talaj: a fű, a homok és az óvárosi kövezet NEM fedi egymást (egy sík, kivágva), ezért nem villoghat
  const fuT = canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#9cc47a'; g.fillRect(0, 0, w, h); for (let i = 0; i < 9000; i++) { g.fillStyle = `hsla(${86 + rnd() * 24},${38 + rnd() * 18}%,${38 + rnd() * 22}%,.30)`; g.fillRect(rnd() * w, rnd() * h, 2 + rnd() * 3, 2 + rnd() * 5); } }, [.09, .09]);
  const koT0 = cobble.clone(); koT0.repeat.set(.2, .2); koT0.needsUpdate = true;
  layer(FEL.fu, 0, M('#a9cb88', {map: fuT})); layer(FEL.homok, 0, M('#ecdcaa')); layer(FEL.ovtalaj, 0, M('#d6c6a4', {map: koT0}));
  // járda: színes márványlapok (krém, rózsa, tengerzöld), a sarkokban kis terrakotta kockákkal
  const MARVANY = canvasTex(1024, 1024, (g, w) => { const n = 4, c = w / n, PAL = [['#f1e9da', '#c9b79c'], ['#e3b7a6', '#b9806c'], ['#f1e9da', '#c9b79c'], ['#a9c8c6', '#6f9c9b']];
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const [b, er] = PAL[(i + j * 3) % 4]; g.save(); g.beginPath(); g.rect(i * c, j * c, c, c); g.clip(); g.fillStyle = b; g.fillRect(i * c, j * c, c, c);
      for (let k = 0; k < 14; k++) { g.fillStyle = `rgba(255,255,255,${.05 + rnd() * .10})`; g.beginPath(); g.ellipse((i + rnd()) * c, (j + rnd()) * c, 20 + rnd() * 70, 12 + rnd() * 40, rnd() * 3, 0, 7); g.fill(); }
      for (let k = 0; k < 7; k++) { g.strokeStyle = er; g.globalAlpha = .18 + rnd() * .38; g.lineWidth = .8 + rnd() * 3; let x = (i + rnd()) * c, y = (j + rnd()) * c; const a = .6 + rnd() * .7; g.beginPath(); g.moveTo(x, y); for (let q = 0; q < 6; q++) { x += Math.cos(a + (rnd() - .5) * 1.4) * 55; y += Math.sin(a + (rnd() - .5) * 1.4) * 55; g.lineTo(x, y); } g.stroke(); } g.globalAlpha = 1; g.restore(); }
    g.strokeStyle = '#b8ab96'; g.lineWidth = 5; for (let k = 0; k <= n; k++) { g.beginPath(); g.moveTo(0, k * c); g.lineTo(w, k * c); g.moveTo(k * c, 0); g.lineTo(k * c, w); g.stroke(); }
    for (let i = 0; i <= n; i++) for (let j = 0; j <= n; j++) { g.save(); g.translate(i * c, j * c); g.rotate(Math.PI / 4); g.fillStyle = (i + j) % 2 ? '#c06a48' : '#5e8f93'; g.fillRect(-22, -22, 44, 44); g.strokeStyle = '#b8ab96'; g.lineWidth = 3; g.strokeRect(-22, -22, 44, 44); g.restore(); } }, [.2, .2]); MARVANY.anisotropy = 12;
  layer(FEL.aszfalt, AY, ASF); layer(FEL.jarda, JY, M('#f4efe6', {map: MARVANY, roughness: .5})); layer(FEL.bicikli, JY, M('#58b368')); layer(FEL.bicikliAt, AY + .02, M('#4aa35a'));
  szegely(FEL.gyalogut.concat(FEL.kovezet, FEL.setany), -.12, .035, M('#b9a98c', {side: THREE.DoubleSide}));
  szegely(FEL.jarda.concat(FEL.bicikli), -.12, JY, M('#c9c4b8', {side: THREE.DoubleSide}));
  const marks = [], zebS = new Map(); FEL.zebrak.forEach(z => { if (!zebS.has(z.el)) zebS.set(z.el, []); zebS.get(z.el).push(z.s); });
  G.edges.forEach(e => { if (e.oneway) return; const L = U.plLen(e.pl), zs = (zebS.get(e.id) || []).concat(FEL.bicajAt.filter(z => z.el === e.id).map(z => U.closestOnPl(e.pl, z.p).s)); for (let s = 2; s < L - 4; s += 6) { if (zs.some(z => s + 3 > z - 3 && s < z + 3)) continue; marks.push(ribbon([U.pointAt(e.pl, s), U.pointAt(e.pl, s + 1.5), U.pointAt(e.pl, s + 3)], .22, AY + .03)); } });
  { // PARKOLÓSÁV: más színű burkolat, fehér helyvonalak
    const off = (l, s, o) => { const p = U.pointAt(l.pl, s), t = U.tangentAt(l.pl, s); return [p[0] - t[1] * o, p[1] + t[0] * o]; }; const pk = [], runs = new Map(); G.bays.forEach(b => { if (!runs.has(b.run)) runs.set(b.run, []); runs.get(b.run).push(b); });
    runs.forEach(r => { const l = G.lanes[r[0].lane], a = r[0].s - 3, z = r[r.length - 1].s + 3, o0 = r[0].lat - 1.2, o1 = r[0].lat + 1.17, k = (o0 + o1) / 2, pl = []; for (let s = a; s <= z + .01; s += 1.5) pl.push(off(l, s, k)); pk.push(ribbon(pl, o1 - o0, AY + .015)); const kl = []; for (let s = a; s <= z + .01; s += 1.5) kl.push(off(l, s, o0)); marks.push(ribbon(kl, .14, AY + .03)); for (let s = a; s <= z + .01; s += 6) marks.push(ribbon([off(l, s, o0), off(l, s, o1)], .13, AY + .03)); });
    mergeAdd(pk, M('#78818a')); }
  FEL.bicajAt.forEach(z => { const [dx, dy] = z.d, L = z.h; for (const sd of [-1, 1]) for (let t = -L + .45; t <= L - .3; t += 1) { const c = [z.p[0] + dx * t - dy * sd * .95, z.p[1] + dy * t + dx * sd * .95]; marks.push(ribbon([[c[0] - dx * .25, c[1] - dy * .25], [c[0] + dx * .25, c[1] + dy * .25]], .5, AY + .04)); } }); // kerékpáros átkelő: két sor fehér négyzet
  mergeAdd(marks, WHITE);
  { // kerékpár-jelek a biciklisávon
    const t = canvasTex(64, 64, (g, w, h) => { g.clearRect(0, 0, w, h); g.strokeStyle = '#ffffff'; g.lineWidth = 5; for (const x of [16, 48]) { g.beginPath(); g.arc(x, 42, 11, 0, 7); g.stroke(); } g.beginPath(); g.moveTo(16, 42); g.lineTo(28, 22); g.lineTo(44, 22); g.lineTo(48, 42); g.moveTo(28, 22); g.lineTo(34, 42); g.lineTo(44, 22); g.stroke(); });
    const jel = []; G.edges.forEach(e => { if (!e.bike) return; const L = U.plLen(e.pl), o = (e.kind === 'fo' ? 7.25 : 6) + 1.4; for (let s = 14; s < L - 12; s += 26) for (const sd of [1, -1]) { const p = U.pointAt(e.pl, s), d = U.tangentAt(e.pl, s); if (!inLayer(FEL.bicikli, [p[0] - d[1] * o * sd, p[1] + d[0] * o * sd])) continue; jel.push([p[0] - d[1] * o * sd, p[1] + d[0] * o * sd, [d[0] * sd, d[1] * sd]]); } });
    const im = new THREE.InstancedMesh(flat(new THREE.PlaneGeometry(1.5, 1.5), 0), new THREE.MeshBasicMaterial({map: t, transparent: true, depthWrite: false}), jel.length), dm = new THREE.Object3D(); jel.forEach(([x, z, d], i) => { dm.position.set(x, JY + .03, z); dm.rotation.set(0, Math.atan2(-d[0], -d[1]), 0); dm.updateMatrix(); im.setMatrixAt(i, dm.matrix); }); scene.add(im); }
  // zebrák (csak az úttesten)
  const zg = []; FEL.zebrak.forEach(z => { const [dx, dy] = z.d; for (let t = -z.h + .55; t <= z.h - .5; t += 1.15) { const p = [z.p[0] + dx * t, z.p[1] + dy * t]; zg.push(ribbon([[p[0] - dy * 1.7, p[1] + dx * 1.7], [p[0] + dy * 1.7, p[1] - dx * 1.7]], .58, AY + .035)); } }); mergeAdd(zg, WHITE);
  // gyalogutak, sikátorok, sétány
  const koT = cobble.clone(); koT.repeat.set(.25, .25); koT.needsUpdate = true;
  layer(FEL.gyalogut, .03, M('#e3cf9f')); layer(FEL.kovezet, .04, M('#f2ece0', {map: koT})); layer(FEL.setany, .04, M('#e2cfa6', {map: koT}));
  if (T.PLAZA) { const p = T.PLAZA;
    const f1 = new THREE.Mesh(new THREE.CylinderGeometry(3.2, 3.5, .8, 24), M('#e8e2d4')); f1.position.set(p[0], .5, p[1]); const f2 = new THREE.Mesh(new THREE.CylinderGeometry(2.7, 2.7, .2, 24), M('#6ec3e8', {roughness: .2})); f2.position.set(p[0], .85, p[1]); const f3 = new THREE.Mesh(new THREE.CylinderGeometry(.35, .5, 2.4, 10), M('#e8e2d4')); f3.position.set(p[0], 1.6, p[1]); [f1, f2, f3].forEach(m => { m.castShadow = true; scene.add(m); }); }
  // buszpályaudvar: peron, tető
  G.edges.filter(e => e.allomas).forEach(e => { const l = e.fw, L0 = l.len; const P = (s0, o) => { const p = U.pointAt(l.pl, s0), t = U.tangentAt(l.pl, s0); return [p[0] - t[1] * o, p[1] + t[0] * o]; };
    const pl = []; for (let s0 = L0 * .08; s0 <= L0 * .92; s0 += 2) pl.push(P(s0, 0)); const plat = new THREE.Mesh(ribbon(pl, 6, .35, 7), JARDA2); plat.receiveShadow = true; scene.add(plat);
    const roof = new THREE.Mesh(ribbon(pl, 5.5, 4.2, 7.5), M('#8fb3cc', {side: THREE.DoubleSide, roughness: .4})); roof.castShadow = true; scene.add(roof);
    { const q = P(L0 * .5, 14), t = U.tangentAt(l.pl, L0 * .5); const hall = new THREE.Group(); box(16, 4.4, 6, M('#dfe9f1'), 0, 2.2, 0, 0, hall); box(14, 1.6, .2, M('#9cc8e6', {roughness: .2}), 0, 2.6, 3.05, 0, hall); box(17, .4, 7, M('#2f6fd1'), 0, 4.6, 0, 0, hall); const lb = label('Buszpályaudvar', '🚌'); lb.position.set(0, 9, 0); hall.add(lb); hall.position.set(q[0], 0, q[1]); hall.rotation.y = -Math.atan2(t[1], t[0]); scene.add(hall); }
    for (let s0 = L0 * .1; s0 <= L0 * .9; s0 += 9) { const q = P(s0, 9.5); const post = new THREE.Mesh(new THREE.CylinderGeometry(.15, .15, 3.9, 6), M('#7a8791')); post.position.set(q[0], 2.2, q[1]); post.castShadow = true; scene.add(post); } });
  // ---------- körforgalmak: fű, virág, pálma ----------
  const leafMat = M('#3c9a3f', {side: THREE.DoubleSide}), trunkMat = M('#8b6a43');
  function palm(x, z, h, y0) { const g = new THREE.Group(); const segs = 6; let px = 0, pz = 0; for (let i = 0; i < segs; i++) { const t = new THREE.Mesh(new THREE.CylinderGeometry(.22, .3, h / segs + .05, 7), trunkMat); px += .12; t.position.set(px, (i + .5) * h / segs, pz); t.castShadow = true; g.add(t); }
    for (let k = 0; k < 8; k++) { const lf = new THREE.Mesh(new THREE.PlaneGeometry(4.2, .9, 4, 1), leafMat); const pa = lf.geometry.getAttribute('position'); for (let i = 0; i < pa.count; i++) { const x = pa.getX(i); pa.setZ(i, -Math.pow(Math.max(0, x + 2.1) / 4.2, 2) * 1.4); } pa.needsUpdate = true; lf.geometry.translate(2.1, 0, 0); lf.rotation.x = -Math.PI / 2 + .25; const w = new THREE.Group(); w.add(lf); w.rotation.y = k * Math.PI / 4 + rnd() * .3; w.position.set(px, h, pz); lf.castShadow = true; g.add(w); }
    g.position.set(x, y0 || 0, z); g.rotation.y = rnd() * 6; scene.add(g); return g; }
  const FLOWERS = ['#e84a5f', '#f2b23a', '#ff8fb1', '#ffffff', '#b25fd6'];
  G.RB.forEach(rb => { const isl = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, .45, 48), M('#7cbf5f', {map: grassT})); isl.scale.set(rb.rx, 1, rb.ry); isl.rotation.y = -rb.rot; isl.position.set(rb.x, .35, rb.y); isl.receiveShadow = true; scene.add(isl);
    const curb = new THREE.Mesh(new THREE.TorusGeometry(1, .03, 6, 64), M('#d98a8a')); curb.scale.set(rb.rx, rb.ry, 12); curb.rotation.x = Math.PI / 2; curb.rotation.z = rb.rot; curb.position.set(rb.x, .45, rb.y); scene.add(curb);
    // virágágy körben
    const n = Math.round(rb.rx * 4); const fg = new THREE.InstancedMesh(new THREE.SphereGeometry(.45, 6, 5), M('#ffffff'), n); const dm = new THREE.Object3D(); const col = new THREE.Color();
    for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, r = .72 + rnd() * .12; const x = Math.cos(a) * rb.rx * r, y = Math.sin(a) * rb.ry * r; const c = Math.cos(rb.rot), s = Math.sin(rb.rot); dm.position.set(rb.x + x * c - y * s, .75, rb.y + x * s + y * c); dm.scale.setScalar(.8 + rnd() * .6); dm.updateMatrix(); fg.setMatrixAt(i, dm.matrix); fg.setColorAt(i, col.set(FLOWERS[Math.floor(i / 3) % FLOWERS.length])); }
    scene.add(fg); const np = rb.rx > 30 ? 6 : rb.rx > 18 ? 3 : 1; for (let i = 0; i < np; i++) { const a = i / np * Math.PI * 2 + .3, r = np > 1 ? rb.rx * .42 : 0; palm(rb.x + Math.cos(a) * r, rb.y + Math.sin(a) * r * .85, 7 + rnd() * 3, .5); } });
  const inPoly = (p, poly) => { let c = false; for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) { const a = poly[i], b = poly[j]; if ((a[1] > p[1]) !== (b[1] > p[1]) && p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0]) c = !c; } return c; };
  const OVAROS = [[215,150],[330,112],[440,118],[420,260],[345,305],[250,305],[212,232]], KOZPONT = [[400,255],[560,225],[690,250],[680,430],[620,560],[460,600],[365,520],[355,380]];
  const laneSeg = []; G.lanes.forEach(l => { for (let i = 1; i < l.pl.length; i += 1) laneSeg.push([l.pl[i - 1], l.pl[i]]); });
  const walkSeg = []; G.walk.links.forEach(k => { walkSeg.push([G.walk.nodes[k.a], G.walk.nodes[k.b], k.type]); });
  const grid = new Map(), GS = 20; const gkey = (x, z) => Math.floor(x / GS) + ',' + Math.floor(z / GS);
  function addGrid(seg, tag) { const x0 = Math.min(seg[0][0], seg[1][0]), x1 = Math.max(seg[0][0], seg[1][0]), z0 = Math.min(seg[0][1], seg[1][1]), z1 = Math.max(seg[0][1], seg[1][1]); for (let gx = Math.floor(x0 / GS); gx <= Math.floor(x1 / GS); gx++) for (let gz = Math.floor(z0 / GS); gz <= Math.floor(z1 / GS); gz++) { const k = gx + ',' + gz; if (!grid.has(k)) grid.set(k, []); grid.get(k).push([seg, tag]); } }
  laneSeg.forEach(s => addGrid(s, 'sav')); walkSeg.forEach(s => addGrid(s, s[2]));
  function segDist(p, a, b) { const ab = [b[0] - a[0], b[1] - a[1]], L2 = ab[0] * ab[0] + ab[1] * ab[1]; let t = L2 ? ((p[0] - a[0]) * ab[0] + (p[1] - a[1]) * ab[1]) / L2 : 0; t = Math.max(0, Math.min(1, t)); return Math.hypot(p[0] - a[0] - ab[0] * t, p[1] - a[1] - ab[1] * t); }
  function clear(p, rLane, rWalk) { const gx = Math.floor(p[0] / GS), gz = Math.floor(p[1] / GS); const R = Math.ceil(Math.max(rLane, rWalk) / GS); for (let dx = -R; dx <= R; dx++) for (let dz = -R; dz <= R; dz++) { const a = grid.get((gx + dx) + ',' + (gz + dz)); if (!a) continue; for (const [s, t] of a) { const d = segDist(p, s[0], s[1]); if (t === 'sav' ? d < rLane : d < rWalk) return false; } } return true; }
  const TX0 = 100, TZ0 = -60, TS = 2, TW = 2400, TH = 1900; const tilosD = (() => { const c = document.createElement('canvas'); c.width = TW; c.height = TH; const g = c.getContext('2d', {willReadFrequently: true}); g.fillStyle = '#000'; FEL.tilos.forEach(rs => { g.beginPath(); rs.forEach(r => { r.forEach((p, i) => { const x = (p[0] - TX0) * TS, y = (p[1] - TZ0) * TS; i ? g.lineTo(x, y) : g.moveTo(x, y); }); g.closePath(); }); g.fill('evenodd'); }); return g.getImageData(0, 0, TW, TH).data; })();
  const tilos = (x, z) => { const i = Math.round((x - TX0) * TS), j = Math.round((z - TZ0) * TS); return i >= 0 && j >= 0 && i < TW && j < TH && tilosD[(j * TW + i) * 4 + 3] > 100; };
  function footFree(x, z, w, d, rot) { const c = Math.cos(rot), s = Math.sin(rot); for (const u of [-.5, -.25, 0, .25, .5]) for (const v of [-.5, -.25, 0, .25, .5]) { const a = u * w, b = v * d; if (tilos(x + a * c + b * s, z - a * s + b * c)) return false; } return true; }
  const houses = []; const hgrid = new Map(); const hk = (x, z) => Math.floor(x / 16) + ',' + Math.floor(z / 16);
  function houseFree(p, r) { const gx = Math.floor(p[0] / 16), gz = Math.floor(p[1] / 16); for (let dx = -2; dx <= 2; dx++) for (let dz = -2; dz <= 2; dz++) { const a = hgrid.get((gx + dx) + ',' + (gz + dz)); if (a) for (const h of a) if (Math.hypot(h.x - p[0], h.z - p[1]) < h.r + r) return false; } return !landmarks.some(l => Math.hypot(l.p[0] - p[0], l.p[1] - p[1]) < l.r + r) && !G.RB.some(rb => Math.hypot((p[0] - rb.x) / (rb.rx + 26 + r), (p[1] - rb.y) / (rb.ry + 26 + r)) < 1) && !G.J.some(j => Math.hypot(p[0] - j.p[0], p[1] - j.p[1]) < 15 + r) && !(T.NODES.Tb && inPoly(p, [[T.NODES.b1.p[0] - 6, T.NODES.b1.p[1] - 4], [T.NODES.Tb.p[0] - 6, T.NODES.Tb.p[1] + 6], [T.NODES.Ta.p[0] + 6, T.NODES.Ta.p[1] + 6], [T.NODES.b1x.p[0] + 6, T.NODES.b1x.p[1] - 4]])) && inPoly(p, islandPts) && !inPoly(p, smoothClosed(T.BEACH, 6)) && p[0] < 1195 && p[1] > 5 && p[1] < 795; }
  const inRect = (x, z, o, g) => { const c = Math.cos(o.rot), s = Math.sin(o.rot), dx = x - o.x, dz = z - o.z; return Math.abs(dx * c - dz * s) < o.w / 2 + g && Math.abs(dx * s + dz * c) < o.d / 2 + g; };
  const rectPts = o => { const c = Math.cos(o.rot), s = Math.sin(o.rot), r = []; for (const u of [-.5, 0, .5]) for (const v of [-.5, 0, .5]) r.push([o.x + u * o.w * c + v * o.d * s, o.z - u * o.w * s + v * o.d * c]); return r; };
  const rectHit = (a, b, g) => rectPts(a).some(p => inRect(p[0], p[1], b, g)) || rectPts(b).some(p => inRect(p[0], p[1], a, g));
  function ovFree(o) { if (!footFree(o.x, o.z, o.w, o.d, o.rot) || !inPoly([o.x, o.z], islandPts) || inPoly([o.x, o.z], smoothClosed(T.BEACH, 6))) return false; if (landmarks.some(l => Math.abs(l.p[0] - o.x) < 40 && Math.abs(l.p[1] - o.z) < 40 && rectHit(o, {x: l.p[0], z: l.p[1], w: l.w, d: l.d, rot: l.rot}, 1.6))) return false;
    const gx = Math.floor(o.x / 16), gz = Math.floor(o.z / 16); for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) { const a = hgrid.get((gx + i) + ',' + (gz + j)); if (a && a.some(h => rectHit(o, h, -.12))) return false; } return true; }
  function addHouse(h) { houses.push(h); const k = hk(h.x, h.z); if (!hgrid.has(k)) hgrid.set(k, []); hgrid.get(k).push(h); }
  // ---------- épületek (tanulós és városi) ----------
  const STYLE = {
    'Vár': {w: 30, d: 26, h: 11, col: '#d8c7a3', roof: 'var'}, 'Templom': {w: 14, d: 22, h: 10, col: '#f6f3ec', roof: 'templom'}, 'Múzeum': {w: 22, d: 16, h: 9, col: '#efe6d2', roof: 'oszlop'},
    'Piac': {w: 20, d: 14, h: 5, col: '#e9d3a8', roof: 'piac'}, 'Cukrászda': {w: 9, d: 9, h: 6, col: '#ffd6e0', roof: 'eloteto', aw: '#e84a5f'}, 'Kikötő': {w: 12, d: 10, h: 6, col: '#e8eef2', roof: 'flat'},
    'Szálloda': {w: 20, d: 13, h: 11, col: '#f4efe6', roof: 'gable'}, 'Városháza': {w: 26, d: 18, h: 12, col: '#f1e2c0', roof: 'ora'}, 'Könyvtár': {w: 22, d: 16, h: 10, col: '#e6d3b3', roof: 'oszlop'},
    'Színház': {w: 24, d: 20, h: 13, col: '#e9c9a7', roof: 'kupola'}, 'Zeneiskola': {w: 16, d: 14, h: 10, col: '#d9e6f2', roof: 'gable'}, 'Műterem': {w: 14, d: 12, h: 8, col: '#f2e1f0', roof: 'ferde'},
    'Bank': {w: 16, d: 14, h: 12, col: '#e9e6df', roof: 'oszlop'}, 'Pékség': {w: 10, d: 10, h: 7, col: '#f6e2b8', roof: 'eloteto', aw: '#c98a3a'}, 'Mozi': {w: 22, d: 18, h: 10, col: '#3a3f6b', roof: 'flat'},
    'Buszpályaudvar': {w: 14, d: 10, h: 5, col: '#dfe9f1', roof: 'flat'}, 'Trafik (kártyák)': {w: 7, d: 7, h: 4, col: '#f3d36b', roof: 'eloteto', aw: '#2f6fd1'}, 'Ruhabolt': {w: 12, d: 10, h: 7, col: '#f7d9e8', roof: 'eloteto', aw: '#b25fd6'},
    'Szupermarket': {w: 28, d: 20, h: 7, col: '#f2f2ee', roof: 'flat', aw: '#e84a5f'}, 'Hipermarket': {w: 44, d: 30, h: 9, col: '#eef1f4', roof: 'flat', aw: '#2f6fd1'}, 'Stadion': {w: 70, d: 50, h: 10, col: '#e6e6e6', roof: 'stadion'},
    'Uszoda': {w: 34, d: 22, h: 7, col: '#dff1f8', roof: 'uszoda'}, 'Állatkert': {w: 40, d: 30, h: 3, col: '#c7a37a', roof: 'allatkert'}, 'Laboratórium': {w: 20, d: 14, h: 10, col: '#e6f2ec', roof: 'flat'},
    'Erőmű (szél, nap)': {w: 24, d: 16, h: 6, col: '#e2e6ea', roof: 'eromu'}, 'Asztalosműhely': {w: 14, d: 12, h: 6, col: '#c99a6b', roof: 'gable'}, 'Otthon': {w: 10, d: 10, h: 6, col: '#fff3d6', roof: 'gable'},
    'Kisbolt': {w: 9, d: 8, h: 5, col: '#e8f3d6', roof: 'eloteto', aw: '#3aa76d'}, 'Házak': {w: 9, d: 9, h: 6, col: '#f4efe6', roof: 'gable'}, 'Kórház': {w: 26, d: 18, h: 16, col: '#f4f6f8', roof: 'korhaz'},
    'Tűzoltóság': {w: 16, d: 14, h: 8, col: '#d94c3d', roof: 'flat'}, 'Rendőrség': {w: 16, d: 14, h: 9, col: '#e8eef6', roof: 'flat'}
  };
  const landmarks = []; const turbines = []; const landmarkGroups = []; const occluders = [];
  function label(text, emo) { const c = document.createElement('canvas'); c.width = 512; c.height = 128; const g = c.getContext('2d'); g.fillStyle = 'rgba(255,255,255,.95)'; const r = 40; g.beginPath(); g.roundRect(8, 16, 496, 96, r); g.fill(); g.strokeStyle = '#1f7a4d'; g.lineWidth = 6; g.stroke();
    g.font = '58px "Segoe UI Emoji","Noto Color Emoji","Apple Color Emoji",sans-serif'; g.textBaseline = 'middle'; g.fillText(emo, 34, 66); g.fillStyle = '#1d2b36'; g.font = 'bold 44px "Segoe UI",Arial,sans-serif'; g.fillText(text, 112, 68);
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; const s = new THREE.Sprite(new THREE.SpriteMaterial({map: t, depthTest: true})); s.scale.set(16, 4, 1); return s; }
  function box(w, h, d, mat, x, y, z, ry, grp) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); if (ry) m.rotation.y = ry; m.castShadow = true; m.receiveShadow = true; (grp || scene).add(m); return m; }
  function gableRoof(w, d, h, mat) { const g = new THREE.BufferGeometry(); const x = w / 2 + .4, z = d / 2 + .4; const v = [-x, 0, -z, x, 0, -z, x, 0, z, -x, 0, z, -x, h, 0, x, h, 0];
    const idx = [0, 1, 5, 0, 5, 4, 3, 4, 5, 3, 5, 2, 0, 4, 3, 1, 2, 5, 0, 3, 2, 0, 2, 1]; g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setIndex(idx); g.computeVertexNormals(); const m = new THREE.Mesh(g, mat); m.castShadow = true; return m; }
  const PLAIN = M('#f1ede4'); const TEGLA = M('#c4643f', {side: THREE.DoubleSide}), TEGLA2 = M('#b55a3a', {side: THREE.DoubleSide}), FEHER = M('#f6f3ec'), KO = M('#d8c7a3'), UVEG = M('#9cc8e6', {roughness: .2, metalness: .2}), SOTET = M('#3d4b57');
  const hill = (T.B.find(b => b[1] === 'Vár')); let hillY = 0;
  if (hill) { const m = new THREE.Mesh(new THREE.CylinderGeometry(20, 21, 3, 32), M('#cbb68d')); const vb = G.buildings.find(b => b.nev === 'Vár'); m.position.set(vb.p[0], 1.5, vb.p[1]); for (let i = 0; i < 8; i++) { const r = 23 - i * .4; const l = box(5, .375, .45, M('#e0cfa8'), vb.p[0] + Math.sin(vb.rot) * r, .19 + i * .375, vb.p[1] + Math.cos(vb.rot) * r, vb.rot); l.scale.y = 1; } m.receiveShadow = true; m.castShadow = true; scene.add(m); }
  G.buildings.forEach(b => { const st = STYLE[b.nev]; if (!st || b.nev === 'Buszpályaudvar') return; const g = new THREE.Group(); const wall = M(st.col); const H = st.h; let y0 = 0; if (b.nev === 'Vár') y0 = 3;
    if (b.nev === 'Mólóétterem' || b.nev === 'Strand' || b.nev === 'Bódék') return;
    if (st.roof === 'stadion') { const ring = new THREE.Mesh(new THREE.CylinderGeometry(1, 1.05, H, 40, 1, true), M('#e6e6e6', {side: THREE.DoubleSide})); ring.scale.set(st.w / 2, 1, st.d / 2); ring.position.y = H / 2; ring.castShadow = true; g.add(ring); const pitch = new THREE.Mesh(new THREE.CircleGeometry(1, 40), M('#4caf50')); pitch.scale.set(st.w / 2 - 6, st.d / 2 - 6, 1); pitch.rotation.x = -Math.PI / 2; pitch.position.y = .3; g.add(pitch); const lines = box(st.w - 24, .05, .4, WHITE, 0, .35, 0, 0, g); }
    else if (st.roof === 'allatkert') { for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; box(.3, 2, 6, M('#8b6a43'), Math.cos(a) * st.w / 2, 1, Math.sin(a) * st.d / 2, -a, g); } for (let i = 0; i < 6; i++) { const t = tree(0, 0, 1); t.position.set((rnd() - .5) * st.w * .7, 0, (rnd() - .5) * st.d * .7); g.add(t); } const pond = new THREE.Mesh(new THREE.CircleGeometry(6, 24), M('#6ec3e8')); pond.rotation.x = -Math.PI / 2; pond.position.set(5, .2, 4); g.add(pond); box(8, 4, 6, M('#e9d3a8'), -10, 2, -8, 0, g); }
    else if (st.roof === 'uszoda') { box(st.w, 1.2, st.d, M('#e6e6e6'), 0, .6, 0, 0, g); const w = new THREE.Mesh(new THREE.BoxGeometry(st.w - 6, .2, st.d - 6), M('#4fc3f7', {roughness: .15})); w.position.y = 1.25; g.add(w); box(st.w, 5, 4, wall, 0, 2.5, -st.d / 2 - 2, 0, g); }
    else if (st.roof === 'eromu') { box(st.w, H, st.d, wall, 0, H / 2, 0, 0, g); for (let i = 0; i < 3; i++) { const tw = new THREE.Group(); box(.8, 24, .8, WHITE, 0, 12, 0, 0, tw); const hub = new THREE.Group(); hub.position.set(0, 24, .8); for (let k = 0; k < 3; k++) { const bl = box(.6, 9, .25, WHITE, 0, 4.5, 0, 0); const arm = new THREE.Group(); arm.add(bl); arm.rotation.z = k * Math.PI * 2 / 3; hub.add(arm); } tw.add(hub); tw.position.set(-18 + i * 18, 0, -18); g.add(tw); turbines.push(hub); }
      for (let i = 0; i < 6; i++) box(5, .2, 3, M('#2a3f6a', {metalness: .4, roughness: .3}), -12 + i * 5, 1.4, 14, 0, g); }
    else {
      box(st.w, H, st.d, wall, 0, H / 2, 0, 0, g);
      // ablaksorok
      const floors = Math.max(1, Math.floor(H / 3.4)); for (let f = 0; f < floors; f++) for (let i = 0; i < Math.floor(st.w / 4); i++) { const x = -st.w / 2 + 2.5 + i * 4; if (x > st.w / 2 - 1.5) break; box(1.6, 1.6, .2, SOTET, x, 2 + f * 3.4, st.d / 2 + .05, 0, g); }
      box(2.4, 3, .2, M('#6b4a2a'), 0, 1.5, st.d / 2 + .08, 0, g);
      if (st.roof === 'gable' || st.roof === 'ferde') { const r = gableRoof(st.w, st.d, st.w * .3, TEGLA); r.position.y = H; g.add(r); }
      if (st.roof === 'templom') { const r = gableRoof(st.w, st.d, 6, TEGLA); r.position.y = H; g.add(r); const tw = box(6, 22, 6, FEHER, 0, 11, -st.d / 2 - 2, 0, g); const top = new THREE.Mesh(new THREE.ConeGeometry(4.4, 6, 4), TEGLA); top.position.set(0, 25, -st.d / 2 - 2); top.rotation.y = Math.PI / 4; top.castShadow = true; g.add(top); box(2, 2.4, .3, M('#c9a24a'), 0, 18, -st.d / 2 + 1.05, 0, g); }
      if (st.roof === 'var') { box(st.w, 1.6, st.d, KO, 0, H + .8, 0, 0, g); for (const [x, z] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { const t = new THREE.Mesh(new THREE.CylinderGeometry(3.2, 3.6, H + 7, 12), KO); t.position.set(x * st.w / 2, (H + 7) / 2, z * st.d / 2); t.castShadow = true; g.add(t); const c = new THREE.Mesh(new THREE.ConeGeometry(3.8, 4.5, 12), TEGLA2); c.position.set(x * st.w / 2, H + 9.2, z * st.d / 2); c.castShadow = true; g.add(c); }
        for (let i = 0; i < 10; i++) box(1.2, 1.2, 1.2, KO, -st.w / 2 + 2 + i * (st.w - 4) / 9, H + 2.2, st.d / 2, 0, g); const flag = box(.15, 5, .15, SOTET, 0, H + 4, 0, 0, g); box(2.6, 1.6, .08, M('#2f7a4a'), 1.4, H + 5.6, 0, 0, g); }
      if (st.roof === 'oszlop') { for (let i = 0; i < 6; i++) { const c = new THREE.Mesh(new THREE.CylinderGeometry(.6, .6, H - 1, 10), FEHER); c.position.set(-st.w / 2 + 2 + i * (st.w - 4) / 5, (H - 1) / 2, st.d / 2 + 2); c.castShadow = true; g.add(c); } box(st.w + 1, 1.2, 5, FEHER, 0, H - .4, st.d / 2, 0, g); const r = gableRoof(st.w, 4.6, 2.4, FEHER); r.position.set(0, H + .2, st.d / 2 + .5); g.add(r); }
      if (st.roof === 'kupola') { const k = new THREE.Mesh(new THREE.SphereGeometry(st.w * .32, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), M('#c9a24a', {metalness: .3, roughness: .4})); k.position.y = H; k.castShadow = true; g.add(k); }
      if (st.roof === 'ora') { const tw = box(6, 8, 6, wall, 0, H + 4, 0, 0, g); const cl = new THREE.Mesh(new THREE.CircleGeometry(1.9, 24), WHITE); cl.position.set(0, H + 5, 3.05); g.add(cl); const r = gableRoof(6, 6, 3, TEGLA); r.position.y = H + 8; g.add(r); }
      if (st.roof === 'korhaz') { box(1.6, 6, .3, M('#e53935'), 0, H - 4, st.d / 2 + .2, 0, g); box(6, 1.6, .3, M('#e53935'), 0, H - 4, st.d / 2 + .2, 0, g); }
      if (st.roof === 'piac') { for (let i = 0; i < 5; i++) { const s0 = box(3.2, .15, 3, M(['#e84a5f', '#f2b23a', '#3aa76d', '#2f6fd1', '#ff8fb1'][i]), -st.w / 2 + 2.5 + i * 3.9, 3.2, st.d / 2 + 2.5, 0, g); box(2.8, .9, 2.4, M('#c99a6b'), -st.w / 2 + 2.5 + i * 3.9, .45, st.d / 2 + 2.5, 0, g); } }
      if (st.aw) { const aw = box(st.w * .9, .2, 2.4, M(st.aw), 0, 3.4, st.d / 2 + 1.2, 0, g); aw.rotation.x = .25; }
      if (b.nev === 'Mozi') box(st.w * .7, 2.6, .3, M('#f2c94c', {emissive: '#6b4a00'}), 0, H - 1.6, st.d / 2 + .2, 0, g);
    }
    const s = label(b.nev.replace(' (szél, nap)', '').replace(' (kártyák)', ''), b.emo); s.position.set(0, (st.roof === 'templom' ? 30 : st.roof === 'var' ? H + 16 : Math.max(H, 6) + 5), 0); g.add(s);
    g.position.set(b.p[0], y0, b.p[1]); g.rotation.y = b.rot; g.userData.bnode = b.node; landmarkGroups.push(g); occluders.push(g); scene.add(g); landmarks.push({p: b.p, r: b.nev === 'Vár' ? 24 : Math.hypot(st.w, st.d) / 2 + 3, w: b.nev === 'Vár' ? 38 : st.w, d: b.nev === 'Vár' ? 38 : st.d, h: st.roof === 'templom' ? 20 : st.roof === 'var' ? 21 : st.roof === 'allatkert' ? 4 : H + (st.roof === 'gable' ? st.w * .3 : st.roof === 'kupola' ? 5 : 1), rot: b.rot});
  });
  // ---------- fák (instanced) ----------
  const treeTrunks = [], treeCrowns = [];
  function tree(x, z, k) { const g = new THREE.Group(); const t = new THREE.Mesh(new THREE.CylinderGeometry(.25 * k, .35 * k, 3 * k, 6), trunkMat); t.position.y = 1.5 * k; t.castShadow = true; g.add(t); const c = new THREE.Mesh(new THREE.IcosahedronGeometry(2.4 * k, 0), M(rnd() < .5 ? '#4f9a3e' : '#3f8a3a', {flatShading: true})); c.position.y = 4 * k; c.castShadow = true; g.add(c); g.position.set(x, 0, z); return g; }
  // ---------- házak a telkeken ----------
  // utcák mentén (mindkét oldalon), az utcafronttal szemben
  function frontage(pl, halfRoad, kindOf) { const L = U.plLen(pl); [1, -1].forEach(side => { let s = 8; while (s < L - 8) { const tp = U.pointAt(pl, s), t = U.tangentAt(pl, s), n = [-t[1] * side, t[0] * side];
        const k = kindOf([tp[0] + n[0] * (halfRoad + 10), tp[1] + n[1] * (halfRoad + 10)]); if (k === 'skip') { s += 4; continue; } const w = k === 'ovaros' ? 6 + rnd() * 2 : k === 'part' ? 7 + rnd() * 2 : k === 'lakas' ? 12 + rnd() * 6 : 9 + rnd() * 3, d = k === 'ovaros' ? 8 + rnd() * 2 : k === 'part' ? 7 + rnd() * 2 : k === 'lakas' ? 11 + rnd() * 4 : 9 + rnd() * 2;
        if (k === 'ovaros') { const rot = Math.atan2(-n[0], -n[1]); let ok = null; for (const [ww, dd] of [[w, d], [6.2, 7], [5.4, 5.6], [4.6, 4.8]]) { const q = {x: tp[0] + n[0] * (halfRoad + .3 + dd / 2), z: tp[1] + n[1] * (halfRoad + .3 + dd / 2), w: ww, d: dd, rot}; if (ovFree(q)) { ok = q; break; } }
          if (ok) { addHouse(Object.assign(ok, {h: 5 + Math.floor(rnd() * 2) * 2.6 + rnd() * .4, r: Math.hypot(ok.w, ok.d) / 2 * .62, k, flat: rnd() < .4})); s += ok.w + .1; } else s += 1.5; continue; }
        const set = k === 'csaladi' || k === 'part' ? 4.5 : .6; const c = [tp[0] + n[0] * (halfRoad + set + d / 2), tp[1] + n[1] * (halfRoad + set + d / 2)]; const r = Math.hypot(w, d) / 2 * (k === 'ovaros' ? .62 : .9);
        if (clear(c, d / 2 + 3.6, k === 'ovaros' ? d / 2 + .4 : d / 2 + 1.2) && houseFree(c, r) && footFree(c[0], c[1], w, d, Math.atan2(-n[0], -n[1]))) { const h = k === 'ovaros' ? 5 + Math.floor(rnd() * 2) * 2.6 + rnd() * .4 : k === 'part' ? 3.4 + Math.floor(rnd() * 2) * 2.4 : k === 'lakas' ? 9 + Math.floor(rnd() * 3) * 3.2 : 5 + rnd() * 1.5;
          addHouse({x: c[0], z: c[1], w, d, h, r, rot: Math.atan2(-n[0], -n[1]), k, flat: k === 'ovaros' && rnd() < .4}); s += w + (k === 'ovaros' ? .15 : k === 'lakas' ? 1.5 : k === 'part' ? 6 + rnd() * 3 : 5 + rnd() * 3); } else s += 3; } }); }
  const kindOf = p => inPoly(p, OVAROS) ? 'skip' : inPoly(p, KOZPONT) ? 'lakas' : p[0] < 345 ? 'part' : 'csaladi';
  G.walk.links.forEach(() => {});
  // ÓVÁROS: sorházak a sikátorok és a tér mentén (mint Arcos vagy Ayamonte) a sikátorok között (mint Arcos vagy Ayamonte), kövezett talaj
  { const ovPts = OVAROS; 
    (T.OLDTOWN_ALLEYS || []).concat((T.OLDTOWN_LANES || []).slice(1)).forEach(al => frontage(smoothPl(al), 2.4, () => 'ovaros'));
    // a tömbök belsejét is beépítjük (hátsó sorok), a legközelebbi sikátorhoz igazítva
    { const al = []; G.walk.links.forEach(k => { if (k.type === 'sikator') al.push([G.walk.nodes[k.a], G.walk.nodes[k.b]]); });
      const xs = ovPts.map(p => p[0]), zs = ovPts.map(p => p[1]);
      for (let x = Math.min(...xs); x < Math.max(...xs); x += 3) for (let z = Math.min(...zs); z < Math.max(...zs); z += 3) { const c = [x, z]; if (!inPoly(c, ovPts)) continue;
        let best = 1e9, dir = 0; al.forEach(a => { const d = segDist(c, a[0], a[1]); if (d < best) { best = d; dir = Math.atan2(a[1][0] - a[0][0], a[1][1] - a[0][1]); } });
        if (best < 5) continue; if (T.PLAZA && Math.hypot(c[0] - T.PLAZA[0], c[1] - T.PLAZA[1]) < T.PLAZA[2] + 3) continue;
        for (const [ww, dd] of [[8, 8], [6.5, 7], [5, 5.4]]) { const q = {x: c[0], z: c[1], w: ww, d: dd, rot: dir}; if (!ovFree(q)) continue; addHouse(Object.assign(q, {h: 4.6 + Math.floor(rnd() * 2) * 2.6, r: 3.2, k: 'ovaros', flat: rnd() < .5})); break; } } }
    if (T.PLAZA) { const P0 = T.PLAZA, ring = []; for (let k = 0; k <= 40; k++) ring.push([P0[0] + Math.cos(k / 40 * Math.PI * 2) * (P0[2] + .5), P0[1] + Math.sin(k / 40 * Math.PI * 2) * (P0[2] + .5)]); frontage(ring, 0, () => 'ovaros'); } }
  G.edges.forEach(e => { if (e.busz) return; frontage(e.full, e.kind === 'fo' ? 12.6 : 11.4, kindOf); });
  function smoothPl(pts) { const out = []; for (let i = 0; i < pts.length - 1; i++) { const a = pts[i], b = pts[i + 1], n = Math.ceil(Math.hypot(b[0] - a[0], b[1] - a[1]) / 2); for (let k = 0; k < n; k++) out.push([a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n]); } out.push(pts[pts.length - 1]); return out; }
  // házak kirajzolása példányosítva, típusonként
  function instHouses(list, wallMats, roofMat, gable) {
    if (!list.length) return; const groups = wallMats.map(() => []); list.forEach((h, i) => groups[i % wallMats.length].push(h)); const dm = new THREE.Object3D();
    groups.forEach((gl, gi) => { if (!gl.length) return; const im = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), [wallMats[gi], wallMats[gi], PLAIN, PLAIN, wallMats[gi], wallMats[gi]], gl.length); im.castShadow = im.receiveShadow = true; occluders.push(im);
      const TINT = ['#ffffff', '#fff4dc', '#fdebd3', '#f6e3e8', '#e4eef8', '#eef5e4', '#f9efc8', '#f3e6da']; const tc = new THREE.Color();
      gl.forEach((h, i) => { im.setColorAt(i, tc.set(h.k === 'ovaros' ? (i % 5 ? '#ffffff' : TINT[1 + i % 3]) : TINT[(i * 7 + Math.floor(h.x)) % TINT.length])); dm.position.set(h.x, h.h / 2, h.z); dm.rotation.set(0, h.rot, 0); dm.scale.set(h.w, h.h, h.d); dm.updateMatrix(); im.setMatrixAt(i, dm.matrix); }); scene.add(im); });
    const rg = new THREE.BufferGeometry(); if (gable) { const v = [-.55, 0, -.55, .55, 0, -.55, .55, 0, .55, -.55, 0, .55, -.55, 1, 0, .55, 1, 0]; rg.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); rg.setIndex([0, 1, 5, 0, 5, 4, 3, 4, 5, 3, 5, 2, 0, 4, 3, 1, 2, 5]); rg.computeVertexNormals(); }
    const rm = new THREE.InstancedMesh(gable ? rg : new THREE.BoxGeometry(1.02, .4, 1.02), roofMat, list.length); rm.castShadow = true;
    const RT = ['#ffffff', '#e8d0c4', '#f6dfd2', '#d9b8a8']; const rc = new THREE.Color();
    list.forEach((h, i) => { rm.setColorAt(i, rc.set(RT[(i * 3) % RT.length])); dm.position.set(h.x, h.h + (gable ? 0 : .2), h.z); dm.rotation.set(0, h.rot + (h.w > h.d && gable ? 0 : Math.PI / 2 * 0), 0); dm.scale.set(h.w, gable ? Math.min(h.w, h.d) * .28 : 1, h.d); dm.updateMatrix(); rm.setMatrixAt(i, dm.matrix); }); scene.add(rm); }
  const ov = houses.filter(h => h.k === 'ovaros'), la = houses.filter(h => h.k === 'lakas'), cs = houses.filter(h => h.k === 'csaladi'), pa2 = houses.filter(h => h.k === 'part');
  instHouses(ov.filter(h => !h.flat), [M('#ffffff', {map: TEX.ovaros}), M('#ffffff', {map: TEX.ovaros2}), M('#ffffff', {map: TEX.ovaros3})], TEGLA, true);
  instHouses(ov.filter(h => h.flat), [M('#ffffff', {map: TEX.ovaros2}), M('#ffffff', {map: TEX.ovaros})], M('#f4f1ea'), false);
  instHouses(la, [M('#ffffff', {map: TEX.lakas}), M('#ffffff', {map: TEX.lakas2})], M('#d9d4c8'), false);
  instHouses(cs, [M('#ffffff', {map: TEX.csaladi}), M('#ffffff', {map: TEX.csaladi2})], TEGLA2, true);
  instHouses(pa2, [M('#ffffff', {map: TEX.part}), M('#ffffff', {map: TEX.part2})], TEGLA, true);
  // óvárosi virágcserepek a falakon (piros muskátli)
  { const n = Math.min(400, ov.length * 2); const im = new THREE.InstancedMesh(new THREE.SphereGeometry(.35, 6, 5), M('#e53950'), n); const dm = new THREE.Object3D(); for (let i = 0; i < n; i++) { const h = ov[i % ov.length]; const side = (i % 2 ? 1 : -1) * h.w * .3; const fx = Math.sin(h.rot), fz = Math.cos(h.rot); const rx = Math.cos(h.rot), rz = -Math.sin(h.rot);
      dm.position.set(h.x + fx * (h.d / 2 + .25) + rx * side, 2.6 + (i % 3) * .1, h.z + fz * (h.d / 2 + .25) + rz * side); dm.updateMatrix(); im.setMatrixAt(i, dm.matrix); } scene.add(im); }
  // ---------- parkok, fák ----------
  const TREES = [], NULLA = new THREE.Matrix4().makeScale(0, 0, 0);
  const trees = []; for (let x = 160; x < 1190; x += 11) for (let z = 20; z < 790; z += 11) { const p = [x + (rnd() - .5) * 8, z + (rnd() - .5) * 8]; if (!inPoly(p, islandPts) || inPoly(p, smoothClosed(T.BEACH, 6)) || inPoly(p, OVAROS)) continue; if (!clear(p, 9, 3) || tilos(p[0], p[1]) || tilos(p[0] + 1.5, p[1]) || tilos(p[0] - 1.5, p[1])) continue; if (!houseFree(p, 3)) continue; if (G.RB.some(rb => Math.hypot((p[0] - rb.x) / (rb.rx + 26), (p[1] - rb.y) / (rb.ry + 26)) < 1)) continue; if (G.J.some(j => Math.hypot(p[0] - j.p[0], p[1] - j.p[1]) < 16)) continue; if (rnd() < .42) trees.push(p); }
  // part menti pálmasor a sétány mellett
  const palms = []; G.walk.links.forEach(k => { if (k.type !== 'setany' || rnd() > .35) return; const a = G.walk.nodes[k.a]; palms.push([a[0] + 4, a[1]]); });
  { const N = trees.length; const tr = new THREE.InstancedMesh(new THREE.CylinderGeometry(.25, .35, 3, 6), trunkMat, N), cr = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(2.4, 0), M('#ffffff', {flatShading: true}), N); tr.castShadow = cr.castShadow = true; const dm = new THREE.Object3D(), col = new THREE.Color();
    trees.forEach((p, i) => { const k = .8 + rnd() * .6; dm.position.set(p[0], 1.5 * k, p[1]); dm.scale.setScalar(k); dm.rotation.set(0, rnd() * 6, 0); dm.updateMatrix(); tr.setMatrixAt(i, dm.matrix); dm.position.y = 4 * k; dm.scale.set(k * (.9 + rnd() * .3), k * (.8 + rnd() * .4), k * (.9 + rnd() * .3)); dm.updateMatrix(); cr.setMatrixAt(i, dm.matrix); cr.setColorAt(i, col.set(['#4f9a3e', '#3f8a3a', '#5aa548', '#6aa84f'][i % 4])); const a = new THREE.Matrix4(), b = new THREE.Matrix4(); tr.getMatrixAt(i, a); cr.getMatrixAt(i, b); TREES.push({x: p[0], z: p[1], r: 3, show: on => { tr.setMatrixAt(i, on ? a : NULLA); cr.setMatrixAt(i, on ? b : NULLA); tr.instanceMatrix.needsUpdate = cr.instanceMatrix.needsUpdate = true; }}); }); scene.add(tr, cr); }
  const zebraMid = G.zebras.map(z => [(z[0][0] + z[1][0]) / 2, (z[0][1] + z[1][1]) / 2]);
  G.edges.forEach(e => { if (e.kind !== 'fo' || e.busz) return; const L = U.plLen(e.pl); for (let s0 = 14; s0 < L - 14; s0 += 17) { const p = U.pointAt(e.pl, s0), t = U.tangentAt(e.pl, s0); for (const side of [1, -1]) { const q = [p[0] - t[1] * 11.8 * side, p[1] + t[0] * 11.8 * side];
      if (zebraMid.some(z => Math.hypot(z[0] - q[0], z[1] - q[1]) < 13)) continue; if (G.J.some(j => Math.hypot(j.p[0] - q[0], j.p[1] - q[1]) < 18)) continue; if (landmarks.some(l => Math.hypot(l.p[0] - q[0], l.p[1] - q[1]) < l.r - 3)) continue; palms.push(q); } } });
  { const n = palms.length, K = 8; const trunk = new THREE.InstancedMesh(new THREE.CylinderGeometry(.2, .32, 1, 7), trunkMat, n); trunk.castShadow = true;
    const lg = new THREE.PlaneGeometry(4.2, .9, 4, 1); { const pa = lg.getAttribute('position'); for (let i = 0; i < pa.count; i++) { const x = pa.getX(i); pa.setZ(i, -Math.pow(Math.max(0, x + 2.1) / 4.2, 2) * 1.4); } lg.translate(2.1, 0, 0); lg.rotateX(-Math.PI / 2 + .25); lg.computeVertexNormals(); }
    const leaves = new THREE.InstancedMesh(lg, leafMat, n * K); leaves.castShadow = true; const dm = new THREE.Object3D();
    palms.forEach((p, i) => { const h = 6 + rnd() * 3; dm.position.set(p[0], h / 2, p[1]); dm.rotation.set(0, 0, 0); dm.scale.set(1, h, 1); dm.updateMatrix(); trunk.setMatrixAt(i, dm.matrix); const r0 = rnd() * 6;
      for (let k = 0; k < K; k++) { dm.position.set(p[0], h, p[1]); dm.rotation.set(0, r0 + k * Math.PI * 2 / K, 0); dm.scale.set(1, 1, 1); dm.updateMatrix(); leaves.setMatrixAt(i * K + k, dm.matrix); } const ms = []; for (let k = 0; k < K; k++) { const m = new THREE.Matrix4(); leaves.getMatrixAt(i * K + k, m); ms.push(m); } const tm = new THREE.Matrix4(); trunk.getMatrixAt(i, tm); TREES.push({x: p[0], z: p[1], r: 2.6, show: on => { trunk.setMatrixAt(i, on ? tm : NULLA); ms.forEach((m, k) => leaves.setMatrixAt(i * K + k, on ? m : NULLA)); trunk.instanceMatrix.needsUpdate = leaves.instanceMatrix.needsUpdate = true; }}); });
    scene.add(trunk, leaves); }
  const MOLOK = [];
  // mólók, strand
  G.buildings.forEach(b => { if (b.nev === 'Mólóétterem') { let sx = b.p[0]; while (sx < b.p[0] + 200 && !inPoly0([sx, b.p[1]], BIG)) sx += 1; const pl = sx - b.p[0] + 6; MOLOK.push([b.p[0] - 6, b.p[0] + pl, b.p[1]]); const pier = box(pl, .6, 5, M('#a07a4f'), b.p[0] + pl / 2, .4, b.p[1]); const r = box(12, 4, 9, M('#f6f3ec'), b.p[0] - 4, 2.6, b.p[1]); const rf = box(13, .4, 10, M('#2f6fd1'), b.p[0] - 4, 4.8, b.p[1]); const s = label('Mólóétterem', '🍽️'); s.position.set(b.p[0] - 4, 10, b.p[1]); scene.add(s); }
    if (b.nev === 'Strand') { for (let i = 0; i < 10; i++) { const x = b.p[0] - 12 + rnd() * 20, z = b.p[1] - 30 + rnd() * 60; const pole = new THREE.Mesh(new THREE.CylinderGeometry(.08, .08, 2.6, 5), WHITE); pole.position.set(x, 1.3, z); scene.add(pole); const um = new THREE.Mesh(new THREE.ConeGeometry(1.6, .7, 8), M(['#e84a5f', '#f2b23a', '#2f6fd1', '#3aa76d'][i % 4])); um.position.set(x, 2.7, z); um.castShadow = true; scene.add(um); box(1.8, .1, .8, M('#ffffff'), x + 1.2, .2, z + .5); } }
    if (b.nev === 'Bódék') { for (let i = 0; i < 5; i++) { const z = b.p[1] - 12 + i * 6; box(4, 2.6, 3.4, M('#f6f3ec'), b.p[0], 1.3, z); const a = box(4.4, .2, 3.8, M(['#e84a5f', '#f2b23a', '#2f6fd1', '#3aa76d', '#b25fd6'][i]), b.p[0], 2.8, z); } } });
  // ---------- járművek, gyalogosok ----------
  const vehObjs = F.vehicles.map(v => { const g = new THREE.Group(); if (v.kind === 'busz') { box(v.len, 2.6, v.w, M('#f7f7f4'), 0, 1.7, 0, 0, g); box(v.len - .3, .5, v.w + .02, M(v.col), 0, 1.1, 0, 0, g); box(v.len - 1.6, .9, v.w + .04, UVEG, -.3, 2.2, 0, 0, g); box(.1, 1.4, v.w - .3, UVEG, v.len / 2 + .02, 2, 0, 0, g); }
      else { box(v.len, .8, v.w, M(v.col, {roughness: .45, metalness: .2}), 0, .75, 0, 0, g); box(v.len * .52, .62, v.w * .88, UVEG, -v.len * .06, 1.45, 0, 0, g); }
      for (const [x, z] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) { const wl = new THREE.Mesh(new THREE.CylinderGeometry(.36, .36, .3, 10), SOTET); wl.rotation.x = Math.PI / 2; wl.position.set(x * v.len * .32, .38, z * v.w / 2); g.add(wl); }
      scene.add(g); return g; });
  { const ps = G.bays.filter(b => b.allo), n = ps.length, bx = (w, h, d) => new THREE.BoxGeometry(w, h, d); const kar = new THREE.InstancedMesh(bx(4.4, .8, 1.9), M('#ffffff', {roughness: .45, metalness: .2}), n), kab = new THREE.InstancedMesh(bx(2.3, .62, 1.67), UVEG, n), kg = new THREE.CylinderGeometry(.36, .36, .3, 10); kg.rotateX(Math.PI / 2); const ker = new THREE.InstancedMesh(kg, SOTET, n * 4), dm = new THREE.Object3D(), col = new THREE.Color(); kar.castShadow = kab.castShadow = true;
    ps.forEach((b, i) => { const l = G.lanes[b.lane], p = U.pointAt(l.pl, b.s), t = U.tangentAt(l.pl, b.s), x = p[0] - t[1] * b.lat, z = p[1] + t[0] * b.lat, a = -Math.atan2(t[1], t[0]); const put = (im, k, lx, y, lz) => { dm.position.set(x + lx * t[0] - lz * t[1], AY + y, z + lx * t[1] + lz * t[0]); dm.rotation.set(0, a, 0); dm.updateMatrix(); im.setMatrixAt(k, dm.matrix); };
      put(kar, i, 0, .75, 0); put(kab, i, -.26, 1.45, 0); [[1.4, .95], [1.4, -.95], [-1.4, .95], [-1.4, -.95]].forEach((w, k) => put(ker, i * 4 + k, w[0], .38, w[1])); kar.setColorAt(i, col.set(['#f4f4f2', '#c9ccd1', '#3b424a', '#a8342b', '#2f5fa8', '#d9d9d4', '#5b6b3f', '#8a8f96'][(i * 5 + 3) % 8])); }); scene.add(kar, kab, ker); }
  const pedBody = new THREE.InstancedMesh(new THREE.CylinderGeometry(.24, .3, 1.1, 8), M('#ffffff'), F.peds.length), pedHead = new THREE.InstancedMesh(new THREE.SphereGeometry(.2, 8, 6), M('#f2c9a0'), F.peds.length); pedBody.castShadow = true; scene.add(pedBody, pedHead);
  { const col = new THREE.Color(); F.peds.forEach((p, i) => pedBody.setColorAt(i, col.set(p.col))); }
  const dmP = new THREE.Object3D();
  const fig = new THREE.Group(); { const skin = M('#f2c9a0'), shirt = M('#e84a5f'), pants = M('#2f4f8a'), shoe = M('#333b44'), hair = M('#5a3a22'), bag = M('#f2b23a');
    const legL = new THREE.Group(), legR = new THREE.Group(); [legL, legR].forEach((lg, i) => { const l = new THREE.Mesh(new THREE.CapsuleGeometry(.13, .55, 4, 8), pants); l.position.y = -.38; lg.add(l); const sh = new THREE.Mesh(new THREE.BoxGeometry(.22, .14, .34), shoe); sh.position.set(0, -.78, .06); lg.add(sh); lg.position.set(i ? .15 : -.15, .86, 0); fig.add(lg); });
    const body = new THREE.Mesh(new THREE.CapsuleGeometry(.3, .45, 4, 12), shirt); body.position.y = 1.28; fig.add(body);
    const armL = new THREE.Group(), armR = new THREE.Group(); [armL, armR].forEach((ar, i) => { const a = new THREE.Mesh(new THREE.CapsuleGeometry(.09, .5, 4, 8), shirt); a.position.y = -.3; ar.add(a); const h = new THREE.Mesh(new THREE.SphereGeometry(.1, 8, 6), skin); h.position.y = -.62; ar.add(h); ar.position.set(i ? .4 : -.4, 1.58, 0); fig.add(ar); });
    const head = new THREE.Mesh(new THREE.SphereGeometry(.34, 18, 14), skin); head.position.y = 2.02; fig.add(head);
    const hr = new THREE.Mesh(new THREE.SphereGeometry(.36, 18, 10, 0, Math.PI * 2, 0, Math.PI / 1.9), hair); hr.position.set(0, 2.06, -.03); fig.add(hr);
    for (const x of [-.12, .12]) { const e = new THREE.Mesh(new THREE.SphereGeometry(.045, 8, 6), M('#1d2b36')); e.position.set(x, 2.05, .31); fig.add(e); }
    const bp = new THREE.Mesh(new THREE.BoxGeometry(.5, .55, .22), bag); bp.position.set(0, 1.32, -.36); fig.add(bp);
    const blob = new THREE.Mesh(new THREE.CircleGeometry(.45, 20), new THREE.MeshBasicMaterial({color: '#000000', transparent: true, opacity: .28, depthWrite: false})); blob.rotation.x = -Math.PI / 2; blob.position.y = .02; fig.add(blob);
    fig.traverse(o => { if (o.isMesh) o.castShadow = false; }); fig.userData = {legL, legR, armL, armR}; scene.add(fig); }
  const marker = new THREE.Mesh(new THREE.RingGeometry(.9, 1.3, 32), new THREE.MeshBasicMaterial({color: '#f2b23a', transparent: true, opacity: .9, depthWrite: false})); marker.rotation.x = -Math.PI / 2; marker.visible = false; scene.add(marker);
  let walkT = 0, figYaw = 0, figY = JY; const figP = (player.pos || player.p).slice();
  function updatePlayer(dt) { // sima követés: a kanyart lekerekíti, sosem ugrik
    const PP = player.pos || player.p, k = 1 - Math.exp(-dt * 16), ox = figP[0], oz = figP[1]; if (Math.hypot(PP[0] - ox, PP[1] - oz) > 12) { figP[0] = PP[0]; figP[1] = PP[1]; } else { figP[0] += (PP[0] - ox) * k; figP[1] += (PP[1] - oz) * k; }
    figY += (talajY(player) - figY) * Math.min(1, dt * 10); fig.position.set(figP[0], figY, figP[1]);
    const mx = figP[0] - ox, mz = figP[1] - oz; if (Math.hypot(mx, mz) > dt * .8) { const ty = Math.atan2(mx, mz); let d = ty - figYaw; d = Math.atan2(Math.sin(d), Math.cos(d)); figYaw += d * Math.min(1, dt * 7); }
    fig.rotation.y = figYaw; walkT += player.moving ? dt * 9 : 0; const sw = player.moving ? Math.sin(walkT) * .6 : 0, u = fig.userData; u.legL.rotation.x = sw; u.legR.rotation.x = -sw; u.armL.rotation.x = -sw * .8; u.armR.rotation.x = sw * .8;
    if (marker.visible && !player.path && player.pending == null) marker.visible = false; }
  const talajY = p => p.typ !== 'jarda' && p.typ !== 'zebra' && MOLOK.some(m => p.p[0] > m[0] && p.p[0] < m[1] && Math.abs(p.p[1] - m[2]) < 2.6) ? .72 : p.typ === 'zebra' && p.zeb && p.t > .17 && p.t < .83 ? AY : p.typ === 'zebra' || p.typ === 'jarda' || !p.typ ? JY : .05;
  function updateDyn() {
    F.vehicles.forEach((v, i) => { const g = vehObjs[i]; if (!v.p) { g.visible = false; return; } g.visible = true; const d = v.dir || [1, 0], c = v.c || v.p; g.position.set(c[0], AY, c[1]); g.rotation.y = -Math.atan2(d[1], d[0]); });
    F.peds.forEach((p, i) => { const vis = p.vis && !p.player && !!p.pos, q = p.pos || p.p; p.py = p.py === undefined ? JY : p.py + (talajY(p) - p.py) * .15; const py = p.py; dmP.position.set(q[0], vis ? .55 + py : -50, q[1]); dmP.scale.setScalar(1); dmP.updateMatrix(); pedBody.setMatrixAt(i, dmP.matrix); dmP.position.y = vis ? 1.3 + py : -50; dmP.updateMatrix(); pedHead.setMatrixAt(i, dmP.matrix); });
    pedBody.instanceMatrix.needsUpdate = pedHead.instanceMatrix.needsUpdate = true; turbines.forEach(h => h.rotation.z += .02); }
  // ---------- kamera (forgatás, nagyítás, mozgatás; nézetek) ----------
  const cam = {tx: 520, tz: 300, dist: 260, yaw: -.6, pitch: .62}; const MAXD = 40000;
  const VIEWS = {sziget: {tx: 13500, tz: -4800, dist: 26000, yaw: -1.9, pitch: .78}, varos: {tx: 600, tz: 420, dist: 720, yaw: -.35, pitch: .78}, foter: {tx: 345, tz: 222, dist: 60, yaw: .6, pitch: .4}, kor: {tx: 480, tz: 385, dist: 120, yaw: -.7, pitch: .42}, ovaros: {tx: 330, tz: 215, dist: 150, yaw: .9, pitch: .5},
    allomas: {tx: 570, tz: 385, dist: 70, yaw: -.3, pitch: .45}, part: {tx: 215, tz: 430, dist: 120, yaw: 1.9, pitch: .3}, lako: {tx: 900, tz: 560, dist: 140, yaw: -.9, pitch: .45}};
  let goal = null, follow = true; window.setView = k => { if (follow) Object.assign(cam, {dist: Math.max(cam.dist, 30)}); follow = false; goal = Object.assign({}, VIEWS[k]); };
  // SÉTA-KAMERA (a régi városé): drón a gyerek mögött, vele együtt fordul; ha ház kerülne közé, oldalra fordul vagy a tető fölé emelkedik. Szemnézet: a gyerek szemével.
  const wc = {yaw: 0, off: 0, pitch: .42, base: .42, dist: 13, want: 13, hold: 0, view: 'dron', look: 0}; const wPos = new THREE.Vector3(), wLook = new THREE.Vector3(); let wFresh = true;
  window.walkMode = () => { if (!follow) wFresh = true; follow = true; goal = null; };
  window.setEye = on => { wc.view = on === undefined ? (wc.view === 'szem' ? 'dron' : 'szem') : on ? 'szem' : 'dron'; wc.look = 0; window.walkMode(); wFresh = true; return wc.view === 'szem'; };
  const blk = new Map(); { const add = o => { const R = Math.ceil((Math.hypot(o.w, o.d) / 2) / 16); const gx = Math.floor(o.x / 16), gz = Math.floor(o.z / 16); for (let i = -R; i <= R; i++) for (let j = -R; j <= R; j++) { const k = (gx + i) + ',' + (gz + j); if (!blk.has(k)) blk.set(k, []); blk.get(k).push(o); } o.c = Math.cos(o.rot); o.s = Math.sin(o.rot); };
    houses.forEach(h => add({x: h.x, z: h.z, w: h.w + 1, d: h.d + 1, h: h.h + (h.flat || h.k === 'lakas' ? .5 : Math.min(h.w, h.d) * .28), rot: h.rot})); landmarks.forEach(l => add({x: l.p[0], z: l.p[1], w: l.w + 1.5, d: l.d + 1.5, h: l.h, rot: l.rot})); }
  function topAt(x, z) { const a = blk.get(Math.floor(x / 16) + ',' + Math.floor(z / 16)); let m = 0; if (a) for (const o of a) { const dx = x - o.x, dz = z - o.z; if (Math.abs(dx * o.c - dz * o.s) < o.w / 2 && Math.abs(dx * o.s + dz * o.c) < o.d / 2) m = Math.max(m, o.h); } return m; }
  // mekkora emelkedés kell ebben az irányban, hogy a ház teteje fölött ellássunk a gyerekig
  function needPitch(x, z, a, D) { let m = 0; const sx = Math.sin(a), sz = Math.cos(a); for (let r = .8; r < D; r += .7) { const h = topAt(x + sx * r, z + sz * r); if (h > 1.4) m = Math.max(m, Math.atan2(h + .7 - 1.6, r)); } return m; }
  const OFFS = [0, .3, -.3, .6, -.6, .9, -.9, 1.25, -1.25, 1.6, -1.6, 2, -2, 2.5, -2.5];
  const wrapA = a => Math.atan2(Math.sin(a), Math.cos(a));
  function walkCam(dt) { const x = figP[0], z = figP[1], fx = Math.sin(figYaw), fz = Math.cos(figYaw), snap = wFresh; wFresh = false; if (snap) { wc.yaw = figYaw + Math.PI; wc.off = 0; dt = 1; }
    wc.hold = Math.max(0, wc.hold - dt); wc.dist += (wc.want - wc.dist) * Math.min(1, dt * 4);
    fig.visible = wc.view !== 'szem';
    if (wc.view === 'szem') { if (!wc.hold) wc.look *= Math.exp(-dt * 1.5); const a = figYaw + wc.look, k = snap ? 1 : Math.min(1, dt * 9); wPos.set(x + fx * .2, figY + 1.95, z + fz * .2); camera.position.copy(wPos); const tl = new THREE.Vector3(x + Math.sin(a) * 12, figY + 1.75, z + Math.cos(a) * 12); if (snap) wLook.copy(tl); else wLook.lerp(tl, k); camera.lookAt(wLook); return; }
    if (player.moving && !wc.hold) wc.yaw += Math.max(-dt * 1.4, Math.min(dt * 1.4, wrapA(figYaw + Math.PI - wc.yaw) * Math.min(1, dt * 1.8)));
    // a legjobb szabad irány: kevés elfordulás ÉS kevés emelkedés
    const D = wc.dist, ax = x + fx * 1.6, az = z + fz * 1.6; let bo = 0, bc = 1e9; for (const o of OFFS) { if (wc.hold && o) continue; const a = wc.yaw + o; const np = Math.max(needPitch(x, z, a, D), player.moving ? needPitch(ax, az, a, D) : 0); const c = Math.abs(o) * .55 + Math.max(0, np - wc.base) * 1.6 + Math.abs(o - wc.off) * .25; if (c < bc) { bc = c; bo = o; } }
    { const v = (bo - wc.off) * (snap ? 1 : Math.min(1, dt * 1.6)); wc.off += snap ? v : Math.max(-dt * 1.1, Math.min(dt * 1.1, v)); } const a = wc.yaw + wc.off;
    const np = Math.min(1.35, Math.max(wc.base, needPitch(x, z, a, D), player.moving ? needPitch(ax, az, a, D) : 0)); { const v = (np - wc.pitch) * (snap ? 1 : Math.min(1, dt * (np > wc.pitch ? 5 : 1.2))); wc.pitch += snap ? v : Math.max(-dt * .5, Math.min(dt * 1.6, v)); }
    const cp = Math.cos(wc.pitch); camera.position.set(x + Math.sin(a) * cp * D, 1.6 + Math.sin(wc.pitch) * D, z + Math.cos(a) * cp * D); const ld = 2 * cp; camera.lookAt(x - Math.sin(a) * ld, 1.5, z - Math.cos(a) * ld);
    cam.tx = x; cam.tz = z; cam.yaw = a; cam.pitch = wc.pitch; cam.dist = D; hideTrees(x, z); }
  let hidden = []; function hideTrees(x, z) { const cx = camera.position.x, cz = camera.position.z, vx = x - cx, vz = z - cz, L2 = vx * vx + vz * vz || 1; const now = []; TREES.forEach((t, i) => { if (Math.abs(t.x - x) > 60 || Math.abs(t.z - z) > 60) return; const k = ((t.x - cx) * vx + (t.z - cz) * vz) / L2; if (k > -.15 && k < .95 && Math.hypot(cx + vx * k - t.x, cz + vz * k - t.z) < t.r) now.push(i); });
    hidden.forEach(i => { if (!now.includes(i)) TREES[i].show(true); }); now.forEach(i => { if (!hidden.includes(i)) TREES[i].show(false); }); hidden = now; }
  const ray = new THREE.Raycaster(), ndc = new THREE.Vector2(), ground = new THREE.Plane(new THREE.Vector3(0, 1, 0), 0);
  const bigComp = G.walk.comp ? G.walk.comp[homeB.node] : null;
  function tapAt(cx, cy) { const r = cv.getBoundingClientRect(); ndc.set(((cx - r.left) / r.width) * 2 - 1, -((cy - r.top) / r.height) * 2 + 1); ray.setFromCamera(ndc, camera);
    const hitB = ray.intersectObjects(landmarkGroups, true)[0]; let target = null;
    if (hitB) { let o = hitB.object; while (o && !o.userData.bnode && o.parent) o = o.parent; if (o && o.userData.bnode !== undefined) target = o.userData.bnode; }
    if (target === null) { const pt = new THREE.Vector3(); if (!ray.ray.intersectPlane(ground, pt)) return; let best = null, bd = 1e9; G.walk.nodes.forEach((q, i) => { if (bigComp !== null && G.walk.comp[i] !== bigComp) return; const d = (q[0] - pt.x) ** 2 + (q[1] - pt.z) ** 2; if (d < bd) { bd = d; best = i; } }); if (bd > 45 * 45) return; target = best; }
    F.goTo(player, target); const q = G.walk.nodes[target]; marker.position.set(q[0], .25, q[1]); marker.visible = true; if (!follow) window.walkMode(); }
  function applyCam(dt) { if (follow) walkCam(dt === undefined ? 0 : dt); else { fig.visible = true; if (hidden.length) { hidden.forEach(i => TREES[i].show(true)); hidden = []; }
      const cp = Math.cos(cam.pitch); camera.position.set(cam.tx + Math.sin(cam.yaw) * cp * cam.dist, Math.sin(cam.pitch) * cam.dist + 2, cam.tz + Math.cos(cam.yaw) * cp * cam.dist); camera.lookAt(cam.tx, 0, cam.tz); }
    const nd = follow ? .4 : Math.max(1.5, cam.dist * .01); if (Math.abs(camera.near - nd) > nd * .3) { camera.near = nd; camera.updateProjectionMatrix(); }
    scene.fog.near = Math.max(600, cam.dist * .9); scene.fog.far = Math.max(3000, cam.dist * 3 + 2000); }
  let drag = null, downAt = null; cv.addEventListener('pointerdown', e => { downAt = {x: e.clientX, y: e.clientY, t: e.timeStamp}; drag = {x: e.clientX, y: e.clientY, b: e.button, c: Object.assign({}, cam), w: Object.assign({}, wc)}; goal = null; });
  addEventListener('pointerup', e => { if (downAt && e.button === 0 && Math.hypot(e.clientX - downAt.x, e.clientY - downAt.y) < 7 && e.timeStamp - downAt.t < 500 && !pinch) tapAt(e.clientX, e.clientY); downAt = null; drag = null; });
  addEventListener('pointermove', e => { if (!drag) return; const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
    if (follow) { if (Math.hypot(dx, dy) < 7) return; wc.hold = 4; if (wc.view === 'szem') wc.look = Math.max(-2.6, Math.min(2.6, drag.w.look - dx * .005)); else { wc.yaw = drag.w.yaw + drag.w.off - wc.off - dx * .006; wc.base = Math.max(.15, Math.min(1.2, drag.w.base + dy * .004)); } return; }
    if (drag.b === 2 || e.shiftKey) { const s = cam.dist / 600; cam.tx = drag.c.tx - (Math.cos(cam.yaw) * dx - Math.sin(cam.yaw) * dy) * s * 1.6; cam.tz = drag.c.tz - (-Math.sin(cam.yaw) * dx - Math.cos(cam.yaw) * dy) * s * 1.6; }
    else { cam.yaw = drag.c.yaw - dx * .006; cam.pitch = Math.max(.12, Math.min(1.45, drag.c.pitch + dy * .004)); } });
  cv.addEventListener('contextmenu', e => e.preventDefault());
  cv.addEventListener('wheel', e => { e.preventDefault(); if (follow) { wc.want = Math.max(6, Math.min(40, wc.want * (e.deltaY > 0 ? 1.12 : 1 / 1.12))); return; } cam.dist = Math.max(18, Math.min(MAXD, cam.dist * (e.deltaY > 0 ? 1.12 : 1 / 1.12))); goal = null; }, {passive: false});
  // érintés: két ujj = nagyítás
  let pinch = null; cv.addEventListener('touchstart', e => { if (e.touches.length === 2) pinch = {d: Math.hypot(e.touches[0].clientX - e.touches[1].clientX, e.touches[0].clientY - e.touches[1].clientY), dist: follow ? wc.want : cam.dist}; }, {passive: true});
  cv.addEventListener('touchmove', e => { if (pinch && e.touches.length === 2) { const d = Math.hypot(e.touches[0].clientX - e.touches[1].clientX, e.touches[0].clientY - e.touches[1].clientY); if (follow) wc.want = Math.max(6, Math.min(40, pinch.dist * pinch.d / d)); else cam.dist = Math.max(18, Math.min(MAXD, pinch.dist * pinch.d / d)); drag = null; } }, {passive: true});
  cv.addEventListener('touchend', () => pinch = null);
  Object.assign(cam, {tx: player.p[0], tz: player.p[1], dist: 34, yaw: -.6, pitch: .5});
  let speed = 1; window.setSpeed = s => speed = s;
  let last = performance.now();
  function frame(now) { const dt = Math.min(.1, (now - last) / 1000); last = now; for (let i = 0; i < speed; i++) F.step(dt);
    if (goal) { for (const k of ['tx', 'tz', 'dist', 'yaw', 'pitch']) cam[k] += (goal[k] - cam[k]) * .06; if (Math.abs(goal.dist - cam.dist) < .5) goal = null; }
    updateDyn(); updatePlayer(dt); applyCam(dt); renderer.render(scene, camera); requestAnimationFrame(frame); }
  // rögzített képkockákhoz (videó)
  window.SHOT = (v, steps) => { for (let i = 0; i < steps; i++) { F.step(1 / 30); updatePlayer(1 / 30); if (v.follow) applyCam(1 / 30); } if (v.follow) { if (!follow) window.walkMode(); wc.view = v.eye ? 'szem' : 'dron'; } else { follow = false; Object.assign(cam, v); } updateDyn(); updatePlayer(0); applyCam(); renderer.render(scene, camera); return cv.toDataURL('image/jpeg', .9); };
  window.WARM = n => { for (let i = 0; i < n; i++) F.step(.1); };
  window.LEP = dt => { F.step(dt); updatePlayer(dt); applyCam(dt); const h = [figP[0], figP[1]], c = camera.position; let fed = 0; const n = 30; for (let i = 1; i < n; i++) { const t = i / n, x = h[0] + (c.x - h[0]) * t, z = h[1] + (c.z - h[1]) * t, y = 1.7 + (c.y - 1.7) * t; if (topAt(x, z) > y + .2) fed = 1; } return [h[0], h[1], c.x, c.y, c.z, fed, player.moving ? 1 : 0, player.path || player.pending !== null ? 1 : 0, figYaw]; };
  window.GOTO = name => { const b = G.buildings.find(b => b.nev === name); if (b) F.goTo(player, b.node); };
  window.INFO = () => ({houses: houses.length, ovaros: ov.length, lakas: la.length, csaladi: cs.length, trees: trees.length, col: F.stats.collisions.length});
  document.getElementById('load') && (document.getElementById('load').style.display = 'none');
  window.READY = true;
  if (!window.FIX) requestAnimationFrame(frame);
})();
