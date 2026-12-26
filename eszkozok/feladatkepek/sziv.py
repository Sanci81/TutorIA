# A vér útja: félbevágott szív négy üreggel, billentyűkkel, erek, tüdő hörgőkkel, a test szervei (agy, vese, izom)
import sys; sys.path.insert(0, '/tmp/blk'); from seged import *
from skimage.measure import marching_cubes; import fast_simplification as fs
from scipy.ndimage import gaussian_filter
mag = float(sys.argv[1]) if len(sys.argv) > 1 else 2; W, H = 460, 520; sc = uj(W, H, mag, 80, vilag=(1., .95, .93), ero=.42); rng = np.random.default_rng(6)
def sm(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def el(P, c, r): q = P - np.array(c, float); r = np.array(r, float); k0 = np.linalg.norm(q / r, axis=-1); k1 = np.linalg.norm(q / (r * r), axis=-1) + 1e-9; return k0 * (k0 - 1) / k1
def cap(P, a, b, r1, r2): a, b = np.array(a, float), np.array(b, float); d = b - a; t = np.clip(((P - a) @ d) / (d @ d), 0, 1); return np.linalg.norm(P - a - d * t[..., None], axis=-1) - (r1 + (r2 - r1) * t)
def racs(lo, hi, h): ax = [np.arange(a, b, h) for a, b in zip(lo, hi)]; return ax, np.stack(np.meshgrid(*ax, indexing='ij'), -1).astype(np.float32)
def halo(D, ax, h, nev, any, db=60000, szinf=None):
    v, f, n, _ = marching_cubes(D, 0, spacing=(h,) * 3); v += np.array([a[0] for a in ax]); f = f[:, ::-1]
    if len(f) > db: v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), 1 - db / len(f), agg=2)
    o = ob(nev, [S(*p) for p in v], f[:, ::-1], any); m = o.data
    if szinf is not None: C = szinf(v); L = m.color_attributes.new('szin', 'FLOAT_COLOR', 'POINT'); L.data.foreach_set('color', np.c_[C, np.ones(len(C))].astype(np.float32).ravel())
    return o
# ---------- szív ----------
h = 1.6; ax, G = racs((118, 196, -3), (346, 414, 66), h)
KUL = sm(sm(el(G, (176, 250, 6), (54, 48, 52)), el(G, (290, 248, 6), (50, 45, 50)), 34), sm(el(G, (206, 312, 4), (74, 66, 54)), el(G, (268, 316, 4), (68, 76, 56)), 30), 34); KUL = sm(KUL, el(G, (258, 378, 4), (34, 28, 32)), 30); KUL = sm(KUL, cap(G, (212, 214, 10), (250, 212, 10), 26, 26), 26)
U = {'jp': lambda P: el(P, (168, 248, 0), (37, 33, 40)), 'jk': lambda P: sm(el(P, (184, 314, 0), (38, 38, 38)), el(P, (214, 348, 0), (24, 25, 26)), 24), 'bp': lambda P: el(P, (298, 246, 0), (34, 30, 38)), 'bk': lambda P: sm(el(P, (278, 312, 0), (30, 36, 36)), el(P, (266, 350, 0), (21, 26, 24)), 22)}
D = KUL.copy(); 
for k in U: D = np.maximum(D, -U[k](G))
for a, b, r in (((170, 270, 0), (178, 290, 0), 15), ((294, 268, 0), (284, 288, 0), 14)): D = np.maximum(D, -cap(G, a, b, r, r))            # szájadékok
D = np.maximum(D, -G[..., 2])                                                                                                       # vágási sík: z<0 levágva
def szinS(v):
    P = v.astype(np.float32); C = np.zeros((len(P), 3)); n = (np.sin(P[:, 0] * .55 + np.sin(P[:, 1] * .2) * 2 + P[:, 2] * .3) * np.sin(P[:, 1] * .45 + P[:, 0] * .12)); C[:] = np.array(lin('#a8322c')); C *= (1 + .16 * n)[:, None]
    for k, (a, b) in {'jp': ('#6f8fd6', '#34509a'), 'jk': ('#6484cc', '#2c478f'), 'bp': ('#f0604f', '#a81d1a'), 'bk': ('#ee5546', '#9c1815')}.items():
        d = U[k](P); d = np.minimum(d, cap(P, *(((170, 270, 0), (178, 290, 0)) if k[0] == 'j' else ((294, 268, 0), (284, 288, 0))), 15, 15) if k in ('jk', 'bk') else d); w = np.clip(1 - np.maximum(d - .4, 0) / 1.6, 0, 1) * (P[:, 2] > .8); m = np.clip(P[:, 2] / 38, 0, 1)[:, None]; C += ((np.array(lin(a)) * (1 - m) + np.array(lin(b)) * m) - C) * w[:, None]
    return np.clip(C, 0, 1)
