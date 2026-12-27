# TutorIA Island: autók karosszériája (oldalnézeti körvonal × felülnézeti ív, simán összeolvasztva).  A festés (ablak, lámpa, ajtó, utastér az üveg mögött) a képpontokon számolódik az autok.js-ben.
import numpy as np, json, sys
from allat_modell import M
from ember_modell import smax, sm
def poli(x, y, P):  # előjeles távolság sokszögtől
    P = np.array(P, float); d = np.full(x.shape, 1e9); s = np.ones(x.shape)
    for i in range(len(P)):
        a, b = P[i], P[i - 1]; ex, ey = b[0] - a[0], b[1] - a[1]; wx, wy = x - a[0], y - a[1]; t = np.clip((wx * ex + wy * ey) / (ex * ex + ey * ey + 1e-12), 0, 1); d = np.minimum(d, (wx - ex * t) ** 2 + (wy - ey * t) ** 2)
        c1, c2, c3 = y >= a[1], y < b[1], ex * wy > ey * wx; f = (c1 & c2 & c3) | (~c1 & ~c2 & ~c3); s = np.where(f, -s, s)
    return s * np.sqrt(d)
def gorbe(P, n=5):  # sima körvonal a megadott pontokon át (Catmull–Rom)
    P = np.array(P, float); m = len(P); ki = []
    for i in range(m):
        a, b, c, d = P[i - 1], P[i], P[(i + 1) % m], P[(i + 2) % m]; h = lambda p, q: max(np.hypot(*(q - p)) ** .5, 1e-4); t1 = h(a, b); t2 = t1 + h(b, c); t3 = t2 + h(c, d)
        for t in np.linspace(t1, t2, n, endpoint=False):
            A1 = (t1 - t) / t1 * a + t / t1 * b; A2 = (t2 - t) / (t2 - t1) * b + (t - t1) / (t2 - t1) * c; A3 = (t3 - t) / (t3 - t2) * c + (t - t2) / (t3 - t2) * d; B1 = (t2 - t) / t2 * A1 + t / t2 * A2; B2 = (t3 - t) / (t3 - t1) * A2 + (t - t1) / (t3 - t1) * A3; ki.append((t2 - t) / (t2 - t1) * B1 + (t - t1) / (t2 - t1) * B2)
    return ki
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
T = {
 'auto0': dict(p=[(-2.08, .40), (-2.12, .60), (-2.10, .82), (-2.00, 1.02), (-1.84, 1.25), (-1.58, 1.40), (-1.2, 1.455), (-.70, 1.47), (-.1, 1.455), (.26, 1.39), (.66, 1.20), (1.00, 1.00), (1.42, .925), (1.78, .84), (2.02, .70), (2.10, .52), (2.06, .32), (1.9, .25), (0, .25), (-1.95, .25)], ov=.95, w=.89, tet=.62, kor=1.30, tuk=.60),
 'auto1': dict(p=[(-2.10, .44), (-2.14, .68), (-2.13, .95), (-2.07, 1.18), (-1.94, 1.50), (-1.70, 1.65), (-1.3, 1.70), (-.75, 1.715), (-.1, 1.70), (.26, 1.62), (.60, 1.40), (.92, 1.17), (1.40, 1.095), (1.84, 1.01), (2.07, .85), (2.13, .62), (2.08, .38), (1.95, .31), (0, .31), (-2.0, .31)], ov=1.12, w=.93, tet=.70, kor=1.34, tuk=.60),
 'auto2': dict(p=[(-2.16, .42), (-2.18, .8), (-2.18, 1.3), (-2.155, 1.8), (-2.05, 1.94), (-1.6, 1.97), (-.6, 1.985), (.40, 1.97), (.72, 1.90), (.96, 1.75), (1.22, 1.44), (1.48, 1.15), (1.80, 1.05), (2.04, .92), (2.15, .70), (2.13, .42), (2.02, .30), (0, .30), (-2.04, .30)], ov=1.12, w=.94, tet=.86, kor=1.36, tuk=1.00),
 # városi kisautó
 'auto3': dict(p=[(-1.66, .42), (-1.70, .62), (-1.69, .84), (-1.63, 1.04), (-1.52, 1.30), (-1.34, 1.46), (-1.0, 1.52), (-.5, 1.535), (0, 1.51), (.30, 1.42), (.62, 1.22), (.90, 1.03), (1.24, .95), (1.50, .84), (1.66, .68), (1.70, .50), (1.66, .33), (1.5, .26), (0, .26), (-1.55, .26)], ov=.98, w=.84, tet=.60, kor=1.08, tuk=.58),
 # szedán, külön csomagtérrel
 'auto4': dict(p=[(-2.22, .42), (-2.27, .62), (-2.26, .82), (-2.20, .96), (-1.94, 1.03), (-1.62, 1.06), (-1.34, 1.20), (-1.04, 1.36), (-.72, 1.425), (-.35, 1.435), (.02, 1.40), (.36, 1.27), (.70, 1.08), (1.00, .965), (1.45, .90), (1.86, .81), (2.12, .67), (2.20, .50), (2.16, .32), (2.0, .25), (0, .25), (-2.05, .25)], ov=.95, w=.91, tet=.60, kor=1.36, tuk=.62)}
