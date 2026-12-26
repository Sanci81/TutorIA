# Testrész-feladat: a város kisfiúja (ruhában, sportcipőben) A-tartásban, élethű bőrrel; minden testrész külön koppintható
import sys; sys.path.insert(0, '/tmp/blk'); sys.path.insert(0, '/tmp/mh'); from seged import *
import pickle; mag = float(sys.argv[1]) if len(sys.argv) > 1 else 4; W, H = 200, 250; sc = uj(W, H, mag, 128, vilag=(.96, .97, 1.0), ero=.42)
d = pickle.load(open('/tmp/mh/kesz_fiu.pkl', 'rb')); K = 1.255; TX = lambda p: (1.0 + p[0] * K, -p[2] * K, -2.43 + p[1] * K)   # fej fent ~y 11, talp ~y 243
J = {k: np.array(v) for k, v in d['P'].items() if hasattr(v, '__len__')}; print({k: np.round(v, 2).tolist() for k, v in J.items() if k.endswith('B') or k in ('medence', 'derek', 'mellkas', 'nyak', 'fej')})
bor = An('bor', '#eab48f', erdes=.42, sss=.22, sssr=(.035, .012, .006), coat=.06, fenye=.4); q = bor.n.new('ShaderNodeVertexColor'); q.layer_name = 'szin'; bor.szinez(q.outputs[0]); bor.dudor(bor.zaj(160, 3), .06, .002)
polo = An('polo', '#2f86c9', erdes=.85, sss=.05); wv = polo.zaj(300, 2); polo.dudor(wv, .25, .002); nad = An('nad', '#26364f', erdes=.8); nad.dudor(nad.zaj(260, 2), .3, .002); zok = An('zok', '#f4f4f1', erdes=.9); zok.dudor(zok.zaj(200, 2), .4, .002); gal = An('gal', '#256fa8', erdes=.8)
cip = An('cip', '#d8362c', erdes=.5, coat=.2); talp = An('talp', '#f6f4ee', erdes=.55); fuz = An('fuz', '#ffffff', erdes=.7); szp = An('szp', '#2a1a12', erdes=.6); fog = An('fog', '#f7f1e6', erdes=.25, coat=.5); szo = An('szo', '#5a3a22', erdes=.8)
haj = An('haj', '#5b3a20', erdes=.42, fenye=.55, coat=.10); tc = haj.n.new('ShaderNodeTexCoord'); hq = haj.n.new('ShaderNodeVertexColor'); hq.layer_name = 'szin'; haj.szinez(hq.outputs[0])
szem = An('szem', erdes=.06, coat=1.); sq = szem.n.new('ShaderNodeVertexColor'); sq.layer_name = 'szin'; szem.szinez(sq.outputs[0])
ANY = {0: polo, 1: nad, 2: bor, 3: haj, 4: cip, 5: szem, 7: fog, 8: talp, 9: fuz, 10: gal, 11: szp, 12: zok, 13: talp, 15: szo}
def resz(p, fejv):   # melyik testrész? (a játék tengelyein: x oldalra, y fel, z előre)
    x, y, z = abs(p[0]), p[1], p[2]; f = lambda k: np.array([abs(J[k][0]), J[k][1], J[k][2]])
    v, kn, cs = f('felkarB'), f('alkarB'), f('kezB'); a = np.array([x, y, z])
    if y > J['nyak'][1] + .045 and x < .22: return 'fej'
    # kar mentén: vetítés a váll–könyök–csukló töröttvonalra
    d1 = kn - v; t1 = (a - v) @ d1 / (d1 @ d1); d2 = cs - kn; t2 = (a - kn) @ d2 / (d2 @ d2); tav1 = np.linalg.norm(a - v - d1 * np.clip(t1, 0, 1)); tav2 = np.linalg.norm(a - kn - d2 * np.clip(t2, 0, 1))
    if x > .13 and y > .80 and min(tav1, tav2) < .10 and x > np.interp(y, [.85, 1.15, 1.30, 1.42, 1.6], [.24, .19, .165, .135, .10]):
        if t2 > .97: return 'kez'
        if t1 < .30 and y > 1.28: return 'vall'
        return 'kar'
    c, te, bo = f('combB'), f('labB'), f('labfejB') if 'labfejB' in J else np.array([.2, .10, 0])
    if y > J['medence'][1] - .02 or (x < .10 and y > .84): return 'mellkas' if y > 1.215 else 'has'
    if y > te[1] + .075: return 'comb'
    if y > te[1] - .065: return 'terd'
    if y > .125: return 'labszar'
    return 'labfej'