izom = An('izom', erdes=.34, sss=.16, sssr=(.06, .015, .01), coat=.35); q = izom.n.new('ShaderNodeVertexColor'); q.layer_name = 'szin'; izom.szinez(q.outputs[0]); izom.dudor(izom.zaj(17, 7, .66, 1.2), .42, .022); halo(D, ax, h, 'sziv', izom, 90000, szinS)
zs = An('zsir', '#e8b45c', erdes=.4, sss=.2, coat=.3); zs.dudor(zs.zaj(30, 4), .5, .01)
# billentyuk + inhurok + szemolcsizmok
bl = An('bill', '#fff1dd', erdes=.3, sss=.3, sssr=(.05, .04, .03), coat=.5)
def lebeny(a, b, vast): cso([S(*a), S((a[0] + b[0]) / 2 + (b[0] - a[0]) * .1, (a[1] + b[1]) / 2 + 2, (a[2] + b[2]) / 2), S(*b)], vast, bl, r2=vast * .35, nev='x_bill')
for s, (x0, x1, y0, yv) in enumerate(((155, 187, 275, 299), (280, 308, 272, 296))):
    for q in range(7): z = 2 + q * 2.6; lebeny((x0, y0, z), ((x0 * 1.35 + x1 * .65) / 2, yv, z + 1), .020); lebeny((x1, y0, z), ((x1 * 1.35 + x0 * .65) / 2, yv, z + 1), .020)
    for q in range(5): xa = x0 + 9 + q * (x1 - x0 - 18) / 4; cso([S(xa, yv - 2, 6 + q), S((168 if s == 0 else 270) + q * 6, 328 + (q % 2) * 5, 14 + q)], .0055, bl, nev='x_in')
pi = [An('pp%d' % i, c, erdes=.35, sss=.2, coat=.4) for i, c in enumerate(('#4a6cc0', '#d6473a'))]
for s, L in enumerate((((168, 352), (174, 330)), ((196, 356), (190, 332)), ((262, 362), (270, 332)), ((292, 344), (290, 328)))): cso([S(L[0][0], L[0][1], 16), S(L[1][0], L[1][1], 14)], .052, pi[0 if s < 2 else 1], r2=.024, nev='x_pap')
# ---------- erek ----------
kek = An('kek', '#4a72cf', erdes=.24, sss=.12, sssr=(.02, .03, .06), coat=.7); pir = An('pir', '#e23a2e', erdes=.24, sss=.12, sssr=(.06, .015, .01), coat=.7)
for m in (kek, pir): m.dudor(m.zaj(9, 5, .6), .16, .012)
CS = {'ta': [(200, 318, -4), (206, 292, -13), (213, 250, -15), (212, 214, -13), (190, 190, -8), (150, 186, -2), (112, 180, 0), (86, 158, 0), (88, 122, 0), (118, 96, 4), (150, 84, 10)], 'tv': [(310, 84, 10), (344, 96, 4), (374, 122, 0), (380, 158, -6), (360, 186, -16), (330, 206, -18), (306, 224, -12), (300, 240, 2)], 'ao': [(268, 318, -2), (258, 288, -9), (246, 246, -12), (248, 206, 0), (280, 180, 14), (330, 182, 18), (378, 210, 12), (404, 262, 4), (408, 322, 0), (398, 384, 0), (366, 430, 0), (306, 456, 0)], 'uv': [(154, 456, 0), (102, 436, 0), (66, 392, 0), (56, 332, 0), (66, 276, 0), (96, 244, -4), (128, 240, -4), (152, 246, 4)]}
for k, L in CS.items(): cso([S(*p) for p in L], .098, kek if k in ('ta', 'uv') else pir, nev='er_' + k, felb=20, bevr=8)
# ágak a tüdőbe
for k, s, any in (('ta', 1, kek), ('tv', -1, pir)):
    X = lambda x: 230 + (x - 230) * s
    for L in (((X(148), 84, 6), (X(166), 70, 0), (X(182), 56, -10)), ((X(148), 84, 6), (X(168), 90, 0), (X(190), 100, -10)), ((X(150), 84, 6), (X(158), 104, -4), (X(168), 118, -10))): cso([S(*p) for p in L], .045, any, r2=.018, nev='er_' + k + 'g')
