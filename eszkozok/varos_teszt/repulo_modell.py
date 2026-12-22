# TutorIA Island: utasszállító repülőgép (SDF -> háló).  python3 repulo_modell.py ../repulo_adat.js
import numpy as np, json, sys
from allat_modell import M
from ember_modell import sm, smax
KI = {}
for ti, (h, db) in enumerate(((.115, 6500), (.26, 900))):
    m = M((-17.5, 17.5), (-3.2, 7.4), (-16.2, 16.2), h); f, k, o, g = '#f7f8f8', '#2f6fd1', '#f2a93a', '#c9ced3'
    def torzs(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]; fe = np.clip((x - 10.5) / 5.6, 0, 1); ha = np.clip((-x - 6.5) / 9.5, 0, 1); r = 1.95 * np.sqrt(np.maximum(1 - fe ** 2.2, .0)) * (1 - .82 * ha ** 1.5); yc = -.35 * fe ** 2 + 1.15 * ha ** 1.6; return np.where(x > 15.9, x - 15.78, np.where(x < -16.2, -x - 16.0, (np.hypot(y - yc, z) - np.maximum(r, .05)) * .8))
    m.rak(torzs, (-16.3, -2.2, -2.2), (16.3, 3, 2.2), f, .05)
    def szarny(x0, sw, c0, c1, y0, dih, th0, th1, z0, z1):
        def q(P):
            x, y, z = P[..., 0], P[..., 1], np.abs(P[..., 2]); t = np.clip((z - z0) / (z1 - z0), 0, 1); xc = x0 - sw * t; c = c0 + (c1 - c0) * t; u = np.clip(np.abs(x - xc) / c, 0, 1); th = (th0 + (th1 - th0) * t) * np.sqrt(np.maximum(1 - u ** 2, .0)) + .015; return np.maximum(np.maximum((np.abs(x - xc) - c), (np.abs(y - (y0 + dih * t)) - th)), np.maximum(z - z1, z0 - z)) * .7
        return q
    m.rak(szarny(1.2, 6.4, 2.9, .95, -1.0, 1.25, .34, .12, .8, 15.6), (-7, -1.8, -15.7), (4.4, .9, 15.7), f, .22)
    m.rak(szarny(-13.6, 2.3, 1.45, .62, .95, .35, .16, .08, .2, 5.6), (-17, .6, -5.8), (-11.8, 1.8, 5.8), f, .10)
    def farok(P): x, y, z = P[..., 0], P[..., 1], np.abs(P[..., 2]); t = np.clip((y - 1.3) / 5.6, 0, 1); xc = -12.6 - 3.0 * t; c = 2.3 - 1.25 * t; u = np.clip(np.abs(x - xc) / c, 0, 1); return np.maximum(np.maximum(np.abs(x - xc) - c, z - .17 * np.sqrt(np.maximum(1 - u ** 2, 0)) - .015), np.maximum(y - 6.9, 1.2 - y)) * .7
    m.rak(farok, (-17.2, 1.2, -.4), (-10, 7, .4), k, .10)
    for s in (-1, 1):
        m.r((3.0, -2.0, s * 5.2), (-.3, -1.95, s * 5.2), .92, .72, g, .05); m.r((3.55, -2.0, s * 5.2), (2.6, -2.0, s * 5.2), .62, .62, '#20242a', .02, ki=False); m.e((-14.6 if False else -4.9, .05, s * 15.5), (1.0, .55, .10), o, .08)
    KI['repulo' + ('t' if ti else '')] = m.kesz(db, 'repulo' + ('t' if ti else ''))
s = json.dumps(KI, separators=(',', ':')); open(sys.argv[1], 'w').write('/* TutorIA Island – repülőgép (készíti: eszkozok/varos_teszt/repulo_modell.py) */\nObject.assign(MODELL_ADAT, ' + s + ');\n'); print('KB', len(s) // 1024)
