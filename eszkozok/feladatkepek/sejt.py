# Állati és növényi sejt, térben, félbevágva: hártya, plazma, sejtmag, mitokondrium, színtest, sejtnedvüreg, sejtfal
import sys; sys.path.insert(0, '/tmp/blk'); from seged import *
mag = float(sys.argv[1]) if len(sys.argv) > 1 else 2; W, H = 640, 380
sc = uj(W, H, mag, 80, vilag=(.93, .97, 1.0), ero=.50); rng = np.random.default_rng(4)
def zart(pts, n=220):   # simított zárt görbe ponthalmaz
    P = np.array(pts, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.r_[P, P[:1]], axis=0), axis=1))]; t = np.linspace(0, d[-1], n, endpoint=False); Q = np.r_[P, P[:1]]; return np.stack([np.interp(t, d, Q[:, i]) for i in (0, 1)], -1)
def tal(nev, P, mely, any, belso, perem, perem_any, n=26, alj=.90):   # tálszerű, elölről nyitott test: P körvonal (svg), mélység hátra
    k = len(P); c = P.mean(0); V, F = [], []
    for j in range(n + 1):
        t = j / n; q = math.sin(t * math.pi / 2); m = math.cos(t * math.pi / 2) if t < 1 else .0; m = m ** .42
        for p in P: x = c + (p - c) * (m if j < n else .0); V.append(S(x[0], x[1], mely * q))
    for j in range(n):
        for i in range(k): a, b = j * k + i, j * k + (i + 1) % k; F.append((a, b, b + k, a + k))
    o = ob(nev, V, F, any); so = o.modifiers.new('v', 'SOLIDIFY'); so.thickness = perem * .01; so.offset = 1; so.use_rim = True; o.data.materials.append(perem_any.m); so.material_offset_rim = 1; return o
def gel(nev, P, mely, any, z0=0., domb=3.):   # a plazma felszíne: enyhén domború, fényes zselé
    k = len(P); c = P.mean(0); V, F = [S(*c, z0 - domb)], []; n = 26
    for j in range(1, n + 1):
        t = j / n
        for i, p in enumerate(P): x = c + (p - c) * t; h = -domb * (1 - t ** 6) + .8 * math.sin(x[0] * .16) * math.sin(x[1] * .19) * (1 - t ** 4); V.append(S(x[0], x[1], z0 + h))
    for i in range(k): F.append((0, 1 + i, 1 + (i + 1) % k))
    for j in range(n - 1):
        for i in range(k): a, b = 1 + j * k + i, 1 + j * k + (i + 1) % k; F.append((a, a + k, b + k, b))
    return ob(nev, V, F, any)
AL = zart(bezier('M155 52C235 46 300 104 292 190C286 280 226 346 146 338C66 332 22 268 26 186C30 108 80 58 155 52Z', 30)); c0 = AL.mean(0)
# --- állati sejt ---
hs = An('hartya', '#e0705c', erdes=.28, sss=.5, sssr=(.10, .03, .02), coat=.4); hp = An('hperem', '#d9553f', erdes=.25, sss=.4, sssr=(.08, .02, .015), coat=.6); hp.dudor(hp.zaj(42, 3), .4, .01)
pl = An('plazma', '#f9c9b4', erdes=.22, sss=.14, sssr=(.10, .05, .03), coat=.7); z = pl.zaj(3.2, 6, .6, .8); pl.szinez(pl.rampa(z, [(.32, '#ef9f88'), (.52, '#f9c3ad'), (.70, '#ffdccb')])); pl.dudor(pl.zaj(26, 4), .10, .01)
tal('hartyaA', AL, 95, hs, None, 9, hp); gel('plazmaA', c0 + (AL - c0) * .985, 0, pl, 3, 4)
# --- növényi sejt ---
def lekerek(x0, y0, x1, y1, r, n=14):
    P = []
    for cx, cy, a in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for i in range(n + 1): q = math.radians(a + 90 * i / n); P.append((cx + r * math.cos(q), cy + r * math.sin(q)))
    return zart(P, 260)
