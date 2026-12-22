# TutorIA Island: emberek modellezése képlettel (SDF -> háló). Egybefüggő, sima test, ruha, haj; csontváz-súlyokkal.
# futtatás: python3 ember_modell.py ../ember_adat.js      (pip install scikit-image fast-simplification scipy)
import numpy as np, json, base64, sys
from skimage.measure import marching_cubes
import fast_simplification as fs
H = 0.0085
def sm(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def smax(a, b, k): return -sm(-a, -b, k)
def L(v): return np.sqrt((v * v).sum(-1))
def rc(P, a, b, r1, r2):  # lekerekített kúp két pont között
    a, b = np.array(a, float), np.array(b, float); ba = b - a; l2 = ba @ ba; rr = r1 - r2; a2 = l2 - rr * rr; il2 = 1 / l2; pa = P - a; y = pa @ ba; z = y - l2; x = pa * l2 - y[..., None] * ba; x2 = (x * x).sum(-1); y2 = y * y * l2; z2 = z * z * l2
    k = np.sign(rr) * rr * rr * x2; d = (np.sqrt(np.maximum(x2 * a2 * il2, 0)) + y * rr) * il2 - r1
    m1 = np.sign(z) * a2 * z2 > k; m2 = np.sign(y) * a2 * y2 < k; d = np.where(m1, np.sqrt(x2 + z2) * il2 - r2, d); return np.where(~m1 & m2, np.sqrt(x2 + y2) * il2 - r1, d)
def el(P, c, r): q = P - np.array(c, float); r = np.array(r, float); k0 = L(q / r); k1 = L(q / (r * r)) + 1e-9; return k0 * (k0 - 1) / k1
def mx(p): return (-p[0], p[1], p[2])
def mirror(f, P): Q = P.copy(); Q[..., 0] = np.abs(Q[..., 0]); return f(Q)

def alak(nem):  # arányok
    n = nem in ('no', 'szoknyas', 'lany'); gy = nem in ('fiu', 'lany')
    J = dict(csipo=(.088 if not n else .092, .925, 0), terd=(.098, .505, .012), boka=(.102, .085, -.022), vall=(.164 if not n else .146, 1.392, -.012), konyok=(.243 if not n else .220, 1.142, -.022), csuklo=(.286 if not n else .259, .918, .030))
    return dict(n=n, gy=gy, J=J, fej=1.13 if not gy else 1.42, szoknya=nem == 'szoknyas')

def kesz(nem):
    A = alak(nem); J = A['J']; n, gy = A['n'], A['gy']; fz = A['fej']; fk = np.array([0, 1.500, -.004])  # a fej a nyak tetejéről nő
    xs, ys, zs = [np.arange(a, b, H) for a, b in ((-.46, .46), (-.02, 2.0 if gy else 1.92), (-.30, .30))]
    G = np.stack(np.meshgrid(xs, ys, zs, indexing='ij'), -1)
    hp = lambda P: (P - fk) / fz + fk
    # ---- testrészek ----
    def torzs(P, o=0):
        w = 1 if not n else .90; d = el(P, (0, 1.275, -.012), (.158 * w + o, .175 + o, .108 + o)); d = sm(d, el(P, (0, 1.10, -.004), ((.140 if not n else .118) + o, .15 + o, .098 + o)), .07); d = sm(d, el(P, (0, .955, -.010), ((.150 if not n else .160) + o, .115 + o, .112 + o)), .07)
        d = sm(d, mirror(lambda Q: rc(Q, (.02, 1.412, -.020), (J['vall'][0] - .016, 1.388, -.014), .055 + o, .046 + o), P), .05)
        if n and not gy: d = sm(d, mirror(lambda Q: el(Q, (.060, 1.262, .070), (.058 + o, .056 + o, .052 + o)), P), .04)
        return d
    def nyak(P): return rc(P, (0, 1.38, -.022), (0, 1.56, -.004), .058 if not n else .048, .050 if not n else .043)
    def fej(P):
        Q = hp(P); d = el(Q, (0, 1.640, -.006), (.079, .098, .094)); d = sm(d, el(Q, (0, 1.582, .018), (.056 if not n else .051, .056, .062)), .05); d = sm(d, mirror(lambda R: el(R, (.036, 1.606, .046), (.030, .030, .034)), Q), .03)
        d = smax(d, -mirror(lambda R: el(R, (.034, 1.642, .098), (.021, .014, .020)), Q), .016)
        d = sm(d, rc(Q, (0, 1.640, .083), (0, 1.612, .099), .0075, .0125), .014); d = sm(d, mirror(lambda R: el(R, (.0805, 1.628, -.004), (.011, .027, .018)), Q), .010); d = sm(d, el(Q, (0, 1.584, .078), (.026, .012, .014)), .018); return d * fz
    def kar(P):
        def f(Q):
            d = rc(Q, J['vall'], J['konyok'], .046 if not n else .038, .037 if not n else .031); d = sm(d, rc(Q, J['konyok'], J['csuklo'], .037 if not n else .031, .025 if not n else .021), .02); c = np.array(J['csuklo'])
            d = sm(d, el(Q, c + (.010, -.052, .012), (.0165, .046, .034)), .022)
            for i, (dz, l) in enumerate(((-.018, .070), (-.004, .080), (.010, .078), (.024, .064))): d = sm(d, rc(Q, c + (.013, -.082, .010 + dz * 1.0), c + (.010, -.088 - l * .72, .018 + dz * 1.15), .0098, .0080), .009)
            return sm(d, rc(Q, c + (.004, -.030, .034), c + (-.004, -.078, .060), .0115, .0088), .012)
        return mirror(f, P)
    def lab(P, o1=0, o2=0, o3=0):
        def f(Q):
            d = rc(Q, J['csipo'], J['terd'], .088 + o1, .058 + o2); d = sm(d, rc(Q, J['terd'], J['boka'], .055 + o2, .037 + o3), .04); a = np.array(J['terd']); return sm(d, el(Q, a + (0, -.115, -.022), (.047 + o2, .105, .050 + o2)), .04)
        return mirror(f, P)
    def cipo(P):
        def f(Q):
            b = np.array(J['boka']); d = el(Q, (b[0] + .004, .042, .050), (.047, .050, .118)); d = sm(d, el(Q, (b[0], .052, -.032), (.040, .056, .048)), .04); d = sm(d, rc(Q, (b[0], .06, -.024), (b[0], .115, -.026), .042, .043), .03); return smax(d, .004 - Q[..., 1], .008)
        return mirror(f, P)
    R = {}; ujj = .55 if not n else .42; ax = np.array(J['konyok']) - np.array(J['vall']); ln = np.linalg.norm(ax); ax = ax / ln
    def polo(P):
        o = .010 + np.clip((1.22 - P[..., 1]) * .05, 0, .016); d = torzs(P) - o
        def uj(Q): s = (Q - np.array(J['vall'])) @ ax; e = rc(Q, J['vall'], J['konyok'], (.046 if not n else .038) + .013, (.037 if not n else .031) + .022); return smax(e, s - ln * (ujj + .22), .008)
        if not A['szoknya']:  # a póló alja a nadrág fölé lóg, egyenesen
            t = np.clip((1.12 - P[..., 1]) / .22, 0, 1); rx, rz = (.150 if not n else .136) + (.052 if not n else .076) * t, .104 + .042 * t; q = np.sqrt((P[..., 0] / rx) ** 2 + ((P[..., 2] + .010) / rz) ** 2); hull = smax((q - 1) * np.minimum(rx, rz) * .95, P[..., 1] - 1.16, .05); hull = hull + .0035 * np.sin(np.arctan2(P[..., 2], P[..., 0]) * 7 + P[..., 1] * 9) * t; d = sm(d, hull, .04)
        d = sm(d, mirror(uj, P), .030); d = smax(d, (.875 if not A['szoknya'] else .955) - P[..., 1], .008); return smax(d, -el(P, (0, 1.515, .020), (.070, .066, .078)), .010)
    def nadrag(P):
        d = el(P, (0, .945, -.010), ((.150 if not n else .156) + .004, .105, .112)); szuk = np.clip((P[..., 1] - .80) / .10, 0, 1) * (.010 if not n else .016); d = sm(d, lab(P, .012, .016, .022) + szuk, .045); return smax(smax(d, P[..., 1] - .985, .006), .062 - P[..., 1], .006)
    def szoknya(P):
        t = np.clip((1.0 - P[..., 1]) / .50, 0, 1); r = .128 + .115 * t ** .85; q = np.sqrt(P[..., 0] ** 2 + (P[..., 2] * 1.22 + .010) ** 2); hull = r + .006 * np.sin(np.arctan2(P[..., 2], P[..., 0]) * 9) * t; return smax(smax((q - hull) * .85, P[..., 1] - 1.0, .01), .505 - P[..., 1], .008)
    R['felso'] = polo(G); R['also'] = szoknya(G) if A['szoknya'] else nadrag(G); R['cipo'] = cipo(G); sk = np.minimum(sm(fej(G), nyak(G), .035), kar(G)); 
    if A['szoknya']: sk = np.minimum(sk, smax(lab(G), G[..., 1] - .74, .01))
    R['bor'] = sk
    # ---- haj ----
    def haj(P):
        Q = hp(P); sk = el(Q, (0, 1.652, -.012), (.0895, .1065, .1035)); zaj = .0018 * np.sin(Q[..., 0] * 95 + Q[..., 1] * 30) + .0012 * np.sin(Q[..., 0] * 170 - Q[..., 2] * 60)
        arc = el(Q, (0, 1.598, .105), (.070, .090 if not n else .092, .085)); d = smax(sk, -arc, .014); d = smax(d, (1.602 if not n else 1.57) - Q[..., 1] - .0, .012) if not n else smax(d, 1.54 - Q[..., 1], .012)
        d = sm(d, rc(Q, (-.030, 1.728, .062), (.042, 1.716, .068), .020, .016), .022)
        if n: d = sm(d, mirror(lambda R_: rc(R_, (.072, 1.66, -.010), (.079, 1.535, -.014), .022, .017), Q), .03); d = sm(d, el(Q, (0, 1.560, -.068), (.074, .110, .040)), .04)
        if nem == 'lany': d = sm(d, rc(Q, (0, 1.665, -.105), (0, 1.560, -.150), .030, .018), .02)
        d = smax(d, -mirror(lambda R_: el(R_, (.088, 1.625, .010), (.018, .028, .022)), Q), .006) if not n else d
        return (d + zaj) * fz
    R['haj'] = haj(G)
    # ---- háló részenként, ritkítva, a takart háromszögek nélkül ----
    kozel = halo(R, A, J, n, gy, nem, xs, ys, zs, fk, fz, dict(felso=620, also=620 if not A['szoknya'] else 420, cipo=260, bor=1500 if not A['szoknya'] else 1800, haj=520), True)
    tavol = halo(R, A, J, n, gy, nem, xs, ys, zs, fk, fz, dict(felso=150, also=140, cipo=56, bor=330, haj=100), False); csont = kozel.pop('csont'); tavol.pop('csont'); return dict(kozel, tavol=tavol, csont=csont)
def halo(R, A, J, n, gy, nem, xs, ys, zs, fk, fz, cel, reszlet):
    reg = dict(felso=0, also=1, bor=2, haj=3, cipo=4); V, N, F, RG = [], [], [], []
    from scipy.ndimage import map_coordinates
    org = np.array([xs[0], ys[0], zs[0]])
    def mintav(D, v): return map_coordinates(D, ((v - org) / H).T, order=1, mode='nearest')
    def grad(D, v): e = H; g = np.stack([mintav(D, v + d) - mintav(D, v - d) for d in np.eye(3) * e], -1); return g / (np.linalg.norm(g, axis=1, keepdims=True) + 1e-9)
    for nev, D in R.items():
        v, f, _, _ = marching_cubes(D, 0, spacing=(H,) * 3); v = v + org; f = f[:, ::-1]
        # rejtett részek: ami mélyen egy másik réteg alatt van
        rej = np.zeros(len(v), bool)
        for m, E in R.items():
            if m != nev and not (nev == 'felso' and m in ('also', 'bor')) and not (nev == 'also' and m == 'bor') and not (nev == 'haj') and not (nev == 'cipo' and m == 'also'): rej |= mintav(E, v) < -.012
        f = f[~rej[f].all(1)]; u, inv = np.unique(f, return_inverse=True); v, f = v[u], inv.reshape(-1, 3)
        if nev == 'bor':  # az arc és a kéz maradjon részletes
            r = max(0, 1 - cel[nev] / len(f)); v2, f2 = fs.simplify(v.astype(np.float32), f.astype(np.int32), r, agg=4)
        else: v2, f2 = fs.simplify(v.astype(np.float32), f.astype(np.int32), max(0, 1 - cel[nev] / len(f)), agg=4)
        b = sum(len(x) for x in V); V.append(v2); N.append(grad(D, v2)); F.append(f2 + b); RG.append(np.full(len(v2), reg[nev]))
    # szem, írisz, szemöldök, száj: külön kis formák (5 fehér, 6 sötét, 7 ajak, 3 haj)
    def gomb(c, r, rg, a=8, bb=6, forg=None):
        th = np.linspace(0, np.pi, bb + 1); ph = np.linspace(0, 2 * np.pi, a, endpoint=False); p = [(0, 1, 0)] + [(np.sin(t) * np.cos(q), np.cos(t), np.sin(t) * np.sin(q)) for t in th[1:-1] for q in ph] + [(0, -1, 0)]; p = np.array(p); f = []
        for i in range(a): f.append((0, 1 + (i + 1) % a, 1 + i))
        for j in range(bb - 2):
            for i in range(a): x, y = 1 + j * a + i, 1 + j * a + (i + 1) % a; f += [(x, y, x + a), (y, y + a, x + a)]
        e = len(p) - 1
        for i in range(a): f.append((e, 1 + (bb - 2) * a + i, 1 + (bb - 2) * a + (i + 1) % a))
        nn = p / np.array(r); nn /= np.linalg.norm(nn, axis=1, keepdims=True); q = p * np.array(r)
        if forg is not None: s, co = np.sin(forg), np.cos(forg); M = np.array([[co, -s, 0], [s, co, 0], [0, 0, 1]]); q = q @ M.T; nn = nn @ M.T
        q = (q + np.array(c) - fk) * fz + fk; b = sum(len(x) for x in V); V.append(q); N.append(nn); F.append(np.array(f)[:, ::-1] + b); RG.append(np.full(len(q), rg))
    for s in (-1, 1) if reszlet else ():
        gomb((s * .0335, 1.6415, .0740), (.0150, .0135, .0120), 5, 10, 6); gomb((s * .0325, 1.6410, .0815), (.0092, .0102, .0062), 6, 10, 5); gomb((s * .0337, 1.6545, .0738), (.0172, .0074, .0138), 2, 10, 5); gomb((s * .0350, 1.6655 if not n else 1.6665, .0840), (.0160, .0030 if not n else .0022, .0040), 3, 6, 4, forg=-s * .02)
    if reszlet: gomb((0, 1.5845, .0915), (.0185, .0036, .0052), 7, 8, 4)
    for s in (-1, 1) if reszlet else (): gomb((s * .0205, 1.5900, .0862), (.0100, .0032, .0046), 7, 6, 4, forg=s * .62)
    V, N, F, RG = np.concatenate(V), np.concatenate(N), np.concatenate(F), np.concatenate(RG)
    # irány-ellenőrzés: a lapok kifelé nézzenek
    fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); kif = (fn * N[F].mean(1)).sum(1) < 0; F[kif] = F[kif][:, ::-1]
    # ---- csontok és súlyok ----
    cs = [('medence', (0, .95, 0), (0, 1.04, 0)), ('mellkas', (0, 1.10, 0), (0, 1.40, 0)), ('fej', (0, 1.50, 0), (0, 1.70, 0))]
    for o, s in (('B', 1), ('J', -1)):
        f = lambda q: (q[0] * s, q[1], q[2]); b = np.array(J['boka']); cv = np.array(J['csuklo'])
        cs += [('comb' + o, f(J['csipo']), f(J['terd'])), ('lab' + o, f(J['terd']), f(J['boka'])), ('fejLab' + o, f(J['boka']), f((b[0], .03, .10))), ('felkar' + o, f(J['vall']), f(J['konyok'])), ('alkar' + o, f(J['konyok']), f(J['csuklo'])), ('kez' + o, f(J['csuklo']), f(cv + (.01, -.12, .02)))]
    nb = len(cs); D = np.zeros((len(V), nb))
    for i, (_, a, b) in enumerate(cs):
        a, b = np.array(a), np.array(b); t = np.clip(((V - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1); D[:, i] = np.linalg.norm(V - (a + t[:, None] * (b - a)), axis=1)
    W = 1 / np.maximum(D, .004) ** 5; ix = {c[0]: i for i, c in enumerate(cs)}; kar_i = [i for i, c in enumerate(cs) if c[0][:-1] in ('felkar', 'alkar', 'kez')]; lab_i = [i for i, c in enumerate(cs) if c[0][:-1] in ('comb', 'lab', 'fejLab')]
    x = V[:, 0]; 
    for i, c in enumerate(cs):   # az ellenkező oldal csontja ne húzza
        if c[0][-1] == 'B': W[x < -.012, i] = 0
        if c[0][-1] == 'J': W[x > .012, i] = 0
    ferde = (V @ np.array([0, 0, 0]));
    alk = (RG == 2) | (RG == 0); v0 = np.abs(x) - (J['vall'][0] - .03)
    W[np.ix_(~((RG == 0) & (v0 > -.02)) & ~((RG == 2) & (np.abs(x) > .17) & (V[:, 1] < 1.42)), kar_i)] = 0
    W[np.ix_((RG == 2) & (np.abs(x) > .17) & (V[:, 1] < 1.42), [ix['medence'], ix['mellkas'], ix['fej']] + lab_i)] = 0
    W[np.ix_(RG == 0, lab_i + [ix['fej']])] = 0; W[np.ix_(np.isin(RG, (3, 5, 6, 7)) | ((RG == 2) & (V[:, 1] > 1.55)), [i for i in range(nb) if i != ix['fej']])] = 0; W[np.isin(RG, (3, 5, 6, 7)), ix['fej']] = 1
    W[np.ix_(RG == 1, [ix['mellkas'], ix['fej']] + kar_i)] = 0; W[np.ix_(RG == 4, [ix['medence'], ix['mellkas'], ix['fej']] + kar_i)] = 0
    ny = (RG == 2) & (np.abs(x) < .12) & (V[:, 1] > 1.36) & (V[:, 1] <= 1.55); t = np.clip((V[ny, 1] - 1.42) / .12, 0, 1); W[ny] = 0; W[ny, ix['mellkas']] = 1 - t; W[ny, ix['fej']] = t
    # váll: a póló átmenete a mellkas és a felkar között
    pv = (RG == 0) & (v0 > -.045); t = np.clip((np.abs(x[pv]) - (J['vall'][0] - .050)) / .062, 0, 1); t = t * t * (3 - 2 * t); t *= np.clip((V[pv, 1] - 1.02) / .10, 0, 1); kj = np.where(x[pv] > 0, ix['felkarB'], ix['felkarJ']); W[pv] = 0; W[pv, ix['mellkas']] = 1 - t; W[np.where(pv)[0], kj] = t
    td = (RG == 0) & ~pv; t = np.clip((V[td, 1] - .98) / .18, 0, 1); W[td] = 0; W[td, ix['medence']] = 1 - t; W[td, ix['mellkas']] = t; h = np.clip((1.0 - V[td, 1]) / .12, 0, 1) * (.72 if not A['szoknya'] else .3) * np.clip(np.abs(x[td]) / .05, 0, 1); it = np.where(td)[0]; W[it, ix['medence']] *= 1 - h; W[it, np.where(x[td] > 0, ix['combB'], ix['combJ'])] = h
    # csípő: nadrág / szoknya
    na = RG == 1; y = V[na, 1]; o = np.where(x[na] > 0, 1, 0)
    if A['szoknya']: t = np.clip((.93 - y) / .30, 0, 1) * .62; bal = np.clip(.5 + x[na] / .16, 0, 1); W[na] = 0; W[na, ix['medence']] = 1 - t; W[na, ix['combB']] = t * bal; W[na, ix['combJ']] = t * (1 - bal)
    else:
        t = np.clip((.945 - y) / .13, 0, 1); t = t * t * (3 - 2 * t); k = np.clip((J['terd'][1] + .055 - y) / .11, 0, 1); k = k * k * (3 - 2 * k); i = np.where(na)[0]; W[na] = 0; W[i, ix['medence']] = 1 - t
        for s, q in (('B', 1), ('J', 0)): m = o == q; W[i[m], ix['comb' + s]] = (t * (1 - k))[m]; W[i[m], ix['lab' + s]] = (t * k)[m]
    # bőr: könyök/csukló, (szoknyásnál) térd
    ka = (RG == 2) & (np.abs(x) > .17) & (V[:, 1] < 1.42) & ((V[:, 1] > .80) | (np.abs(x) > .21)); i = np.where(ka)[0]; e, w = np.array(J['konyok']), np.array(J['csuklo']); y = V[i, 1]; k = np.clip((e[1] + .035 - y) / .07, 0, 1); k = k * k * (3 - 2 * k); m = np.clip((w[1] + .02 - y) / .04, 0, 1); W[i] = 0
    for s, q in (('B', 1), ('J', -1)): z = np.sign(x[i]) == q; W[i[z], ix['felkar' + s]] = (1 - k)[z]; W[i[z], ix['alkar' + s]] = (k * (1 - m))[z]; W[i[z], ix['kez' + s]] = (k * m)[z]
    lb = (RG == 2) & (V[:, 1] < .92) & (np.abs(x) < .17 if A['szoknya'] else False); i = np.where(lb)[0]
    if len(i): y = V[i, 1]; k = np.clip((J['terd'][1] + .045 - y) / .09, 0, 1); W[i] = 0; [(W.__setitem__((i[z], ix['comb' + s]), (1 - k)[z]), W.__setitem__((i[z], ix['lab' + s]), k[z])) for s, z in (('B', x[i] > 0), ('J', x[i] <= 0))]
    ci = RG == 4; i = np.where(ci)[0]; y = V[i, 1]; k = np.clip((y - .085) / .04, 0, 1); W[i] = 0; [(W.__setitem__((i[z], ix['fejLab' + s]), (1 - k)[z]), W.__setitem__((i[z], ix['lab' + s]), k[z])) for s, z in (('B', x[i] > 0), ('J', x[i] <= 0))]
    W = np.where(W > W.max(1, keepdims=True) * .03, W, 0); od = np.argsort(-W, 1)[:, :2]; w = np.take_along_axis(W, od, 1); w = w / np.maximum(w.sum(1, keepdims=True), 1e-9)
    b64 = lambda a, t: base64.b64encode(np.ascontiguousarray(a.astype(t)).tobytes()).decode()
    print(nem, 'csúcs', len(V), 'háromszög', len(F), 'magasság', round(V[:, 1].max(), 3))
    return dict(p=b64(np.round(V * 16000), '<i2'), n=b64(np.round(N * 127), '<i1'), i=b64(F, '<u2'), r=b64(RG, '<u1'), bi=b64(od, '<u1'), bw=b64(np.round(w[:, 0] * 255), '<u1'), csont=[[c[0], [round(float(q), 4) for q in c[1]]] for c in cs])
if __name__ == '__main__':
    ki = {k: kesz(k) for k in ('ferfi', 'no', 'szoknyas', 'fiu', 'lany')}; s = json.dumps(ki, separators=(',', ':')); open(sys.argv[1], 'w').write('/* TutorIA Island – emberek hálója (készíti: eszkozok/varos_teszt/ember_modell.py, ne szerkeszd kézzel) */\nvar EMBER_ADAT = ' + s + ';\n'); print('KB', len(s) // 1024)