# ---------- tüdő ----------
def tudofel(s, nev):
    h2 = 1.7; X = lambda x: 230 + (x - 230) * s; lo, hi = sorted((X(126), X(226))); ax2, G2 = racs((lo - 2, 6, -34), (hi + 2, 136, 40), h2); e = lambda c, r: el(G2, (X(c[0]), c[1], c[2]), r)
    d = sm(e((188, 48, 2), (30, 34, 26)), e((174, 84, 2), (40, 40, 30)), 22); d = sm(d, e((160, 106, 2), (32, 22, 26)), 16); d = np.maximum(d, -(np.abs(G2[..., 0] - 230) - 11 - .0 * G2[..., 1]))     # közép felé levágva
    vagat = lambda a, b: np.abs((G2[..., 1] - a[1]) - (b[1] - a[1]) / (b[0] - a[0]) * (np.abs(G2[..., 0] - 230) - a[0])) - .9
    ar = lambda a, b: -np.maximum(vagat(a, b) - .5, G2[..., 2] + 7)      # a lebenyek közti barázda: csak elöl, sekélyen
    for a, b in ((((14, 74), (104, 104)), ((40, 82), (100, 66))) if s > 0 else (((14, 78), (100, 96)),)): d = np.maximum(d, np.minimum(ar(a, b), 3.2))
    return halo(d, ax2, h2, nev, tu, 40000)
tu = An('tudo', '#f0a29c', erdes=.42, sss=.22, sssr=(.08, .03, .025), coat=.25); z = tu.zaj(7, 8, .68, .4); tu.szinez(tu.rampa(z, [(.30, '#d9716d'), (.50, '#f0a6a0'), (.72, '#ffd3cc')])); vo = tu.n.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 26; tc = tu.n.new('ShaderNodeTexCoord'); tu.kot(tc.outputs['Object'], vo.inputs['Vector']); tu.dudor(vo.outputs['Distance'], .38, .014); tudofel(1, 'tudoB'); tudofel(-1, 'tudoJ')
lg = An('legcso', '#f6e3cf', erdes=.35, sss=.25, sssr=(.05, .04, .03), coat=.4); cso([S(230, -8, -12), S(230, 30, -12), S(230, 52, -12)], .072, lg, nev='tudo_l')
for i in range(8): bpy.ops.mesh.primitive_torus_add(major_radius=.074, minor_radius=.017, location=S(230, 3 + i * 6.4, -12), major_segments=40, minor_segments=10); o = bpy.context.object; o.name = 'tudo_gy'; o.data.materials.append(lg.m); bpy.ops.object.shade_smooth()
for s in (1, -1):
    X = lambda x: 230 + (x - 230) * s; cso([S(230, 50, -12), S(X(216), 62, -16), S(X(200), 72, -26)], .052, lg, r2=.040, nev='tudo_h')
    for L in (((200, 72, -26), (188, 56, -30), (180, 40, -28)), ((200, 72, -26), (182, 78, -33), (164, 82, -32)), ((200, 72, -26), (186, 92, -32), (172, 108, -30))):
        cso([S(X(p[0]), p[1], p[2]) for p in L], .030, lg, r2=.014, nev='tudo_h'); a, b = L[1], L[2]
        for dx, dy in ((-10, -9), (6, -13), (-13, 6)): cso([S(X(b[0] * .6 + a[0] * .4), b[1] * .6 + a[1] * .4, b[2]), S(X(b[0] + dx * .7), b[1] + dy * .7, b[2] - 1), S(X(b[0] + dx), b[1] + dy, b[2])], .013, lg, r2=.006, nev='tudo_h')