FK, FB, HB = lekerek(342, 46, 622, 346, 30), lekerek(356, 60, 608, 332, 22), lekerek(363, 67, 601, 325, 18)
fl = An('fal', '#7fae47', erdes=.55, sss=.3, sssr=(.04, .06, .02)); z = fl.zaj(9, 8, .65); fl.szinez(fl.rampa(z, [(.3, '#5d8a2e'), (.55, '#86b54c'), (.75, '#a9cf6d')])); fl.dudor(fl.zaj(30, 5), .5, .015)
def gyuru(nev, A, B, z0, z1, any, kerek=2.5):   # keret: külső A, belső B körvonal között, lekerekített éllel
    k = len(A); V, F = [], []; prof = [(0, z1), (0, z0 + kerek), (.12, z0 + .6), (.3, z0), (.7, z0), (.88, z0 + .6), (1, z0 + kerek), (1, z1)]
    for t, zz in prof:
        for a, b in zip(A, B): p = a + (b - a) * t; V.append(S(p[0], p[1], zz))
    for j in range(len(prof) - 1):
        for i in range(k): a, b = j * k + i, j * k + (i + 1) % k; F.append((a, a + k, b + k, b))
    return ob(nev, V, F, any)
gyuru('falN', FK, FB, -16, 60, fl); hn = An('hartyaN', '#f0b85a', erdes=.28, sss=.5, sssr=(.08, .05, .02), coat=.5); gyuru('hartyaN', FB, HB, -9, 60, hn, 2)
pn = An('plazmaN', '#dff0b8', erdes=.22, sss=.14, sssr=(.05, .08, .03), coat=.7); z = pn.zaj(3.2, 6, .6, .8); pn.szinez(pn.rampa(z, [(.32, '#b6d97c'), (.52, '#d8edab'), (.70, '#eef7cf')])); pn.dudor(pn.zaj(26, 4), .10, .01); gel('plazmaN', HB, 0, pn, 4, 4)
# --- sejtmag: félbevágott, kettős hártyájú gömb, benne magvacska és fonalak ---
def sejtmag(cx, cy, r, jel):
    k1 = An('mk' + jel, '#8a5fd0', erdes=.3, sss=.4, sssr=(.05, .02, .08), coat=.5); vb = k1.zaj(16, 3, .5); k1.dudor(vb, .5, .02); k2 = An('mb' + jel, '#b99af0', erdes=.35, sss=.25, sssr=(.10, .05, .16), coat=.3); z = k2.zaj(9, 7, .65, 1.4); k2.szinez(k2.rampa(z, [(.34, '#8e67d6'), (.52, '#bfa2f2'), (.70, '#e3d5fd')]))
    a = np.linspace(0, 2 * np.pi, 90, endpoint=False); P = np.stack([cx + r * np.cos(a), cy + r * np.sin(a)], -1); o = tal('mag' + jel, P, r * 1.0, k1, None, 3.4, k1); o.location.y = -.10; g = gel('magg' + jel, P, 0, k2, -8, 3); 
    n = An('mv' + jel, '#4e2a93', erdes=.35, sss=.4, sssr=(.03, .01, .05), coat=.4); n.dudor(n.zaj(30, 4), .4, .01); gomb(S(cx - r * .18, cy + r * .12, -12), r * .0032, n, 'magn' + jel, 4)
    sz = An('msz' + jel, '#6a3fb5', erdes=.4, sss=.3)
    for i in range(9): q0 = rng.uniform(0, 6.28); rr = r * rng.uniform(.45, .75); L = [S(cx + rr * math.cos(q0 + t * .24) + 3 * math.sin(t * 2.1 + i), cy + rr * math.sin(q0 + t * .24) + 3 * math.cos(t * 1.7 + i), -11.5) for t in range(7)]; cso(L, .011, sz, nev='magf' + jel)
