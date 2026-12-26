# Az oroszlán feje: kézzel festett hatású, szálanként rajzolt arctextúra (elölnézet + oldalnézet), saját munka.   python3 festes.py him|nosteny
import sys, numpy as np, math, cv2, cairocffi as ca
from scipy.ndimage import map_coordinates, gaussian_filter
sys.path.insert(0, '/tmp/w/oro3'); import orosz3 as O; from allat_modell import M
HIM = (sys.argv[1] if len(sys.argv) > 1 else 'him') == 'him'; HS = 1.10 if HIM else .97; rng = np.random.default_rng(12 if HIM else 7)
m = M((-.30, .30), (.84, 1.42), (.56, 1.24), .0032)
c = '#cb8f4e'; m.lanc([(0, .905, .44), (0, 1.075, .70)], [.165, .125], c, .10); O.fej2(m, c, '#eee', '#222', HS, HIM)
def D(P):  # tavolsag (fejterben megadott pontokra)
    Q = P * HS + O.HO; return map_coordinates(m.D, [(Q[..., i] - m.o[i]) / m.h for i in range(3)], order=1, mode='nearest') / HS
def vetit(W, H, fel):  # fel: 'elol' -> (x,y), sugar -z ; 'oldal' -> (z,y), sugar -x
    n = 4; w, h = W // n, H // n; j, i = np.meshgrid((np.arange(w) + .5) / w, (np.arange(h) + .5) / h)
    y = .185 - i * .40
    if fel == 'elol': A = np.stack([j * .40 - .20, y, np.full_like(y, .32)], -1); d = np.array([0, 0, -1.]); T = .46
    else: A = np.stack([np.full_like(y, .21), y, j * .42 - .12], -1); d = np.array([-1., 0, 0]); T = .22
    t = np.zeros_like(y); kesz = np.zeros(y.shape, bool)
    for _ in range(170):
        s = D(A + d * t[..., None]); kesz |= s < .0004; t = np.where(kesz, t, np.minimum(T, t + np.clip(s * .8, .0008, .02)))
    ok = t < T - .002; P = A + d * t[..., None]; N = np.stack([D(P + e) - D(P - e) for e in np.eye(3) * .0022], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True) + 1e-9
    ao = np.ones_like(t)
    for r, s in ((.008, .30), (.018, .36), (.040, .42)): ao -= s * np.clip(1 - D(P + N * r) / r, 0, 1)
    nagy = lambda a: cv2.resize(a.astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC); return nagy(P), nagy(N), nagy(np.clip(ao, 0, 1)), cv2.resize(ok.astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST) > 0
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def seg(p, a, b): a, b = np.array(a), np.array(b); d = b - a; t = np.clip(((p - a) @ d) / (d @ d), 0, 1); return np.linalg.norm(p - a - d * t[..., None], axis=-1)
C = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
SZEM = np.array([.0620, .0385, .0890]); SR = .0250
def orr_f(ax, y):  # a haromszog orr belseje: 1 belul
    t = (-.0265 - y) / .0480; w = np.where(t < .22, .0440 - .010 * (1 - np.clip(t / .22, 0, 1)) ** 2, .0440 * np.clip(1 - ((t - .22) / .80), 0, 1) ** .80 + .0025); return ss(.0016, -.0016, ax - w) * ss(-.03, .03, t) * ss(1.03, .97, t)
def mandula(ax, y):   # >0 a szemnyilasban, meterben
    t = np.clip((ax - .0405) / (.0860 - .0405), 0, 1); f = np.interp(t, [0, .10, .25, .45, .65, .82, 1], [.0312, .0396, .0458, .0490, .0486, .0462, .0430]); al = np.interp(t, [0, .10, .25, .50, .70, .86, 1], [.0302, .0288, .0276, .0270, .0292, .0340, .0426]); return np.minimum(np.minimum(f - y, y - al), np.minimum(ax - .0405, .0860 - ax) * .6)
