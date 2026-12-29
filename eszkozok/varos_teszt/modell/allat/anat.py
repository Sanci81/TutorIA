# TutorIA Island (1232o): állatok valódi testprofilból. A test, a nyak és a láb görbe mentén futó, ellipszis keresztmetszetű cső (külön felső/alsó sugár), a szín csúcsonként festett (átmenetek, foltok, árnyék), a szőr hossza is csúcsonként megy a játékba (bunda).
import json, base64, numpy as np, time, sys
from allat_modell import M, KI
from scipy.interpolate import PchipInterpolator as PC
from scipy.ndimage import map_coordinates
from skimage.measure import marching_cubes
import fast_simplification as fs
MAPPA = '/tmp/sz/modell3/'
def b6(a, t): return base64.b64encode(np.ascontiguousarray(a.astype(t)).tobytes()).decode()
def sima(a, b, x): x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
def szn(h): h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float) / 255
def _h(i, j, k): s = np.sin(i * 127.1 + j * 311.7 + k * 74.7) * 43758.5453; return s - np.floor(s)
def zaj(P, f, e=(0, 0, 0)):
    q = P * np.asarray(f, float) + np.asarray(e, float); i = np.floor(q); t = q - i; t = t * t * (3 - 2 * t); r = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): r = r + _h(i[:, 0] + a, i[:, 1] + b, i[:, 2] + c) * (t[:, 0] if a else 1 - t[:, 0]) * (t[:, 1] if b else 1 - t[:, 1]) * (t[:, 2] if c else 1 - t[:, 2])
    return r