sejtmag(150, 190, 40, 'A'); sejtmag(410, 112, 34, 'N')
# --- mitokondrium: félbevágott kapszula redős belső hártyával ---
def mito(cx, cy, fok, jel, s=1.):
    q = math.radians(fok); T = lambda u, v: (cx + (u * math.cos(q) - v * math.sin(q)) * s, cy + (u * math.sin(q) + v * math.cos(q)) * s); a = np.linspace(0, 2 * np.pi, 80, endpoint=False); L, B = 27, 14
    P = np.array([T(np.sign(math.cos(t)) * abs(math.cos(t)) ** .78 * L, np.sign(math.sin(t)) * abs(math.sin(t)) ** .9 * B) for t in a]); k = An('mt', '#f0803a', erdes=.3, sss=.5, sssr=(.08, .03, .01), coat=.5); b = An('mtb', '#ffc58e', erdes=.35, sss=.25, sssr=(.12, .06, .03), coat=.3); red = An('mtr', '#d9591c', erdes=.3, sss=.4, sssr=(.05, .02, .01), coat=.5)
    o = tal('mito' + jel, P, 13 * s, k, None, 2.6 * s, k); o.location.y = -.085; gel('mitog' + jel, P, 0, b, -7.5, 1.6); xs = np.linspace(-20, 20, 60); h = [np.interp(abs(x), [0, 14, 20], [9.6, 8.6, 4.5]) for x in xs]; pts = [S(*T(x, hh * math.sin(x * .92) * 1.0), -10.2) for x, hh in zip(xs, h)]; cso(pts, .0165 * s, red, nev='mitor' + jel)
for i, (x, y, f) in enumerate(((82, 140, -25), (232, 150, 40), (108, 282, 15), (228, 268, -30))): mito(x, y, f, 'A%d' % i)
for i, (x, y, f) in enumerate(((490, 90, 8), (576, 182, 84), (556, 304, -14))): mito(x, y, f, 'N%d' % i, .92)
# --- színtest: félbevágott lencse, benne zöld korongoszlopok (gránumok) ---
def szintest(cx, cy, fok, jel, s=1.):
    q = math.radians(fok); T = lambda u, v: (cx + (u * math.cos(q) - v * math.sin(q)) * s, cy + (u * math.sin(q) + v * math.cos(q)) * s); a = np.linspace(0, 2 * np.pi, 80, endpoint=False); P = np.array([T(24.5 * math.cos(t), 13.5 * math.sin(t)) for t in a]); k = An('kl', '#4fa53a', erdes=.3, sss=.4, sssr=(.03, .07, .01), coat=.5); b = An('klb', '#b5e58a', erdes=.35, sss=.25, sssr=(.06, .14, .03), coat=.3); g = An('klg', '#2b7d22', erdes=.32, sss=.3, sssr=(.02, .05, .01), coat=.6)
    o = tal('klor' + jel, P, 12 * s, k, None, 2.2 * s, k); o.location.y = -.085; gel('klorg' + jel, P, 0, b, -7.5, 1.4)
    for u, n in ((-14, 3), (-5, 4), (5, 4), (14, 3)):
        for i in range(n):
            v = (i - (n - 1) / 2) * 4.0; p = T(u, v); bpy.ops.mesh.primitive_cylinder_add(vertices=26, radius=.036 * s, depth=.026 * s, location=S(p[0], p[1], -10.5)); o = bpy.context.object; o.name = 'klork' + jel; o.rotation_euler = (0, q, 0); bv = o.modifiers.new('b', 'BEVEL'); bv.width = .008; bv.segments = 3; bpy.ops.object.shade_smooth(); o.data.materials.append(g.m)
