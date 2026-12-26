# Egyetlen, valódi növény: PARADICSOM – gyökér, szár, levél, sárga virág, piros termés; elöl a föld metszete
import sys; sys.path.insert(0, '/tmp/blk'); from seged import *
import cv2, cairocffi as ca
mag = float(sys.argv[1]) if len(sys.argv) > 1 else 2; W, H = 600, 520; sc = uj(W, H, mag, 90, vilag=(.72, .86, 1.0), ero=.62, doles=9); rng = np.random.default_rng(21)
# ---- levélke képe (sejtes, eres, kézzel festett hatás) ----
def levelkep(ut, N=700):
    y, x = np.mgrid[0:N, 0:N].astype(np.float32) / N; u = (x - .5) * 1.1; v = 1 - y   # u: szélesség, v: hossz
    z = lambda s: (lambda k: cv2.resize(k / k.std(), (N, N), interpolation=cv2.INTER_CUBIC))(cv2.GaussianBlur(rng.normal(size=(N // s + 2,) * 2).astype(np.float32), (0, 0), .9))
    er = np.exp(-(u / (.013 * (1.25 - v))) ** 2); old = np.zeros_like(u)
    for i in range(8): v0 = .05 + i * .115; vv = v0 + np.abs(u) * (.72 - .22 * np.abs(u)); old = np.maximum(old, np.exp(-((v - vv) / .0075) ** 2) * np.clip(1.05 - np.abs(u) * 2.1, 0, 1))
    cel = 1 - np.exp(-((np.abs(np.sin(z(30) * 2.1)) / .16) ** 2)); E = np.clip(np.maximum(er, old * .85) + .16 * (1 - cel), 0, 1); a = np.array([46, 104, 34.]); b = np.array([92, 150, 52.]); K = a + (b - a) * np.clip(.42 + .26 * z(90) + .12 * z(24), 0, 1)[..., None]; K = K * (1 + .06 * z(4))[..., None]; K += (np.array([168, 202, 112.]) - K) * (E * .72)[..., None]
    cv2.imwrite(ut, np.clip(K, 0, 255).astype(np.uint8)[..., ::-1]); cv2.imwrite(ut.replace('.png', '_d.png'), np.clip(120 - 95 * np.maximum(er, old) + 26 * cel + 8 * z(6), 0, 255).astype(np.uint8))
levelkep('/tmp/blk/ki/levelke.png')
lm = []
for i, (sz, vi) in enumerate(((1., 1.), (1.12, 1.22), (.9, .84))): a = An('lev%d' % i, erdes=.46, sss=.10, sssr=(.03, .06, .01), coat=.10); t = a.kep('/tmp/blk/ki/levelke.png', cel=None); h = a.n.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value = sz; h.inputs['Value'].default_value = vi; a.kot(t.outputs[0], h.inputs['Color']); a.szinez(h.outputs[0]); d = a.kep('/tmp/blk/ki/levelke_d.png', szinter='Non-Color', cel=None); a.dudor(d.outputs[0], .55, .012); a.p.inputs['Emission Color'].default_value = (*lin('#6fae3a'), 1); a.p.inputs['Emission Strength'].default_value = .05; lm.append(a)
def tengely(d, fel=(0, -1, 0)):   # d irányba álló helyi rendszer: x szél, y hossz, z a lap normálisa (a kamera felé)
    y = Vector(d).normalized(); z = Vector(fel); z = (z - y * z.dot(y)).normalized(); x = y.cross(z); return Matrix((x, y, z)).transposed()
def levelke(hely, d, L, any, nev, fel=(0, -1, 0), hajl=.16):   # karéjos paradicsomlevélke hálója
    nv, nu = 46, 14; R = tengely(d, fel); V, F, U = [], [], []; f = rng.uniform(0, 6)
    for j in range(nv + 1):
        v = j / nv; w = .40 * math.sin(math.pi * min(1, v ** .72 * 1.0)) ** .85 * (1.12 - .55 * v); kar = 1 + .20 * abs(math.sin(v * 11.5 + .5)) ** .6 * (1 - v * .4) - .10 + .035 * math.sin(v * 61); w *= kar
        for i in range(nu + 1): u = i / nu * 2 - 1; x = u * w; z = -.30 * abs(x) ** 1.3 - hajl * v * v * 1.1 + .020 * math.sin(v * 24 + f) * abs(u) + .014 * math.sin(u * 7 + v * 9 + f); p = Vector(hely) + R @ Vector((x * L, v * L, z * L)); V.append(p); U.append((x / 1.1 + .5, v))
    for j in range(nv):
        for i in range(nu): q = j * (nu + 1) + i; F.append((q, q + 1, q + nu + 2, q + nu + 1))
    return ob(nev, V, F, any, uv=U)
sz = An('szar', '#6b9a3c', erdes=.5, sss=.2, sssr=(.04, .06, .02), coat=.1); z = sz.zaj(9, 6, .6); sz.szinez(sz.rampa(z, [(.3, '#4f7d2c'), (.55, '#79a848'), (.8, '#9cc268')])); sz.dudor(sz.zaj(60, 3), .35, .006)
SZAR = [(300, 352, 0), (297, 318, -2), (303, 276, 2), (296, 232, -1), (303, 190, 1), (298, 152, 0), (300, 126, 0)]; cso([S(*p) for p in SZAR], .090, sz, r2=.045, nev='szar_fo', felb=20)
def szarpont(y): L = SZAR; ys = [p[1] for p in L][::-1]; return np.interp(y, ys, [p[0] for p in L][::-1]), np.interp(y, ys, [p[2] for p in L][::-1])
hz = An('szor', '#cfe3a8', erdes=.6)
for i in range(420): y = rng.uniform(128, 346); x, zz = szarpont(y); a = rng.uniform(-math.pi, 0); r = np.interp(y, [126, 352], [4.6, 9.0]); l = rng.uniform(1.6, 3.4); cso([S(x + r * math.cos(a), y, zz + r * math.sin(a)), S(x + (r + l) * math.cos(a), y - .6, zz + (r + l) * math.sin(a))], .0022, hz, simit=False, nev='x_sz', bevr=0)
def level(y, ir, hossz, emel, melyseg, m):   # összetett levél: nyél + 7 levélke
    x, zz = szarpont(y); L = [(x, y, zz)] + [(x + ir * hossz * t, y - emel * math.sin(t * 2.0) + 16 * t * t, zz + melyseg * t) for t in (.18, .38, .58, .78, 1.0)]; cso([S(*p) for p in L], .034, sz, r2=.012, nev='level_ny'); xs = np.linspace(0, 1, len(L)); P = lambda t: np.array([np.interp(t, xs, [q[i] for q in L]) for i in range(3)])
    for t, l, sg in ((.36, 34, 1), (.40, 34, -1), (.50, 13, 1), (.54, 12, -1), (.62, 44, 1), (.67, 42, -1), (.78, 13, 1), (.82, 34, -1), (.80, 36, 1)):
        p, p2 = P(t), P(min(1, t + .05)); d = np.array(S(*p2)) - np.array(S(*p)); d /= np.linalg.norm(d); n = Vector((-d[2] * sg, 0, d[0] * sg)); irany = (Vector(d) * .62 + n * .85 * (1 if ir > 0 else -1) + Vector((0, -.12, -.10))).normalized(); a0 = Vector(S(*p)); a1 = a0 + irany * .05; cso([a0, a1], .011, sz, simit=False, nev='level_ny'); levelke(a1, irany, l * m * .0112, lm[rng.integers(3)], 'level_l', (rng.uniform(-.25, .25), -1, .42), rng.uniform(.10, .28))
    p, p0 = P(1.), P(.94); d = Vector(np.array(S(*p)) - np.array(S(*p0))).normalized(); levelke(S(*p), d + Vector((0, 0, -.12)), 60 * m * .0112, lm[0], 'level_l', (0, -1, .40), .24)
level(308, 1, 128, 34, -16, 1.0); level(292, -1, 132, 36, -10, 1.02); level(232, -1, 120, 38, -20, .92); level(186, 1, 104, 34, 14, .80); level(172, -1, 84, 30, 10, .66)
# ---- termés: fürt három paradicsommal ----
def paradicsom(x, y, zz, r, szin, mel, nev='termes'):
    a = An('par', szin, erdes=.16, sss=.12, sssr=(.10, .02, .01), coat=.9); a.dudor(a.zaj(3, 3), .06, .01); n, m = 64, 40; V, F = [], []
    for j in range(m + 1):
        t = math.pi * j / m
        for i in range(n): f = 2 * math.pi * i / n; bo = 1 + .035 * math.cos(f * 5 + .6) * math.sin(t) ** .5; rr = math.sin(t) * bo; yy = math.cos(t) * .84 - .20 * math.exp(-(math.sin(t) / .30) ** 2) * (1 if t < 1.5 else .25); V.append(S(x + r * rr * math.cos(f), y - r * yy, zz + r * rr * math.sin(f)))
    for j in range(m):
        for i in range(n): p, q = j * n + i, j * n + (i + 1) % n; F.append((p, q, q + n, p + n))
    ob(nev, V, F, a); cs = An('csesz', '#4f8a2f', erdes=.45, sss=.15, coat=.15)
    for i in range(6):
        f = 2 * math.pi * i / 6 + .3; L = [S(x + r * q * math.cos(f), y - r * (.66 + .16 * math.sin(q * 3.1) + (.10 * q)), zz + r * q * math.sin(f)) for q in (.02, .25, .5, .74)]; cso(L, .0045 * r / 1.6 * 1.2, cs, r2=.004, nev=nev + '_cs')
    cso([S(x, y - r * .66, zz), S(x + mel[0] * .4, y - r * 1.0, zz), S(*mel[1])], .022, sz, nev=nev + '_ny')
x0, z0 = szarpont(214); cso([S(x0, 214, z0), S(346, 194, -14), S(388, 198, -26), S(420, 214, -28), S(446, 238, -26)], .036, sz, r2=.024, nev='termes_ag')
paradicsom(398, 262, -34, 35, '#d9230f', (4, (396, 201, -27))); paradicsom(458, 288, -30, 31, '#e2350f', (-5, (446, 238, -26))); paradicsom(437, 246, -6, 20, '#e8a13a', (0, (424, 216, -28)))
# ---- virág: hegyes, hátrahajló sárga szirmok, középen porzókúp ----
sg = An('szirom', '#ffd21f', erdes=.42, sss=.25, sssr=(.08, .06, .01), coat=.1); z = sg.zaj(14, 5); sg.szinez(sg.rampa(z, [(.3, '#f5b80e'), (.55, '#ffd826'), (.8, '#ffec6b')])); po = An('porzo', '#f0960c', erdes=.4, sss=.2, coat=.3); po.dudor(po.zaj(30, 3), .3, .008)
def virag(c, tengelyv, r, nev='virag', bimbo=0):
    Z = Vector(tengelyv).normalized(); X = Z.cross(Vector((0, 0, 1))).normalized(); Y = Z.cross(X); c = Vector(c); n = 6
    for q, (any, hossz, szel, hat, fz) in enumerate(((sg, 1., .27, -.36 if not bimbo else .9, 0), (sz, .74, .085, -.62 if not bimbo else .75, .5))):
        for i in range(n):
            f = 2 * math.pi * (i + fz) / n + .2; e = X * math.cos(f) + Y * math.sin(f); o = Z.cross(e); V, F = [], []; nv, nu = 18, 6
            for j in range(nv + 1):
                v = j / nv; w = szel * math.sin(math.pi * min(1, .10 + .90 * v ** .62)) ** .9
                for k in range(nu + 1): u = k / nu * 2 - 1; V.append(c + (e * (v * hossz) + o * (u * w) + Z * (.10 * math.sin(v * 2.4) + hat * v ** 2.1 - .10 * abs(u) ** 2 * (1 - v))) * r)
            for j in range(nv):
                for k in range(nu): a = j * (nu + 1) + k; F.append((a, a + 1, a + nu + 2, a + nu + 1))
            ob(nev + '_p', V, F, any)
    if not bimbo:
        for i in range(10): f = 2 * math.pi * i / 10; e = X * math.cos(f) + Y * math.sin(f); cso([c + e * r * .15, c + e * r * .15 + Z * r * .30, c + e * r * .035 + Z * r * .62], .040 * r / .46, po, r2=.012, nev=nev + '_k')
        cso([c + Z * r * .5, c + Z * r * .74], .012, sz, nev=nev + '_b')
ag = S(300, 126, 0); cso([ag, S(301, 112, -4), S(299, 102, -9)], .034, sz, r2=.026, nev='virag_ny'); virag(S(299, 98, -14), (.03, -1, .10), .46)
cso([S(299, 134, 0), S(326, 118, -3), S(350, 106, -7), S(360, 104, -10)], .024, sz, r2=.018, nev='virag_ny'); virag(S(364, 102, -12), (.42, -.86, .16), .34); cso([S(300, 138, 0), S(278, 124, 0), S(258, 104, -2), S(246, 100, -4)], .022, sz, r2=.016, nev='virag_ny'); virag(S(243, 97, -5), (-.45, -.75, .35), .30)
cso([S(330, 116, -3), S(338, 94, -3), S(344, 78, -3)], .016, sz, nev='virag_ny'); virag(S(345, 75, -3), (.10, -.25, 1), .16, bimbo=1)
# ---- gyökérzet ----
gy = An('gyok', '#e6cfa4', erdes=.62, sss=.2, sssr=(.05, .04, .02)); z = gy.zaj(12, 6); gy.szinez(gy.rampa(z, [(.3, '#c9a873'), (.6, '#ecd9b2'), (.8, '#f8ecd0')])); gy.dudor(gy.zaj(40, 4), .5, .008)
def gyoker(p, ir, hossz, r, szint):
    L = [np.array(p, float)]; a = ir; n = max(4, int(hossz / 9))
    for i in range(n): a += rng.normal(0, .20) + (0 - a) * .07; L.append(L[-1] + np.array([math.sin(a) * hossz / n, math.cos(a) * hossz / n, rng.normal(0, .8)])); L[-1][2] = np.clip(L[-1][2], -9, 2); L[-1][1] = min(L[-1][1], 512)
    cso([S(*q) for q in L], r, gy, r2=max(.004, r * .22), nev='gyoker_%d' % szint)
    if szint < 3:
        for i in range(1, n, 1 if szint else 1):
            for _ in range(1 if rng.random() < .75 else 2): gyoker(L[i], a * .2 + rng.choice([-1, 1]) * rng.uniform(.6, 1.35), hossz * rng.uniform(.26, .46), r * .42 * (1 - i / n * .4), szint + 1)
gyoker((300, 348, -3), 0, 138, .078, 0)
for x, a, h, r in ((296, -.95, 112, .046), (304, .92, 116, .046), (297, -.50, 126, .040), (303, .46, 128, .040), (294, -1.30, 92, .032), (306, 1.32, 94, .032)): gyoker((x, 350, -3), a, h, r, 1)
# ---- föld: metszett fal + füves tető ----
TW, TH = 1500, 520; z1 = lambda s: (lambda k: cv2.resize(k / k.std(), (TW, TH), interpolation=cv2.INTER_CUBIC))(cv2.GaussianBlur(rng.normal(size=(TH // s + 2, TW // s + 2)).astype(np.float32), (0, 0), 1.0)); y = np.linspace(0, 1, TH)[:, None]; g = z1(60) * .5 + z1(22) * .3 + z1(8) * .25 + z1(3) * .35
K = np.array([74, 48, 30.]) + (np.array([128, 88, 56.]) - np.array([74, 48, 30.])) * np.clip(y * 1.05 + .10 * z1(50), 0, 1)[..., None]; K = K * (1 + .17 * g)[..., None]; cv2.imwrite('/tmp/blk/ki/talaj.png', np.clip(K, 0, 255).astype(np.uint8)[..., ::-1]); cv2.imwrite('/tmp/blk/ki/talaj_d.png', np.clip(128 + 44 * g, 0, 255).astype(np.uint8))
ta = An('talaj', erdes=.95, fenye=.08); ta.kep('/tmp/blk/ki/talaj.png'); d = ta.kep('/tmp/blk/ki/talaj_d.png', szinter='Non-Color', cel=None); ta.dudor(d.outputs[0], .9, .035); nx = 150; xs = np.linspace(-20, 620, nx); top = 346 + 3 * np.sin(xs * .02) + 2 * np.sin(xs * .071 + 1); V = [S(a, b, 4) for a, b in zip(xs, top)] + [S(a, 560, 4) for a in xs]; ob('x_talaj', V, [(i, nx + i, nx + i + 1, i + 1) for i in range(nx - 1)], ta, sima=False, uv=[((a + 20) / 640, 1) for a in xs] + [((a + 20) / 640, 0) for a in xs])
fu = An('fu', '#5c9436', erdes=.9, fenye=.1); z = fu.zaj(3, 6); fu.szinez(fu.rampa(z, [(.3, '#4b7f2b'), (.7, '#7db04a')])); V, F = [], []; nz = 40
for j in range(nz + 1):
    for a, b in zip(xs, top): V.append(S(a, b + 1.5 * math.sin(a * .05 + j * .4) * (j > 0), 3 + j * 11))
for j in range(nz):
    for i in range(nx - 1): q = j * nx + i; F.append((q, q + 1, q + nx + 1, q + nx))
ob('x_ret', V, F, fu)
fs_ = [An('fsz%d' % i, c, erdes=.6, sss=.1) for i, c in enumerate(('#5f9e35', '#7fb849', '#4b8a2b', '#9acb5c'))]
for t in range(4):   # fűszálak egy-egy közös hálóban
    V, F = [], []
    for i in range(900): x = rng.uniform(-15, 615); zz = 3 + 380 * rng.random() ** 2.0; b = np.interp(x, xs, top); hh = rng.uniform(5, 13) * (1 if abs(x - 300) > 16 else .5); dx = rng.normal(0, 4.5); w = rng.uniform(.8, 1.5); k = len(V); V += [S(x - w, b + 2, zz), S(x + w, b + 2, zz), S(x - w * .7 + dx * .35, b - hh * .55, zz - 1), S(x + w * .7 + dx * .35, b - hh * .55, zz - 1), S(x + dx, b - hh, zz - 2)]; F += [(k, k + 1, k + 3, k + 2), (k + 2, k + 3, k + 4)]
    ob('x_fsz%d' % t, V, F, fs_[t], sima=False)
ko = [An('ko%d' % i, c, erdes=.75) for i, c in enumerate(('#a59a8b', '#8b7f72', '#c2b59f'))]
for m in ko: m.dudor(m.zaj(22, 6), .5, .015)
for x, y, r in ((70, 424, 11), (178, 486, 8), (478, 432, 12), (546, 488, 8), (424, 500, 7), (112, 500, 6), (528, 392, 6), (46, 382, 7), (570, 440, 5), (150, 398, 5), (500, 470, 4), (90, 460, 4)): o = gomb(S(x, y, 2), (r * .0145, r * .010, r * .0105), ko[rng.integers(3)], 'x_ko', 3, (rng.uniform(-.3, .3), rng.uniform(0, 3), rng.uniform(-.3, .3))); dm = o.modifiers.new('d', 'DISPLACE'); tt = bpy.data.textures.new('tt', 'CLOUDS'); tt.noise_scale = .9; dm.texture = tt; dm.strength = .35
gi = An('gil', '#d98a80', erdes=.25, sss=.3, sssr=(.05, .02, .02), coat=.8); gi.dudor(gi.zaj(3, 2), .1); cso([S(74 + t * 74, 464 + 5 * math.sin(t * 9), -1) for t in np.linspace(0, 1, 22)], .040, gi, nev='x_gil')
for i in range(15): t = i / 14; bpy.ops.mesh.primitive_torus_add(major_radius=.040, minor_radius=.0035, location=S(76 + t * 70, 464 + 5 * math.sin((.027 + t * .946) * 9), -1), rotation=(0, math.pi / 2 - math.cos((.027 + t * .946) * 9) * .55, 0)); o = bpy.context.object; o.name = 'x_gilgy'; o.data.materials.append(gi.m)
nap((-.62, .55, -.75), 3.4, (1, .95, .84), 2.5); feny((-1, -6, 1), (3, 0, -2), 4, 110, (.90, .95, 1)); feny((8, 3, 1), (3, 0, -2), 3, 60, (1, .95, .8))
NOV = lambda n: not n.startswith('x_') or n.startswith('x_sz')
if 'csakures' not in sys.argv: ment('/tmp/blk/ki/noveny.png')
for o in list(sc.objects):
    if o.type in ('MESH', 'CURVE') and NOV(o.name): o.hide_render = True
ment('/tmp/blk/ki/noveny_ures.png')
# ---- palánta: kicsi, friss és hervadt (a kísérlethez) ----
nov0 = set(o.name for o in sc.objects)
def palanta(hervadt):
    L = []; sz_ = An('psz', '#a59a4e' if hervadt else '#79ad48', erdes=.5, sss=.15); SZ = [(300, 352, 0), (300, 336, 0), (303, 320, 0), (314, 309, -2), (326, 312, -3)] if hervadt else [(300, 352, 0), (299, 332, 0), (301, 310, 0), (300, 292, 0)]; cso([S(*p) for p in SZ], .036, sz_, r2=.022, nev='pal_sz')
    lm2 = []
    for q in range(2):
        a = An('plev%d' % q, erdes=.5, sss=.1); t = a.kep('/tmp/blk/ki/levelke.png', cel=None); h = a.n.new('ShaderNodeHueSaturation'); h.inputs['Hue'].default_value = .43 if hervadt else .5; h.inputs['Saturation'].default_value = .62 if hervadt else 1.05; h.inputs['Value'].default_value = 1.35 if hervadt else 1.15 + .15 * q; a.kot(t.outputs[0], h.inputs['Color']); a.szinez(h.outputs[0]); d = a.kep('/tmp/blk/ki/levelke_d.png', szinter='Non-Color', cel=None); a.dudor(d.outputs[0], .8 if hervadt else .5, .012); lm2.append(a)
    if hervadt: K_ = (((325, 312, -3), (.55, -.2, -.95), 44, .55), ((320, 311, -3), (-.10, -.5, -1.), 40, .60), ((312, 311, -2), (-.65, -.2, -.90), 36, .60), ((303, 321, 0), (-.9, -.2, -.75), 26, .5), ((301, 326, 0), (.9, -.2, -.70), 25, .5))
    else: K_ = (((300, 292, 0), (.80, -.15, .55), 50, .20), ((300, 293, 0), (-.82, -.15, .50), 50, .20), ((300, 291, 0), (.10, -.55, .85), 40, .16), ((300, 312, 0), (1., -.2, .16), 34, .22), ((300, 314, 0), (-1., -.2, .14), 34, .22))
    for i, (h, d, l, hj) in enumerate(K_): d = Vector(d).normalized(); a0 = Vector(S(*h)); a1 = a0 + d * .09; cso([a0, a1], .012, sz_, simit=False, nev='pal_ny'); levelke(a1, d, l * .0116, lm2[i % 2], 'pal_l', (0, -1, .35 if not hervadt else .1), hj)
for o in sc.objects:
    if o.type in ('MESH', 'CURVE'): o.visible_camera = False
for nev, hv in (('palanta', False), ('palanta_h', True)):
    palanta(hv); ment(f'/tmp/blk/ki/{nev}.png')
    for o in list(sc.objects):
        if o.name.startswith('pal_'): bpy.data.objects.remove(o)
for o in list(sc.objects):
    if o.type in ('MESH', 'CURVE'): o.visible_camera = True; o.hide_render = False
if 'csakures' not in sys.argv: print(maszk('/tmp/blk/ki/noveny_id.png', {'szar': 'szar', 'level': 'level', 'termes': 'termes', 'virag': 'virag', 'gyoker': 'gyoker'}))