KI = {}
for nev, q in T.items():
    G = gorbe(q['p']); X0, X1 = min(p[0] for p in q['p']), max(p[0] for p in q['p']); L = (X1 - X0) / 2; xk = (X0 + X1) / 2
    for ti, (h, db) in enumerate(((.022, 6400), (.055, 520))):
        m = M((X0 - .15, X1 + .15), (.10, 2.1), (-1.14, 1.14), h)
        def test(P, q=q, ti=ti):
            x, y, z = P[..., 0], P[..., 1], np.abs(P[..., 2]); d1 = poli(x, y, G) - .015; u = np.abs(x - xk) / L; w = q['w'] - .13 * u ** 6 - np.clip((y - q['ov']) / .52, 0, 1.2) * (q['w'] - q['tet'] - .03) - np.clip(.42 - y, 0, .2) * .25
            if not ti:  # derékvonal, behúzott ablaksáv, homorú ajtólemez, kiugró kerékív
                w = w - .030 * ss(q['ov'] - .02, q['ov'] + .03, y) * ss(1.02, .8, u) + .014 * np.exp(-((y - q['ov'] + .10) / .045) ** 2) - .016 * np.exp(-((y - .56) / .10) ** 2) * ss(q['kor'] - .42, q['kor'] - .62, np.abs(x)); r = np.hypot(np.abs(x) - q['kor'], y - .335); w = w + .026 * ss(.52, .45, r)
                d1 = d1 - .018 * ss(.045, .0, np.abs(y - .56) - .07) * ss(.80, .92, u)  # lökhárító éle elöl-hátul
            return smax(d1, z - w, .11)
        m.rak(test, (X0 - .1, .2, -1.05), (X1 + .1, 2.05, 1.05), '#ffffff', .001)
        for s in (-1, 1):
            c = np.array([s * q['kor'], .335]); m.rak(lambda P: np.maximum(np.hypot(P[..., 0] - c[0], P[..., 1] - c[1]) - .40, .52 - np.abs(P[..., 2])), (c[0] - .42, .0, -1.1), (c[0] + .42, .8, 1.1), '#ffffff', .02, ki=True)
        if ti == 0:  # tükör: lekerekített ház rövid száron
            for s in (-1, 1):
                c = np.array([q['tuk'], q['ov'] + .085, s * (q['w'] + .055)])
                def tk(P, c=c): Q = np.abs(P - c - np.stack([np.abs(P[..., 2] - c[2]) * -.25, P[..., 2] * 0, P[..., 2] * 0], -1)) - np.array([.030, .045, .070]); return np.sqrt((np.maximum(Q, 0) ** 2).sum(-1)) + np.minimum(Q.max(-1), 0) - .025
                m.rak(tk, c - .13, c + .13, '#ffffff', .012); m.r((q['tuk'] + .02, q['ov'] + .005, s * (q['w'] - .06)), (q['tuk'] + .01, q['ov'] + .045, s * (q['w'] + .03)), .024, .020, '#ffffff', .02)
        KI[nev + ('t' if ti else '')] = m.kesz(db, nev + ('t' if ti else ''))
s = json.dumps(KI, separators=(',', ':')); open(sys.argv[1], 'w').write('/* TutorIA Island – autók karosszériája (készíti: eszkozok/varos_teszt/auto_modell.py, ne szerkeszd kézzel) */\nObject.assign(MODELL_ADAT, ' + s + ');\n'); print('KB', len(s) // 1024)