for i, (x, y, f) in enumerate(((560, 98, 20), (392, 294, -30), (498, 312, 4), (585, 258, 80), (381, 206, 90))): szintest(x, y, f, 'N%d' % i)
# --- sejtnedvüreg: nagy, áttetsző vízzsák ---
VK = zart(bezier('M430 128C500 104 556 134 562 196C568 258 520 294 462 286C414 278 402 240 406 196C409 162 406 138 430 128Z', 30)); vk = An('vak', '#8fd0f2', erdes=.10, sss=.18, sssr=(.03, .06, .10), coat=1.); z = vk.zaj(1.7, 4, .5, .6); vk.szinez(vk.rampa(z, [(.3, '#69b8e6'), (.55, '#a5dcf7'), (.75, '#d8f2ff')])); gel('vakuolum', VK, 0, vk, 0, 17); pr = An('vakp', '#4d9fd1', erdes=.2, coat=.8, sss=.3); cso([S(p[0], p[1], -1) for p in VK[::4]], .022, pr, zart=True, nev='vakuolump')
# --- apróságok: endoplazmatikus hártyák, Golgi, riboszómák (nem kérdezzük, csak élethűbb) ---
er = An('er', '#f2968a', erdes=.3, sss=.6, sssr=(.08, .03, .02), coat=.4); ern = An('ern', '#b8d98a', erdes=.3, sss=.6, sssr=(.05, .08, .02), coat=.4)
for j in range(4): R = 50 + j * 7.5; cso([S(150 + R * math.cos(q) + 2.2 * math.sin(q * 9 + j), 190 + R * math.sin(q) + 2.2 * math.cos(q * 8 + j), -3) for q in np.linspace(2.3, 4.0 - j * .08, 26)], .019, er, nev='x_er')
for j in range(3): R = 44 + j * 6.5; cso([S(410 + R * math.cos(q) + 1.8 * math.sin(q * 9 + j), 112 + R * math.sin(q) + 1.8 * math.cos(q * 8 + j), -3) for q in np.linspace(-.5, .75 - j * .1, 22)], .016, ern, nev='x_ern')
go = An('go', '#e9b94e', erdes=.3, sss=.5, sssr=(.08, .05, .02), coat=.5)
for j in range(5): cso([S(196 + u, 226 + j * 6 + (u / 24) ** 2 * 7, -4) for u in np.linspace(-20 + j * 1.5, 20 - j * 1.5, 14)], .021, go, nev='x_go')
for i in range(7): gomb(S(196 + rng.uniform(-28, 28), 222 + rng.uniform(-6, 40), -5), rng.uniform(.018, .030), go, 'x_gog', 3)
rb = An('rib', '#c0503c', erdes=.4); rbn = An('ribn', '#7ba046', erdes=.4)
def benne(P, x, y): import cv2; return cv2.pointPolygonTest(P.astype(np.float32).reshape(-1, 1, 2), (float(x), float(y)), True)
for i in range(150):
    x, y = rng.uniform(30, 290), rng.uniform(55, 335)
    if benne(AL, x, y) > 14 and math.hypot(x - 150, y - 190) > 46: gomb(S(x, y, -.6), rng.uniform(.011, .018), rb, 'x_rib', 2)
for i in range(110):
    x, y = rng.uniform(366, 598), rng.uniform(70, 322)
    if benne(HB, x, y) > 6 and benne(VK, x, y) < -4 and math.hypot(x - 410, y - 112) > 40: gomb(S(x, y, -.2), rng.uniform(.010, .016), rbn, 'x_ribn', 2)
feny((-1.0, -7, 1.6), (3.0, 0, -1.9), 3.2, 420, (1, .97, .92)); feny((8.5, -5, .5), (3.6, 0, -2.2), 4.0, 150, (.86, .93, 1)); feny((3, -3, -6.5), (3, 0, -2), 4, 60, (1, .9, .85)); nap((.45, .75, -.60), 1.1, (1, .97, .92), 14)
ment('/tmp/blk/ki/sejt.png')
print(maszk('/tmp/blk/ki/sejt_id.png', {'hartyaA': 'hartyaa', 'plazmaA': 'plazmaa', 'falN': 'faln', 'hartyaN': 'hartyan', 'plazmaN': 'plazman', 'magA': 'maga', 'maggA': 'maga', 'magnA': 'maga', 'magfA': 'maga', 'magN': 'magn', 'maggN': 'magn', 'magnN': 'magn', 'magfN': 'magn', 'mitoA': 'mitoa', 'mitogA': 'mitoa', 'mitorA': 'mitoa', 'mitoN': 'miton', 'mitogN': 'miton', 'mitorN': 'miton', 'klor': 'klorn', 'vakuolum': 'vakuolumn'}))