def szaj_y(ax): return np.interp(ax, [0, .012, .034, .050, .066, .080, .090], [-.1055, -.1130, -.1215, -.1235, -.1225, -.1165, -.1100])
def alap(P, N, ao):  # a szor alapszine a fej minden pontjan
    ax = np.abs(P[..., 0]); y = P[..., 1]; z = P[..., 2]; a = np.stack([ax, y, z], -1); K = np.zeros(P.shape); K[:] = C('#c98a48') if HIM else C('#cf9857')
    def rak(sz, w): K[:] = K + (C(sz) - K) * np.clip(w, 0, 1)[..., None]
    rak('#b9702f' if HIM else '#c08443', .75 * ss(.035, .10, y) * ss(.09, .02, ax) * ss(-.03, .05, z)); rak('#a85f27', .45 * ss(.016, .004, ax) * ss(.045, .07, y) * ss(.115, .09, y))                                          # homlok: vörösebb, középen sötétebb csík
    rak('#dba565', .60 * ss(.034, .012, ax) * ss(.05, .015, y) * ss(-.03, -.01, y) * ss(.09, .13, z)); rak('#a96a31', .50 * np.exp(-((ax - .040) / .011) ** 2) * ss(.028, .0, y) * ss(-.034, -.012, y) * ss(.10, .15, z))     # orrnyereg világos, két oldalán árnyékos sáv
    rak('#dcae74', .55 * ss(.06, .10, ax) * ss(.03, -.03, y)); rak('#e9cfa2', .60 * ss(.055, .09, ax) * ss(-.035, -.085, y) * ss(.14, .06, z))                                                                            # arcél, pofa hátul
    rak('#f6dcb0', .92 * np.exp(-(((ax - .066) / .024) ** 2 + ((y - .0060) / .0095) ** 2)) * ss(.05, .08, z)); rak('#f2d3a0', .80 * np.exp(-(((ax - .050) / .020) ** 2 + ((y - .0705) / .0070) ** 2)) * ss(.04, .08, z))     # világos folt a szem alatt és fölött
    pofa = ss(-.050, -.080, y + .10 * np.maximum(0, .16 - z)) * ss(.075, .150, z); rak('#eedcbd', .95 * pofa); rak('#d9ad78', .55 * ss(-.084, -.056, y) * pofa * ss(.018, .034, ax))                                       # bajuszpárna: krémszín, felül barnás
    rak('#f4efe6', .96 * ss(-.114, -.128, y) * ss(.02, .07, z) * ss(.082, .060, ax)); rak('#e6cfa8', .7 * ss(-.150, -.185, y) * ss(.09, .02, z))                                                                          # áll: fehér
    k = np.minimum(seg(a, (.0395, .0330, .121), (.0330, .0160, .140)), seg(a, (.0330, .0160, .140), (.0400, -.0120, .172))); rak('#5a3218', .72 * ss(.0085, .0015, k))                                                       # könnycsík a belső szemzugtól
    rak('#8a5326', .40 * ss(.012, .003, seg(a, (.0300, .066, .10), (.0200, .098, .06))) * ss(.0, .05, z))                                                                                                                   # szemöldökránc
    for sor in range(4 if HIM else 3):                                                                                                                                                                                                  # bajuszpöttyök
        for o in range(5): u = .0360 + .0105 * o + .004 * (sor % 2); yy = -.0755 - .0098 * sor - .0022 * o * (sor - 1); d2 = ((ax - u) / .00170) ** 2 + ((y - yy) / .00150) ** 2; rak('#3a2114', .92 * np.exp(-d2 ** 1.5) * ss(.13, .17, z))
    if P.shape[0]: f = np.array([.118, .124, -.042]) if HIM else np.array([.108, .134, -.038]); d = np.linalg.norm((a - f) / np.array([.034, .036, .026]), axis=-1); rak('#7a4a2c', .85 * ss(1.05, .70, d) * ss(-.2, .3, N[..., 2])); rak('#e8cfa6', .55 * ss(.72, .35, d) * ss(-.2, .3, N[..., 2]))   # fül belül
    return K