fk = J['fej']; IDS = {}
for i, h in enumerate(d[0]):
    r = int(round(float(np.median(h.a['reg'])))); regs = np.round(h.a['reg']).astype(int); HV = h.v + (h.a['d0'] * .20 if 'd0' in h.a else 0) + (h.a['d2'] * .85 if 'd2' in h.a and r != 3 else 0); V = [TX(p) for p in HV]; T = np.asarray(h.t); o = ob('r%02d' % i, V, T, None); m = o.data; used = sorted(set(regs.tolist())); [m.materials.append(ANY[u].m) for u in used]; idx = {u: k for k, u in enumerate(used)}; fr = regs[T[:, 0]]; m.polygons.foreach_set('material_index', np.array([idx[a] for a in fr], np.int32))
    n = len(h.v); C = np.ones((n, 4), np.float32); ao = np.clip(h.a['ao'], .0, 1.)
    if r == 2: b = np.array(lin('#e9b189')); C[:, :3] = b; pir = np.clip(h.a['q'], 0, 1)[:, None]; C[:, :3] += (np.array(lin('#dd7f63')) - C[:, :3]) * pir * .55; aj = np.clip(h.a['u'], 0, 1)[:, None]; C[:, :3] += (np.array(lin('#c2584f')) - C[:, :3]) * aj * .85; C[:, :3] *= (.62 + .38 * ao)[:, None]
    elif r == 3: rng = np.random.default_rng(4); u = np.asarray(h.a['u']); k = np.floor(np.arange(n) / 8).astype(int); zz = rng.uniform(.70, 1.35, k.max() + 1)[k]; b = np.array(lin('#5f3c20')); C[:, :3] = b * (zz * (.55 + .45 * ao) * (.8 + .5 * np.clip(u, 0, 1)))[:, None]
    elif r == 5:
        c = h.v.mean(0); sz = np.array(d['szem'][0 if c[0] > 0 else 1]); e = h.v - sz; e /= np.linalg.norm(e, axis=1, keepdims=True) + 1e-9; w = np.degrees(np.arccos(np.clip(e @ np.array([0., 0, 1]), -1, 1))); C[:, :3] = np.array(lin('#f7f4ee')); C[w < 33, :3] = lin('#2b1a0e'); C[w < 30, :3] = lin('#7a4a22'); C[w < 13, :3] = (.004, .003, .003)
        o.hide_render = True
        # finomabb szemgolyó: külön gömb, festett íriszképpel
        import cairocffi as ca; s = ca.ImageSurface(ca.FORMAT_RGB24, 512, 512); x = ca.Context(s); x.set_source_rgb(.97, .955, .93); x.paint(); g = ca.RadialGradient(256, 256, 20, 256, 256, 118); g.add_color_stop_rgb(0, .62, .40, .20); g.add_color_stop_rgb(.55, .46, .27, .12); g.add_color_stop_rgb(.88, .30, .17, .08); g.add_color_stop_rgb(1, .13, .08, .05); x.set_source(g); x.arc(256, 256, 118, 0, 7); x.fill(); rr = np.random.default_rng(1)
        for _ in range(170): a_ = rr.uniform(0, 6.29); x.set_source_rgba(.86, .62, .34, .22); x.set_line_width(1.6); x.move_to(256 + 52 * math.cos(a_), 256 + 52 * math.sin(a_)); x.line_to(256 + 104 * math.cos(a_ + .04), 256 + 104 * math.sin(a_ + .04)); x.stroke()
        x.set_source_rgb(.015, .012, .012); x.arc(256, 256, 50, 0, 7); x.fill(); s.write_to_png('/tmp/blk/ki/irisz.png'); R = float(d['szr']); em = An('szemg%d' % i, erdes=.05, coat=1.); em.kep('/tmp/blk/ki/irisz.png'); VV, FF, UU = [], [], []; nn, kk = 40, 26
        for j in range(kk + 1):
            for q_ in range(nn): t, f_ = math.radians(88) * j / kk, 2 * math.pi * q_ / nn; e_ = np.array([math.sin(t) * math.cos(f_), math.sin(t) * math.sin(f_), math.cos(t)]); VV.append(TX(sz + e_ * R)); UU.append((.5 + math.sin(t) * math.cos(f_) * .5, .5 + math.sin(t) * math.sin(f_) * .5))
        for j in range(kk):
            for q_ in range(nn): a_, b_ = j * nn + q_, j * nn + (q_ + 1) % nn; FF.append((a_, b_, b_ + nn, a_ + nn))
        ob('x_szem%d' % i, VV, FF, em, uv=UU); continue
    L = m.color_attributes.new('szin', 'FLOAT_COLOR', 'POINT'); L.data.foreach_set('color', C.ravel()); IDS[o.name] = [resz(h.v[t].mean(0), 0) for t in T]
    if r in (0, 1, 2, 12): sb = o.modifiers.new('s', 'SUBSURF'); sb.levels = sb.render_levels = 1
feny((-1.4, -4.6, .9), (1, 0, -1.1), 2.2, 150, (1, .96, .91)); feny((3.8, -3.2, -.2), (1, 0, -1.2), 2.4, 62, (.90, .95, 1)); nap((.35, .85, -.62), .9, (1, .97, .93), 12); feny((1.0, 2.6, 1.6), (1, 0, -.6), 1.6, 9, (1, 1, 1))
ment('/tmp/blk/ki/alak.png')
# azonosító-kép: háromszögenként
NEV = ['fej', 'vall', 'kar', 'kez', 'mellkas', 'has', 'comb', 'terd', 'labszar', 'labfej']; sc.cycles.samples = 1; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 0; sc.cycles.pixel_filter_type = 'BOX'; sc.cycles.filter_width = .01; sc.view_settings.view_transform = 'Raw'; ms = []
for k in range(len(NEV)): mt = bpy.data.materials.new('id%d' % k); mt.use_nodes = True; t = mt.node_tree; t.nodes.clear(); e = t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = ((k + 1) * 20 / 255, 1, 0, 1); o_ = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0], o_.inputs[0]); ms.append(mt)
for n_, L in IDS.items():
    o = bpy.data.objects[n_]; o.data.materials.clear(); [o.data.materials.append(x) for x in ms]; o.data.polygons.foreach_set('material_index', np.array([NEV.index(a) for a in L], np.int32)); o.data.update()
ment('/tmp/blk/ki/alak_id.png'); import json; json.dump({k: i + 1 for i, k in enumerate(NEV)}, open('/tmp/blk/ki/alak_id.json', 'w')); print('ok')