# ---------- a test szervei: agy, vese, izom ----------
ag = An('agy', '#f3b9b0', erdes=.35, sss=.3, sssr=(.07, .03, .025), coat=.35); h3 = .8; ax3, G3 = racs((156, 426, -26), (216, 496, 26), h3); d = sm(el(G3, (184, 454, 0), (25, 19, 20)), el(G3, (174, 460, 0), (15, 14, 17)), 10); d = sm(d, el(G3, (200, 460, 0), (13, 12, 15)), 8); w = gaussian_filter(rng.normal(size=d.shape), 2.6); w /= w.std(); baraz = np.abs(np.sin(w * 1.55)); d = d - 2.4 * baraz * np.clip(1 - np.abs(d) / 6, 0, 1); d = np.minimum(d, sm(el(G3, (203, 475, 0), (10, 7, 10)), cap(G3, (190, 470, 0), (194, 488, 0), 4.6, 3.2), 3)); halo(d, ax3, h3, 'szerv_agy', ag, 50000)
vs = An('vese', '#a63a3c', erdes=.22, sss=.2, sssr=(.05, .015, .01), coat=.8); vs.dudor(vs.zaj(12, 4), .15, .01)
for s in (1, -1): ax4, G4 = racs((214, 434, -16), (248, 486, 16), .9); g = G4.copy(); g[..., 0] = 231 + (G4[..., 0] - 231) * s; d = np.maximum(el(g, (239.5, 460, 0), (8.6, 15, 9)), -el(g, (231, 460, 0), (4.6, 5, 9)) ); halo(np.maximum(d, -(g[..., 0] - 231.5)), ax4, .9, 'szerv_v%d' % s, vs, 12000)
iz = An('izomk', '#cf4640', erdes=.35, sss=.2, sssr=(.06, .015, .01), coat=.4); inn = An('inn', '#f7e8d4', erdes=.35, sss=.3, coat=.4)
for i in range(13): a = i / 12 * 2 * math.pi; r = 8.4 if i < 12 else 0; dx, dz = r * math.cos(a), r * math.sin(a) * .8; u = lambda t: S(262 + 46 * t, 480 - 38 * t + dx * math.sin(math.pi * t) * .82, dz * math.sin(math.pi * t) - 2); cso([u(t) for t in np.linspace(.10, .90, 9)], .034, iz, nev='szerv_i')
cso([S(258, 484, 0), S(268, 475.5, 0)], .028, inn, nev='szerv_n'); cso([S(302, 447, 0), S(311, 439.5, 0)], .028, inn, nev='szerv_n')
# hajszálerek a szervek mögött: kékből pirosba
for i in range(9):
    y0 = 438 + i * 5.4; L = [S(150 + 162 * t, 457 + (y0 - 457) * min(1, 3.2 * min(t, 1 - t)) + 2.6 * math.sin(t * 17 + i * 1.7), 24) for t in np.linspace(0, 1, 30)]; m = An('hs%d' % i, erdes=.3, coat=.4); tc = m.n.new('ShaderNodeTexCoord'); sx = m.n.new('ShaderNodeSeparateXYZ'); m.kot(tc.outputs['Object'], sx.inputs[0]); mr = m.n.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 1.75; mr.inputs['From Max'].default_value = 2.85; m.kot(sx.outputs[0], mr.inputs['Value']); m.szinez(m.rampa(mr.outputs[0], [(0, '#4a72cf'), (.5, '#9a4a86'), (1, '#e23a2e')])); cso(L, .012, m, nev='szerv_h', bevr=3)
feny((-1.5, -7, 2.2), (2.3, 0, -2.4), 3.4, 430, (1, .97, .93)); feny((7.5, -5, -1), (2.3, 0, -3), 4, 150, (.90, .94, 1)); nap((.40, .75, -.70), 1.0, (1, .97, .92), 16)
ment('/tmp/blk/ki/sziv.png')
sikf = lambda nev, k, ra: ob(nev, [S(p[0], p[1], -1.5) for p in ra], [tuple(range(len(ra)))], None, sima=False)
an = np.linspace(0, 2 * np.pi, 40, endpoint=False)
for k, c, r in (('jp', (168, 248), (37, 33)), ('bp', (298, 246), (34, 30))): sikf('id_' + k, k, [(c[0] + r[0] * math.cos(a), c[1] + r[1] * math.sin(a)) for a in an])
sikf('id_jk', 'jk', [(150, 296), (222, 300), (232, 330), (232, 366), (218, 374), (190, 352), (160, 342), (147, 318)]); sikf('id_bk', 'bk', [(252, 286), (306, 288), (309, 318), (296, 348), (272, 376), (252, 372), (246, 344), (248, 312)])
print(maszk('/tmp/blk/ki/sziv_id.png', {'id_jp': 'jp', 'id_jk': 'jk', 'id_bp': 'bp', 'id_bk': 'bk', 'er_ta': 'ta', 'er_tv': 'tv', 'er_ao': 'ao', 'er_uv': 'uv', 'tudo': 'tudo', 'szerv': 'test', 'sziv': 'sziv'}))
