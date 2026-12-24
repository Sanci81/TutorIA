import json, re
p = '/tmp/sz/web/uj/ember.js'; s = open(p).read(); J = json.load(open('/tmp/sz2/mocap/jaras.json'))
def cs(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
i = s.index('  // az emberi járás és kocogás ízületi szögei'); j = s.index('  const nrm = a =>')
s = s[:i] + '''  // VALÓDI JÁRÁS ÉS KOCOGÁS: hat ember lépései, mozgásérzékelős felvételből (mocap.cs.cmu.edu, szabadon felhasználható; NSF EIA-0196217).
  // Minden sor egy ízület szöge egy lépésciklus alatt: átlag, majd hat felhang (cos, sin), tized fokban. Bal sarokérésnél indul.
  const SOR = 'mx my mz tx ty tz fx fy fz cB cJ aB aJ tB tJ lB lJ eB eJ kB kJ oB oJ'.split(' '), JARAT = ''' + json.dumps(J, separators=(',', ':')).replace('"', "'") + ''';
  const jarat = (v, t) => { const L = JARAT[v], o = {}; SOR.forEach((n, i) => { const k = i * 13; let x = L[k]; for (let h = 1; h < 7; h++) x += L[k + h * 2 - 1] * Math.cos(TAU * h * t) + L[k + h * 2] * Math.sin(TAU * h * t); o[n] = x / 10 * FOK; }); return o; };
  // ki melyik felvétel szerint megy: testalkatonként három változat, hogy a járókelők ne egyszerre, egyformán lépjenek
  const JARO = {ferfi: ['a', 'b', 'e'], no: ['d', 'f', 'a'], fiu: ['c', 'b', 'e'], lany: ['c', 'd', 'f']}, FUTO = {ferfi: 'r', no: 'w', fiu: 'r', lany: 'w'};
''' + s[j:]
a = s.index("    const lab = (o, tt, A, szet) =>"); b = s.index("    // egyenes tartás: a vállak hátul")
s = s[:a] + '''    const jaras = (v, fut) => { const g = jarat(v || JARO[T.nev][0], t); p.medence = [g.mx, g.my, g.mz]; p.derek = [g.tx * .5 - .02, g.ty * .5, g.tz * .5]; p.mellkas = [g.tx * .5 - .005, g.ty * .5, g.tz * .5]; p.nyak = [g.fx * .5 + .01, g.fy * .5, g.fz * .5]; p.fej = [g.fx * .5 - .035, g.fy * .5, g.fz * .5]; p.copf = [-.10 + (fut ? .22 : .10) * Math.cos(TAU * t * 2 + .9), 0, -(fut ? .22 : .16) * Math.sin(TAU * t - .7)]; S.tol = (fut ? .006 : .014) * s; tart(-g.ty * .6);
      // a láb: csípő, térd, és a talp a földhöz képest (nem a lábszárhoz), így érkezéskor sarokra ér, aztán lesimul, végül elgördül
      for (const o of ['B', 'J']) { const q = o === 'B' ? 1 : -1, cs = g['c' + o], te = g['t' + o], ab = g['a' + o], ta = g['l' + o], f = (((o === 'B' ? t : t + .5) % 1) + 1) % 1; p['comb' + o] = [-cs, 0, q * ab]; p['lab' + o] = [te, 0, 0]; p['fejLab' + o] = [-ta - g.mx + cs - te, q * .09 - g.my * .9, -(g.mz + q * ab) * .9]; p['labujj' + o] = [-Math.max(0, Math.min(.75, -ta + .05)) * (f > .26 && f < .68 ? 1 : .25), 0, 0];
        S[o] = kar(o, g['e' + o] + g.tx, g['k' + o], g['o' + o], fut ? .40 : .30, fut ? 1.0 : .62, fut ? .02 : .15); } };
''' + s[b:]
cs('''    const lendul = (o, f) => { const w = -Math.cos(TAU * (t + f) - .15), elo = .03 + .40 * w; return kar(o, elo, .24 + .26 * Math.max(0, w) + .05 * w, .13, .34, .78, .14); };\n''', '')
cs("if (klip === 'jar') { jaras(); S.B = lendul('B', 0); S.J = lendul('J', .5); }", "if (klip === 'jar' || klip === 'jarb' || klip === 'jarc') jaras(JARO[T.nev][klip === 'jar' ? 0 : klip === 'jarb' ? 1 : 2]);")
a = s.index("    else if (klip === 'fut') { lab('B', t, FUT"); b = s.index("    else if (klip === 'huz' || klip === 'tol')")
s = s[:a] + "    else if (klip === 'fut') { jaras(FUTO[T.nev], 1); S.emel = .045 * Math.pow(Math.max(0, Math.sin(TAU * (t * 2 - .63))), 1.4); }\n" + s[b:]
cs("S.B = lendul('B', 0); p.vallJ = [0, .10, .03];", "p.vallJ = [0, .10, .03];")
cs("'viszall'], KI =", "'viszall', 'jarb', 'jarc'], KI =")
cs("T = {ulY: 0, szajY: 0, fogY: .80, gy, mag: gy ? .76 : 1};", "T = {nev: k, ulY: 0, szajY: 0, fogY: .80, gy, mag: gy ? .76 : 1};")
cs("if (kl === 'jar' || kl === 'fut') (LEP[kl]", "if (kl.startsWith('jar') || kl === 'fut') (LEP[kl]")
cs("mats[kix * FR + f] = W; } }; let tex = null; suti(KI.jar); suti(KI.fut);", "mats[kix * FR + f] = W; } if (LEP[kl]) lepSzam(kl); }; let tex = null;")
a = s.index("    const lepes = {}; for (const kl in LEP)"); b = s.index("    tex = new THREE.DataTexture(data")
s = s[:a] + "    const lepes = {}, lepSzam = kl => { let s = 0, n = 0; const L = LEP[kl]; for (let f = 0; f < FR; f++) for (const o of [0, 1]) { const a = L[f][o], b = L[(f + 1) % FR][o], also = Math.min(L[f][0][0], L[f][1][0]); if (a[0] < also + .012 && b[1] < a[1]) { s += a[1] - b[1]; n++; } } lepes[kl] = s / n * FR; }; suti(KI.jar); suti(KI.fut);\n" + s[b:]
open(p, 'w').write(s)