def folyas(P):  # szorirany a fejen (3D)
    s = np.sign(P[..., 0] + 1e-9); ax = np.abs(P[..., 0]); y = P[..., 1]; z = P[..., 2]
    fel = np.stack([P[..., 0] * 3.2, np.full_like(y, 1.0), np.full_like(y, -.75)], -1); arc = np.stack([s * 1.0, -.10 + (y + .02) * 4., np.full_like(y, -.9)], -1); pof = np.stack([s * 1.0, -.35 + (y + .085) * 5., np.full_like(y, -.55)], -1); al = np.stack([P[..., 0] * 4., np.full_like(y, -1.0), np.full_like(y, .10)], -1)
    w1 = (ss(.075, .040, ax) * ss(-.030, .0, y))[..., None]; w2 = (ss(-.040, -.070, y) * ss(.09, .14, z))[..., None]; w3 = (ss(-.112, -.130, y))[..., None]
    F = arc * (1 - w1) + fel * w1; F = F * (1 - w2) + pof * w2; F = F * (1 - w3) + al * w3; return F / (np.linalg.norm(F, axis=-1, keepdims=True) + 1e-9)
def fest(W, H, fel):
    P, N, ao, ok = vetit(W, H, fel); ppm = W / (.40 if fel == 'elol' else .42); K = alap(P, N, ao); F = folyas(P); F -= N * (F * N).sum(-1, keepdims=True); fx = F[..., 0 if fel == 'elol' else 2]; fy = -F[..., 1]
    ax_ = np.abs(P[..., 0]); vil = np.exp(-(((ax_ - .066) / .030) ** 2 + ((P[..., 1] - .0060) / .014) ** 2)); ao = ao + (1 - ao) * .75 * vil; arny = (.52 + .48 * ao)[..., None]; alapk = np.clip(K * arny * .80, 0, 255); okf = ok.astype(np.uint8)
    if not ok.all(): alapk = cv2.inpaint(np.clip(cv2.resize(alapk.astype(np.uint8), None, fx=.25, fy=.25), 0, 255), 1 - cv2.erode(cv2.resize(okf, None, fx=.25, fy=.25, interpolation=0), np.ones((3, 3))), 5, cv2.INPAINT_TELEA); alapk = cv2.resize(alapk, (W, H)).astype(float)
    sf = ca.ImageSurface(ca.FORMAT_RGB24, W, H); x = ca.Context(sf); buf = np.frombuffer(sf.get_data(), np.uint8).reshape(H, sf.get_stride() // 4, 4); buf[:, :W, 0] = alapk[..., 2]; buf[:, :W, 1] = alapk[..., 1]; buf[:, :W, 2] = alapk[..., 0]; sf.mark_dirty()
    x.set_line_cap(ca.LINE_CAP_ROUND); ax = np.abs(P[..., 0]); y = P[..., 1]; z = P[..., 2]
    hossz = np.where(y < -.118, 15., np.where((y < -.045) & (z > .14), 5.2, np.where((ax < .045) & (z > .12), 4.6, 9.5))) * (1 + .9 * ss(.075, .13, ax)) * (.95 if HIM else .75)
    nemsz = ((mandula(ax, y) > -.0008) & (z > .06) & (fel == 'elol')) | ((orr_f(ax, y) > .5) & (z > .19))
    hal = gaussian_filter(rng.normal(size=(H // 8, W // 8)), 1.6); hal = cv2.resize(hal / hal.std(), (W, H), interpolation=cv2.INTER_CUBIC)                 # tincsenkenti egyenetlenseg
    n = int(W * H / 9)
    for kor, (db, vast, lo, hi, al) in enumerate(((n // 2, 2.3, .74, 1.00, .55), (n, 1.35, .80, 1.13, .62), (n, .85, .86, 1.24, .60))):
        X = rng.uniform(0, W - 1, db); Y = rng.uniform(0, H - 1, db); xi = X.astype(int); yi = Y.astype(int); jo = ok[yi, xi] & ~nemsz[yi, xi]; X, Y, xi, yi = X[jo], Y[jo], xi[jo], yi[jo]; sor = np.argsort(rng.random(len(X)))
        szk = K[yi, xi] * (.60 + .40 * ao[yi, xi])[:, None] * (rng.uniform(lo, hi, len(X)) + .055 * hal[yi, xi])[:, None]; szk = np.clip(szk + rng.normal(0, 5, (len(X), 1)) * np.array([1, .8, .5]), 0, 255) / 255; L = hossz[yi, xi] / 1000 * ppm * rng.uniform(.6, 1.35, len(X)); u, v = fx[yi, xi], fy[yi, xi]; sz = rng.normal(0, .16, len(X)); cu, cv = u * np.cos(sz) - v * np.sin(sz), u * np.sin(sz) + v * np.cos(sz); gor = rng.normal(0, .16, len(X))
        for i in sor: a, b, l = X[i], Y[i], L[i]; du, dv = cu[i] * l, cv[i] * l; g = gor[i]; x.set_source_rgba(szk[i, 0], szk[i, 1], szk[i, 2], al); x.set_line_width(vast); x.move_to(a, b); x.curve_to(a + du * .35 - dv * g, b + dv * .35 + du * g, a + du * .7 - dv * g, b + dv * .7 + du * g, a + du, b + dv); x.stroke()
    sf.flush(); im = buf[:, :W, [2, 1, 0]].astype(np.float32).copy(); return im, P, N, ao, ok
def rarak(im, w, sz): im += (np.asarray(sz, np.float32) - im) * np.clip(w, 0, 1)[..., None].astype(np.float32)
def reszletek(im, P, N, ao, fel):  # szem, orr, szaj – eles vonalakkal
    ax = np.abs(P[..., 0]); y = P[..., 1]; z = P[..., 2]; a = np.stack([ax, y, z], -1); H, W = y.shape
    zaj = cv2.resize(gaussian_filter(rng.normal(size=(H // 3, W // 3)), .8), (W, H), interpolation=cv2.INTER_CUBIC); zaj = zaj / zaj.std()
    # szaj
    if True:
        ym = szaj_y(ax); eló = ss(.105, .135, z) * ss(.0905, .0860, ax); v = .0011 + .0008 * ss(.0, .03, ax) + .0006 * ss(.05, .08, ax); vo = ss(v + .0011, v - .0004, np.abs(y - ym)); rarak(im, .55 * eló * ss(.0110, .0, ym - y) * ss(-.0005, .0005, ym - y), C('#4a2f25')); rarak(im, .97 * eló * vo, C('#150c0a'))
        ph = ss(.0021, .0007, ax) * ss(-.1075, -.1045, y) * ss(-.066, -.072, y) * ss(.22, .24, z); rarak(im, .92 * ph, C('#1b100d')); rarak(im, .30 * ss(.010, .003, ax) * ss(-.107, -.103, y) * ss(-.066, -.074, y) * ss(.22, .24, z), C('#6b4a37'))
    # orr
    o = orr_f(ax, y) * ss(.185, .205, z); t = np.clip((-.0265 - y) / .048, 0, 1); szel = ss(.0, .62, np.maximum(ax / .044, 1 - t * 1.9)); K = C('#6b4138') * (1 - szel)[..., None] + C('#1c1211') * szel[..., None]; K *= (1 + .10 * zaj)[..., None]; K *= (1 - .55 * ss(.0016, .0004, ax) * ss(.30, .45, t))[..., None]; K += (np.array([70., 62., 60.]) * (ss(.10, .22, t) * ss(.40, .24, t) * ss(.036, .010, ax) * .60)[..., None]); rarak(im, o, 0) ; im += (np.clip(K, 0, 255) * o[..., None]).astype(np.float32)
    u, w = ax - .0275, y + .0475; ur, wr = u * .92 + w * .39, -u * .39 + w * .92; ly = ss(1.12, .82, np.sqrt((ur / .0112) ** 2 + ((wr - .0016 * (ur / .0112) ** 2) / .0060) ** 2)); rarak(im, ly * ss(.18, .20, z), C('#070404')); 0
    rarak(im, .75 * ss(.0030, .0, np.abs(orr_f(ax, y + .0) - .5) * .006) * ss(.185, .205, z), C('#2a1812'))
    # szem: festett mandula, borostyan irisz, vekony fekete keret, konnycsik
    if fel == 'elol':
        q2 = np.stack([ax, y], -1); mv = cv2.GaussianBlur(mandula(ax, y).astype(np.float32), (0, 0), 1.6); elo = ss(.05, .07, z); bent = ss(-.0002, .0006, mv) * elo; ko = ss(-.0046 - .0016 * ss(.060, .042, ax), -.0010, mv) * (1 - bent) * elo; rarak(im, .96 * ko, C('#120a07')); rarak(im, .40 * ss(-.0100, -.0040, mv) * (1 - bent) * elo, C('#3a2012'))
        rarak(im, .72 * ss(.0034, .0004, np.minimum(seg(q2, (.0420, .0300), (.0372, .0215)), seg(q2, (.0372, .0215), (.0350, .0130)) + .0012)) * ss(.09, .105, z), C('#21130c')); rarak(im, .42 * ss(.0060, .0010, seg(q2, (.0345, .0090), (.0400, -.0120))) * ss(.09, .105, z), C('#4a2816'))
        nez = np.array([.0615, .0392]); rr = np.hypot(ax - nez[0], y - nez[1]); an = np.arctan2(y - nez[1], ax - nez[0]); RI, RP = .0128, .0044
        csik = .5 + .5 * np.sin(an * 46 + 3 * np.sin(an * 11)); csik2 = .5 + .5 * np.sin(an * 83 + 2); rn = rr / RI; I = C('#d9952f') * (1 - ss(.45, .95, rn))[..., None] + C('#8f4a12') * ss(.45, .95, rn)[..., None]; I = I * (.80 + .22 * csik + .14 * csik2)[..., None]; I += (C('#f0bd52') - I) * (.55 * np.exp(-((rn - .52) / .14) ** 2))[..., None]
        S = np.zeros(im.shape, np.float32); S[:] = C('#7a5634'); S += (np.clip(I, 0, 255) - S) * ss(1.05, .96, rn)[..., None]; S += (C('#241006') - S) * (.88 * np.exp(-((rn - 1.0) / .080) ** 2))[..., None]; S += (C('#050303') - S) * ss(RP + .0006, RP - .0005, rr)[..., None]
        S *= (1 - .72 * ss(.0085, .0005, mv) * ss(.036, .043, y))[..., None]; S *= (1 - .45 * ss(.0035, .0002, mv))[..., None]; b = np.sign(P[..., 0]); g = ss(.0027, .0015, np.hypot(ax - (.0615 - .0046 * b), y - .0428)); S += (C('#fffaf0') - S) * (.96 * g)[..., None]; g2 = ss(.0032, .0006, np.hypot((ax - (.0615 + .0040 * b)) * .8, (y - .0322) * 1.4)); S += (C('#ffdf9c') - S) * (.32 * g2)[..., None]
        im += (S - im) * bent[..., None].astype(np.float32)
    return np.clip(im, 0, 255)
if __name__ == '__main__':
    import time; t0 = time.time(); nev = 'him' if HIM else 'nosteny'
    for fel, (W, H) in (('elol', (1024, 1024)), ('oldal', (1024, 976))):
        im, P, N, ao, ok = fest(W, H, fel); im = reszletek(im, P, N, ao, fel); cv2.imwrite(f'/tmp/w/oro3/{nev}_{fel}.png', im[..., ::-1].astype(np.uint8)); cv2.imwrite(f'/tmp/w/oro3/{nev}_{fel}.webp', im[..., ::-1].astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 82]); print(fel, round(time.time() - t0, 1), 's')
