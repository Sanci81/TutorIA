# A Föld belseje: valódi műholdkép (NASA Blue Marble, közkincs), kivágott cikk, rétegek
import sys; sys.path.insert(0, '/tmp/blk'); from seged import *
import cv2
T = '/tmp/npmk/package/example/img/'; mag = float(sys.argv[1]) if len(sys.argv) > 1 else 2; W, H = 330, 340
sc = uj(W, H, mag, 96, vilag=(.55, .68, 1.0), ero=.14); C = np.array(S(165, 172)); R = 1.40
# a vetesi felulet kepe: sugar + szog → szin (sajat festes)
def metszet(ut, N=1400):
    rng = np.random.default_rng(5); y, x = np.mgrid[0:N, 0:N]; X = (x + .5) / N * 1.02; Y = ((y + .5) / N - .5) * 2.04; r = np.hypot(X, Y); a = np.arctan2(Y, X)
    def zaj(sk, s=1): k = rng.normal(size=(max(2, int(N / sk)),) * 2).astype(np.float32); k = cv2.GaussianBlur(k, (0, 0), 1.0); k = cv2.resize(k / k.std(), (N, N), interpolation=cv2.INTER_CUBIC); return k
    n1 = zaj(90) * .5 + zaj(40) * .3 + zaj(16) * .2; n2 = zaj(7) * .5 + zaj(3) * .5; K = np.zeros((N, N, 3), np.float32)
    # aramlo kopeny: konvekcios cellak
    cel = np.sin(a * 9 + n1 * 1.1) * np.sin((r - .545) / .41 * np.pi * 1.0 + n1 * .5); km = np.clip((r - .545) / .41, 0, 1)[..., None]
    kop = np.array([255, 128, 38.]) * (1 - km) + np.array([150, 38, 16.]) * km; kop = kop * (1 + .13 * cel + .10 * n1 + .05 * n2)[..., None]
    kk = np.clip((r - .20) / .345, 0, 1)[..., None]; kul = np.array([255, 226, 96.]) * (1 - kk) + np.array([255, 150, 30.]) * kk; hull = np.sin(r * 46 + n1 * 2.6 + np.sin(a * 5) * 1.6); kul = kul * (1 + .085 * hull + .05 * n1)[..., None]
    bel = np.array([255, 250, 214.]) * (1 + .02 * n2)[..., None]; ker = np.array([112, 74, 48.]) * (1 + .20 * n2 + .10 * n1)[..., None]
    K[:] = ker; m = r < .957 + .004 * n1; K[m] = kop[m]; m = r < .545; K[m] = kul[m]; m = r < .20; K[m] = bel[m]
    for h, v in ((.957, .010), (.545, .008), (.20, .006)): K *= (1 - .45 * np.exp(-((r - h) / v) ** 2))[..., None]
    cv2.imwrite(ut, np.clip(K, 0, 255).astype(np.uint8)[..., ::-1])
metszet('/tmp/blk/ki/metszet.png')
def fv(la, fi, r): return (r * math.cos(la) * math.sin(fi), -r * math.cos(la) * math.cos(fi), r * math.sin(la))   # fi: 0 = a kamera fele, + jobbra
A0, A1 = math.radians(-8), math.radians(100)       # a kivagott cikk ket hatara (a kamerahoz kepest)
E0 = Euler((math.radians(16), 0, 0)).to_matrix()     # kicsit felenk dontve
def hely(p): return tuple(C + np.array(E0 @ Vector(p)))
HOSSZ = math.radians(97)     # melyik foldrajzi hosszusag nez a kamera fele a cikk bal szelenel
def gombhej(nev, r, any, a0, a1, n=220, k=130):   # gombfelulet a1→a0+2pi kozott
    V, F, U = [], [], []; f0, f1 = a1, a0 + 2 * math.pi
    for j in range(k + 1):
        la = -math.pi / 2 + math.pi * j / k
        for i in range(n + 1): fi = f0 + (f1 - f0) * i / n; V.append(hely(fv(la, fi, r))); lo = (fi + HOSSZ - math.radians(40)); U.append(((lo / (2 * math.pi) + .5), j / k))
    for j in range(k):
        for i in range(n): q = j * (n + 1) + i; F.append((q, q + 1, q + n + 2, q + n + 1))
    return ob(nev, V, F, any, uv=U)