class A(M):
    tr = None; hr = ('fej', 'orr', 'szemher', 'szem', 'fulh', 'fulb', 'ful', 'pofa', 'all', 'bajusz', 'ajak', 'agancs', 'szarv', 'csor', 'csora', 'viasz', 'szkor', 'arc', 'szakall')
    def T_(s, c): return tuple(c) if s.tr is None else tuple(np.array(s.tr[1]) + s.tr[2] * (np.array(c, float) - np.array(s.tr[0])))
    def Ti(s, P): return P if s.tr is None else np.array(s.tr[0]) + (P - np.array(s.tr[1])) / s.tr[2]
    def e(s, c, r, sz, k=.05, t=False, forg=None, ki=False):
        q = 1 if s.tr is None else s.tr[2]; M.e(s, s.T_(c), tuple(np.array(r, float) * q), sz, k * q, t, forg, ki)
    def r(s, a, b, r1, r2, sz, k=.05, t=False, ki=False): q = 1 if s.tr is None else s.tr[2]; M.r(s, s.T_(a), s.T_(b), r1 * q, r2 * q, sz, k * q, t, ki)
    def cso(s, pts, W, H, c, k=.03, t=False, H2=None, n=10, veg=(1, 1)):   # pts: középvonal; W: fél szélesség (x), H: sugár a görbe „felső” oldalán, H2: az alsón
        if s.tr is not None: q_ = s.tr[2]; pts = [s.T_(p) for p in pts]; W = np.asarray(W, float) * q_; H = np.asarray(H, float) * q_; H2 = None if H2 is None else np.asarray(H2, float) * q_; k *= q_
        P = np.array(pts, float); m = len(P); u = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; N = (m - 1) * n + 1; q = np.linspace(0, u[-1], N); I = lambda v: PC(u, np.asarray(v, float))(q); C = np.stack([I(P[:, i]) for i in range(3)], -1); w = I(np.broadcast_to(W, m)); h = I(np.broadcast_to(H, m)); h2 = h if H2 is None else I(np.broadcast_to(H2, m)); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); L = np.gradient(q); dw, dh, dh2 = np.gradient(w, q), np.gradient(h, q), np.gradient(h2, q)
        X = np.array([1., 0, 0]) - T * T[:, :1]; X /= np.linalg.norm(X, axis=1, keepdims=True) + 1e-9; U = np.cross(T, X); R = np.maximum(w, np.maximum(h, h2)).max(); lo, hi = C.min(0) - R, C.max(0) + R
        def f(G):
            sh = G.shape[:-1]; G = G.reshape(-1, 3).astype(np.float32); D = np.full(len(G), 9., np.float32)
            for j in range(N):
                v = G - C[j].astype(np.float32); r = max(w[j], h[j], h2[j]) + k + 4 * s.h; j0 = np.nonzero((np.abs(v[:, 0]) < r) & (np.abs(v[:, 1]) < r) & (np.abs(v[:, 2]) < r))[0]
                if not len(j0): continue
                v = v[j0]; a = v @ T[j].astype(np.float32); x = v @ X[j].astype(np.float32); y = v @ U[j].astype(np.float32); g = L[j] * .5; ac = np.clip(a, -g if j else 0, g if j < N - 1 else 0); ww = np.maximum(w[j] + dw[j] * ac, 1e-3); hh = np.where(y > 0, h[j] + dh[j] * ac, h2[j] + dh2[j] * ac); hh = np.maximum(hh, 1e-3)
                rr = np.sqrt(x * x + y * y) + 1e-6; e = np.sqrt((x / ww) ** 2 + (y / hh) ** 2) + 1e-6; d = rr * (1 - 1 / e); lap = np.minimum(ww, hh); d = np.where(e < .3, -lap * (1 - e), d); b = np.abs(a - ac)
                if j in (0, N - 1): z = b / np.maximum(lap * 1.0, 1e-3) * (1 if j else 1); q3 = np.sqrt(e * e + z * z) ; d = np.where(b > 0, (q3 - 1) * lap, d)
                else: d = np.where(b > 0, np.sqrt(np.maximum(d, 0) ** 2 + b * b) + np.minimum(d, 0), d)
                D[j0] = np.minimum(D[j0], d)
            return D.reshape(sh)
        s.rak(f, lo, hi, c, k, t)
    def vegez(s, db, nev, fest, arc=None, ao=1.0, ki=True, fejr=None, telit=.84, szalak=(), toll=None):   # fejr: (középpont, sugár, szorzó) – a fej sűrűbb hálót kap
          # fest(P, N, reg, z) → (szín n×3, szőrhossz m)
        if s.tr is not None:
            q_ = s.tr[2]; T2 = lambda z, y: [float(s.T_((0, y, z))[2]), float(s.T_((0, y, z))[1])]
            if arc:
                arc = dict(arc); arc['szem'] = [*map(float, s.T_(arc['szem'][:3])), arc['szem'][3] * q_]; arc['szaj'] = [T2(z, y) for z, y in arc.get('szaj') or []]; arc['lyuk'] = [[*map(float, s.T_(l[:3])), l[3] * q_] for l in arc.get('lyuk') or []]; arc['sv'] *= q_
                if arc.get('szajx'): arc['szajx'] = [[x * q_, float(s.T_((0, y, 0))[1])] for x, y in arc['szajx']]; arc['sz_z'] = float(s.T_((0, 0, arc['sz_z']))[2])
                if arc.get('orr'): arc['orr'] = [*map(float, s.T_(arc['orr'][:3])), *[v * q_ for v in arc['orr'][3:]]]
            if fejr: fejr = (s.T_(fejr[0]), fejr[1] * q_, fejr[2])
            szalak = [([s.T_(p) for p in S_], v * q_) for S_, v in szalak]; f0_ = fest
            def fest(P, N, reg): P2 = P.copy(); j = np.isin(reg, s.hr); P2[j] = s.Ti(P[j]); return f0_(P2, N, reg)
        v, f, _, _ = marching_cubes(s.D, 0, spacing=(s.h,) * 3); f = f[:, ::-1]
        import scipy.sparse as sp, scipy.sparse.csgraph as cg
        g = sp.coo_matrix((np.ones(len(f) * 2), (np.r_[f[:, 0], f[:, 1]], np.r_[f[:, 1], f[:, 2]])), shape=(len(v),) * 2); _, lab = cg.connected_components(g, False); db0 = np.bincount(lab); jo = db0[lab[f[:, 0]]] > 40; f = f[jo]
        
        if fejr:
            C0, a0, g0 = (np.array(fejr[0]) - s.o), fejr[1], fejr[2]; d = v - C0; r = np.linalg.norm(d, axis=1, keepdims=True) + 1e-9; v = C0 + d / r * np.where(r < a0, r * g0, r + a0 * (g0 - 1))
        v2, f2 = fs.simplify(v.astype(np.float32), f.astype(np.int32), max(0, 1 - db / len(f)), agg=2); hasz = np.unique(f2); at = np.full(len(v2), -1); at[hasz] = np.arange(len(hasz)); v2, f2 = v2[hasz].astype(float), at[f2]
        if fejr: d = v2 - C0; r = np.linalg.norm(d, axis=1, keepdims=True) + 1e-9; v2 = C0 + d / r * np.where(r < a0 * g0, r / g0, r - a0 * (g0 - 1))
        q = (v2 / s.h).T; mc = lambda d: map_coordinates(s.D, q + d, order=1, mode='nearest')
        n = np.stack([mc(np.eye(3)[i][:, None] * 1.2) - mc(-np.eye(3)[i][:, None] * 1.2) for i in range(3)], -1); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9; v2 = v2 - n * np.clip(mc(np.zeros((3, 1))), -s.h, s.h)[:, None]; q = (v2 / s.h).T; qi = np.clip(np.round(q).astype(int), 0, np.array(s.D.shape)[:, None] - 1); reg = np.array(s.pal, object)[s.R[qi[0], qi[1], qi[2]]]; P = v2 + s.o
        arny = np.ones(len(P))
        for r, e_ in ((.012, .20), (.03, .24), (.07, .26), (.15, .26)): arny *= 1 - e_ * ao * (1 - np.clip(mc(n.T * r / s.h) / r, 0, 1))
        if arc and arc.get('szem'):   # valódi szemgolyó, hogy a festett szivárvány éles legyen
            r = arc['szem'][3] * 1.015; a_, b_ = 14, 10; th = np.linspace(0, np.pi, b_ + 1); ph = np.linspace(0, 2 * np.pi, a_, endpoint=False); g = np.array([(0, 1, 0)] + [(np.sin(t) * np.cos(o), np.cos(t), np.sin(t) * np.sin(o)) for t in th[1:-1] for o in ph] + [(0, -1, 0)]); e = len(g) - 1; fc = [(0, 1 + (i + 1) % a_, 1 + i) for i in range(a_)] + [(e, 1 + (b_ - 2) * a_ + i, 1 + (b_ - 2) * a_ + (i + 1) % a_) for i in range(a_)]
            for j in range(b_ - 2):
                for i in range(a_): X, Y = 1 + j * a_ + i, 1 + j * a_ + (i + 1) % a_; fc += [(X, Y, X + a_), (Y, Y + a_, X + a_)]
            for sg in (1, -1): f2 = np.r_[f2, np.array(fc) + len(P)]; P = np.r_[P, g * r + np.array(arc['szem'][:3]) * (sg, 1, 1)]; n = np.r_[n, g]; reg = np.r_[reg, np.array(['szem'] * len(g), object)]; arny = np.r_[arny, np.ones(len(g))]
        for S_, sz_v in szalak:   # vékony szálak (bajusz): kétoldalas, elhegyesedő szalagok
            S_ = np.array(S_, float); U_ = PC(np.linspace(0, 1, len(S_)), S_)(np.linspace(0, 1, 7))
            for sg in (1, -1):
                Q = U_ * (sg, 1, 1); wv = np.array([0, 1., .3]); wv = wv / np.linalg.norm(wv); th = sz_v * np.linspace(1, .15, 7)[:, None]; V_ = np.stack([Q - wv * th, Q + wv * th], 1).reshape(-1, 3); fc = []
                for i in range(6): a = 2 * i; fc += [(a, a + 1, a + 2), (a + 1, a + 3, a + 2), (a, a + 2, a + 1), (a + 1, a + 2, a + 3)]
                f2 = np.r_[f2, np.array(fc) + len(P)]; P = np.r_[P, V_]; n = np.r_[n, np.tile((0, .6, .8), (len(V_), 1))]; reg = np.r_[reg, np.array(['bajusz'] * len(V_), object)]; arny = np.r_[arny, np.ones(len(V_))]
        TV = None
        if toll:
            L_ = toll(P, n, reg); TV = []; P0_, N0_ = P.copy(), n.copy(); ol = np.nonzero((P0_[:, 0] > .004) & (N0_[:, 0] > .12))[0]; sn = [q for q in L_ if q.get('t') and not q.get('szabad')]
            for i_, q in enumerate(sn):   # a szárny- és takarótollak a test felszínéről indulnak, felül a felső sor
                b = np.array(q['b'], float); j = ol[np.argmin((P0_[ol, 1] - b[1]) ** 2 + (P0_[ol, 2] - b[2]) ** 2)]; nn = N0_[j]; d = np.array(q['d'], float); d = d - nn * (d @ nn); d /= np.linalg.norm(d); q['b'] = P0_[j] + nn * (.0015 + q['W'] * .45 * (1 - i_ / len(sn))); q['d'] = d + nn * .05; q['n'] = nn
            t5 = np.array([0, .28, .55, .80, 1.]); sz5 = np.array([.45, .92, 1., .78, .16])
            for q in L_:
                for sg in ((1, -1) if q.get('t') else (1,)):
                    k = np.array([sg, 1, 1.]); b, d, nn = np.array(q['b'], float) * k, np.array(q['d'], float) * k, np.array(q['n'], float) * k; d /= np.linalg.norm(d) + 1e-9; nn = nn - d * (nn @ d); nn /= np.linalg.norm(nn) + 1e-9; o = np.cross(d, nn); iv = q.get('iv', .15); V_, NV, CV = [], [], []; cb, cv = szn(q['c']), szn(q.get('v', q['c'])); hat = q.get('hatar', .6)
                    for t, w in zip(t5, sz5):
                        kz = b + d * q['L'] * t - nn * q['L'] * iv * t * t + nn * .002
                        for u in (-1, 0, 1): V_.append(kz + o * u * q['W'] * w - nn * abs(u) * q['W'] * .22); NV.append(nn + o * u * .45 + d * iv * t * .8); m_ = float(sima(hat - .15, hat + .15, t)); CV.append((cb * (1 - m_) + cv * m_) * (.62 + .42 * t if u else .52 + .30 * t) * q.get('f', 1.))
                    fc = []
                    for i in range(4):
                        for u in (0, 1): a = i * 3 + u; fc += [(a, a + 3, a + 1), (a + 1, a + 3, a + 4)]
                    fc = np.array(fc); V_ = np.array(V_); fn_ = np.cross(V_[fc[0, 1]] - V_[fc[0, 0]], V_[fc[0, 2]] - V_[fc[0, 0]]); fc = fc if fn_ @ nn > 0 else fc[:, ::-1]
                    if q.get('kk'): fc = np.r_[fc, fc[:, ::-1]]
                    f2 = np.r_[f2, fc + len(P)]; NV = np.array(NV); NV /= np.linalg.norm(NV, axis=1, keepdims=True); TV.append((len(P), np.array(CV))); P = np.r_[P, V_]; n = np.r_[n, NV]; reg = np.r_[reg, np.array(['toll'] * 15, object)]; arny = np.r_[arny, np.ones(15)]
        c, l = fest(P, n, reg)
        if TV: l = np.array(np.broadcast_to(l, len(P))); [(c.__setitem__(slice(i, i + 15), cv), l.__setitem__(slice(i, i + 15), 0)) for i, cv in TV]
        sz_ = c @ np.array([.30, .59, .11]); c = np.clip((sz_[:, None] + (c - sz_[:, None]) * telit) * arny[:, None], 0, 1); l = np.broadcast_to(l, len(P)); lm = max(float(np.max(l)), 1e-4); mx = float(np.abs(P).max()); fn = np.cross(P[f2[:, 1]] - P[f2[:, 0]], P[f2[:, 2]] - P[f2[:, 0]]); rossz = ((fn * n[f2].mean(1)).sum(1) < 0) & (~np.isin(reg[f2[:, 0]], ('bajusz', 'toll'))); f2[rossz] = f2[rossz][:, ::-1]
        fm_ = np.isin(reg, s.hr); D = dict(k=round(mx, 4), f=b6(fm_, '<u1'), tr=[list(map(float, q)) if hasattr(q, '__len__') else float(q) for q in (s.tr or ((0, 0, 0), (0, 0, 0), 1.))], p=b6(np.round(P / mx * 32000), '<i2'), i=b6(f2, '<u2'), c=b6(np.round(c * 255), '<u1'), l=b6(np.round(l / lm * 255), '<u1'), lm=round(lm, 4)); assert len(P) < 65500, len(P)
        if lm < .0012: D.pop('l'); D.pop('lm')
        if arc: D['arc'] = arc
        if ki: json.dump({nev: D}, open(MAPPA + 'a_%s.json' % nev, 'w'))
        print(nev, 'csúcs', len(P), 'háromszög', len(f2), 'KB', len(json.dumps(D)) // 1024, flush=True); return D
class Fest:
    def __init__(s, P, N, R, alap): s.P, s.N, s.R = P, N, R; s.x, s.y, s.z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; s.c = np.tile(szn(alap), (len(P), 1)); s.l = np.zeros(len(P))
    def on(s, szin, m): m = np.clip(np.asarray(m, float), 0, 1)[:, None]; s.c = s.c * (1 - m) + szn(szin) * m; return s
    def reg(s, nev, szin): j = s.R == nev; s.c[j] = szn(szin); s.l[j] = 0; return s
    def zaj(s, f, e=(0, 0, 0)): return zaj(s.P, f, e)
    def go(s, c, r): return np.sqrt(((s.x - c[0]) / r[0]) ** 2 + ((s.y - c[1]) / r[1]) ** 2 + ((s.z - c[2]) / r[2]) ** 2)   # ellipszoid-távolság (1 = a felszíne)
    def ho(s, h, m=1.): m = np.clip(np.asarray(m, float), 0, 1); s.l = s.l * (1 - m) + h * m; return s
    def tarka(s, e=.10, f=9): s.c *= (1 + (s.zaj(f) - .5) * e * 1.6 + (s.zaj((f * 5, f * 2.2, f * 1.4)) - .5) * e)[:, None]; return s
    def ki(s): return s.c, s.l
def szem(m, c, r, bor, lat=(.8, .1, .55), k=.010, v=1., melyen=.62, ki=None):   # a szemet a fej felszínéhez igazítja; visszaadja a helyét (a fej saját terében)
    c = np.array(c, float); g = np.array(ki if ki is not None else lat, float); g /= np.linalg.norm(g); T = np.arange(-.10, .10, .0005) * max(1, r / .012); Q = np.array([m.T_(q) for q in (c + T[:, None] * g)]); q_ = 1 if m.tr is None else m.tr[2]; d = map_coordinates(m.D, ((Q - m.o) / m.h).T, order=1, mode='nearest') / q_; jo = np.nonzero(d < -melyen * r)[0]; c = c + g * T[jo[-1]] if len(jo) else c
    m.e(tuple(c + g * r * .55), (r * 1.25, r * .95, r * 1.25), 'szemher', r * .5, True, None, True)
    g = np.array(lat, float); g /= np.linalg.norm(g); f = np.cross((0, 1, 0), g); f /= np.linalg.norm(f); u = np.cross(g, f); m.e(tuple(c), (r * .95,) * 3, 'szem', .001, True)
    for s, w in ((1, .80), (-1, .78)): p = [c + f * t * r * 1.20 + u * s * r * w * (1 - .62 * t * t) + g * r * (.62 - .34 * abs(t)) for t in (-1, -.5, 0, .5, 1)]; m.lanc([tuple(q) for q in p], [r * .12 * v, r * .20 * v, r * .24 * v, r * .20 * v, r * .12 * v], bor, k, True)
    return [round(float(q), 5) for q in c] + [r]
def mancs(m, x, z, c, d, k=1., karom=True, y=0):
    m.e((x, y + .030 * k, z + .012 * k), (.033 * k, .030 * k, .044 * k), c, .015 * k, True)
    for dx in (-.0245, -.0085, .0085, .0245):
        zz = z + (.046 if abs(dx) > .01 else .060) * k; m.e((x + dx * k, y + .021 * k, zz), (.0108 * k, .0185 * k, .022 * k), c, .004 * k, True)
        if karom: m.lanc([(x + dx * k, y + .022 * k, zz + .016 * k), (x + dx * k, y + .010 * k, zz + .030 * k)], [.0040 * k, .0013 * k], d, .002 * k, True)

def patak(m, x, z, k=1., nyul=1.):   # hasított pata: két hegyes köröm, hátul két kis csülök
    for dx in (-.0165, .0165): m.cso([(x + dx * k, .062 * k, z - .012 * k), (x + dx * k, .034 * k, z + .012 * k), (x + dx * .8 * k, .012 * k, z + .044 * k * nyul)], [.0165 * k, .0180 * k, .0085 * k], [.022 * k, .024 * k, .008 * k], 'pata', .004 * k, True)
    for dx in (-.014, .014): m.e((x + dx * k, .082 * k, z - .034 * k), (.007 * k, .012 * k, .008 * k), 'pata', .004 * k, True)
def lab(m, J, W, H, k=.03, c='test', H2=None): m.cso(J, W, H, c, k, True, H2)
def torzs(m, S, k=.03, c='test', b=1.):   # S: (z, hátvonal, hasvonal, fél szélesség)
    m.cso([(0, (q[1] + q[2]) / 2, q[0]) for q in S], [q[3] * b for q in S], [(q[1] - q[2]) / 2 for q in S], c, k)

def pontok(P, N, m, tav, mag=1):   # egymástól legalább `tav` méterre lévő pontok a maszkolt felületen (minden toll egy tüszőből nő)
    rn = np.random.default_rng(mag); j = np.nonzero(m)[0]; rn.shuffle(j); ki = []; cella = {}
    tv = tav if callable(tav) else (lambda p: tav)
    for i in j:
        p = P[i]; t = tv(p); k = tuple(np.floor(p / t).astype(int)); ok = True
        for a in (-1, 0, 1):
            for b in (-1, 0, 1):
                for c in (-1, 0, 1):
                    for q in cella.get((k[0] + a, k[1] + b, k[2] + c), ()):
                        if np.sum((P[q] - p) ** 2) < t * t: ok = False
        if ok: cella.setdefault(k, []).append(i); ki.append(i)
    return ki
