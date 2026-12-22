# TutorIA Island: autók karosszériája (oldalnézeti körvonal × felülnézeti ív, simán összeolvasztva).  A festés (ablak, lámpa, ajtó) a képpontokon számolódik az autok.js-ben.
import numpy as np, json, sys
from allat_modell import M
from ember_modell import smax, sm
def poli(x, y, P):  # előjeles távolság sokszögtől
    P = np.array(P, float); d = np.full(x.shape, 1e9); s = np.ones(x.shape)
    for i in range(len(P)):
        a, b = P[i], P[i - 1]; ex, ey = b[0] - a[0], b[1] - a[1]; wx, wy = x - a[0], y - a[1]; t = np.clip((wx * ex + wy * ey) / (ex * ex + ey * ey), 0, 1); d = np.minimum(d, (wx - ex * t) ** 2 + (wy - ey * t) ** 2)
        c1, c2, c3 = y >= a[1], y < b[1], ex * wy > ey * wx; f = (c1 & c2 & c3) | (~c1 & ~c2 & ~c3); s = np.where(f, -s, s)
    return s * np.sqrt(d)
T = {
 'auto0': dict(p=[(-2.08, .40), (-2.12, .78), (-2.04, .98), (-1.86, 1.24), (-1.58, 1.41), (-.80, 1.47), (.02, 1.45), (.36, 1.35), (1.02, .97), (1.76, .84), (2.04, .70), (2.11, .46), (2.02, .26), (-2.0, .26)], ov=.95, w=.89, tet=.62, kor=1.30),
 'auto1': dict(p=[(-2.10, .44), (-2.14, .92), (-2.08, 1.16), (-1.96, 1.50), (-1.72, 1.66), (-.80, 1.71), (.05, 1.69), (.34, 1.58), (.94, 1.14), (1.84, 1.02), (2.08, .84), (2.14, .54), (2.04, .32), (-2.0, .32)], ov=1.12, w=.93, tet=.70, kor=1.34),
 'auto2': dict(p=[(-2.16, .42), (-2.18, 1.0), (-2.16, 1.82), (-2.04, 1.94), (-.9, 1.97), (.62, 1.95), (.96, 1.82), (1.52, 1.12), (1.96, .98), (2.12, .80), (2.16, .50), (2.06, .30), (-2.04, .30)], ov=1.12, w=.94, tet=.86, kor=1.36)}
KI = {}
for nev, q in T.items():
    for ti, (h, db) in enumerate(((.030, 2300), (.055, 420))):
        m = M((-2.3, 2.3), (.10, 2.1), (-1.12, 1.12), h)
        def test(P, q=q):
            x, y, z = P[..., 0], P[..., 1], np.abs(P[..., 2]); d1 = poli(x, y, q['p']) - .02; w = q['w'] - .10 * (np.abs(x) / 2.1) ** 5 - np.clip((y - q['ov']) / .52, 0, 1.2) * (q['w'] - q['tet']) - np.clip(.42 - y, 0, .2) * .25; d2 = z - w; k = .13; return smax(d1, d2, k)
        m.rak(test, (-2.25, .2, -1), (2.25, 2.05, 1), '#ffffff', .001)
        for s in (-1, 1):
            c = np.array([s * q['kor'], .335]); m.rak(lambda P: np.maximum(np.hypot(P[..., 0] - c[0], P[..., 1] - c[1]) - .40, .52 - np.abs(P[..., 2])), (c[0] - .42, .0, -1.1), (c[0] + .42, .8, 1.1), '#ffffff', .03, ki=True)
        if ti == 0:
            xa = {'auto0': .62, 'auto1': .60, 'auto2': 1.02}[nev]; m.e((xa, q['ov'] + .07, q['w'] + .07), (.07, .075, .095), '#ffffff', .03); m.e((xa, q['ov'] + .07, -q['w'] - .07), (.07, .075, .095), '#ffffff', .03)
        KI[nev + ('t' if ti else '')] = m.kesz(db, nev + ('t' if ti else ''))
s = json.dumps(KI, separators=(',', ':')); open(sys.argv[1], 'w').write('/* TutorIA Island – autók karosszériája (készíti: eszkozok/varos_teszt/auto_modell.py, ne szerkeszd kézzel) */\nObject.assign(MODELL_ADAT, ' + s + ');\n'); print('KB', len(s) // 1024)