def lap(nev, r0, r1, fi, any, n=120, k=40, tukor=False):   # vagott felulet: fel korgyuru
    V, F, U = [], [], []
    for j in range(k + 1):
        r = r0 + (r1 - r0) * j / k
        for i in range(n + 1): la = -math.pi / 2 + math.pi * i / n; V.append(hely(fv(la, fi, r * R))); U.append((r * math.cos(la) / 1.02, 1 - (r * math.sin(la) / 2.04 + .5)))
    for j in range(k):
        for i in range(n): q = j * (n + 1) + i; F.append((q, q + 1, q + n + 2, q + n + 1))
    return ob(nev, V, F, any, uv=U)
fel = An('felszin', erdes=.62, fenye=.25); tx = fel.kep(T + 'earth-blue-marble.jpg', cel=None); hs = fel.n.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = 1.18; hs.inputs['Value'].default_value = 1.9; fel.kot(tx.outputs[0], hs.inputs['Color']); fel.szinez(hs.outputs[0]); tp = fel.kep(T + 'earth-topology.png', szinter='Non-Color', cel=None); fel.dudor(tp.outputs[0], .55, .035); wt = fel.kep(T + 'earth-water.png', szinter='Non-Color', cel=None); mr = fel.n.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = .85; mr.inputs['To Max'].default_value = .46; fel.kot(wt.outputs[0], mr.inputs['Value']); fel.kot(mr.outputs[0], fel.p.inputs['Roughness'])
me = [An('m%d' % i, erdes=.75, fenye=.12) for i in range(3)]
for m, e in zip(me, (.02, .62, 1.0)): t = m.kep('/tmp/blk/ki/metszet.png'); m.kot(t.outputs[0], m.p.inputs['Emission Color']); m.p.inputs['Emission Strength'].default_value = e
mk = An('mk', erdes=.8, fenye=.1); t = mk.kep('/tmp/blk/ki/metszet.png'); mk.kot(t.outputs[0], mk.p.inputs['Emission Color']); mk.p.inputs['Emission Strength'].default_value = .30
D = math.radians
gombhej('felszin', R, fel, A0, A1)
for fi, s in ((A0, 1), (A1, -1)):
    lap('kereg%d' % s, .957, 1.0, fi, me[0]); lap('kopeny%d' % s, .545, .957, fi - s * D(0), mk); lap('kulso%d' % s, .20, .545, fi + s * D(4), me[1]); lap('kopenyb%d' % s, .5449, .5451, fi, mk)
    # a kulso mag kicsit kijjebb all: gombhej a kopeny es a mag kozott
def szelet(nev, r, a, b, any, n=60, k=90):
    V, F, U = [], [], []
    for j in range(k + 1):
        la = -math.pi / 2 + math.pi * j / k
        for i in range(n + 1): V.append(hely(fv(la, a + (b - a) * i / n, r * R))); U.append((.545 * math.cos(la) / 1.02 * .995, 1 - (.545 * math.sin(la) / 2.04 + .5)))
    for j in range(k):
        for i in range(n): q = j * (n + 1) + i; F.append((q, q + 1, q + n + 2, q + n + 1))
    return ob(nev, V, F, any, uv=U)
szelet('kulsoh1', .545, A0, A0 + D(4), me[1], 8); szelet('kulsoh2', .545, A1 - D(4), A1, me[1], 8)
bm = An('belso', '#fff6cf', erdes=.6, izz='#ffeaa0', izze=1.15); gomb(tuple(C), .205 * R, bm, 'belso', 5)
# felhok + legkor
f = An('felho', '#ffffff', erdes=.95, fenye=.05); n = f.zaj(1.9, 9, .62, 1.1); r = f.rampa(n, [(.50, '#000000'), (.66, '#ffffff')]); f.kot(r, f.p.inputs['Alpha']); o = gombhej('x_felho', R * 1.010, f, A0, A1)
nap((.62, .72, -.55), 3.6, (1, .96, .90), 2); feny((C[0] + 1.2, -5, C[2] + 1.0), tuple(C), 2.5, 46, (1, .93, .84)); feny((C[0] - 3, 1.5, C[2] + 2.5), tuple(C), 2, 90, (.55, .75, 1))
l = bpy.data.lights.new('mag', 'POINT'); l.energy = 9; l.color = (1, .62, .25); l.shadow_soft_size = .25; q = bpy.data.objects.new('mag', l); sc.collection.objects.link(q); q.location = hely(fv(0, (A0 + A1) / 2, .48 * R))
ment('/tmp/blk/ki/fold.png'); print(maszk('/tmp/blk/ki/fold_id.png', {'felszin': 'kereg', 'kereg': 'kereg', 'kopeny': 'kopeny', 'kulso': 'kulso', 'belso': 'belso'}))
