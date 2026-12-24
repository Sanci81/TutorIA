# TutorIA Island: utasszállító repülőgép (SDF -> háló).  python3 repulo_modell.py ../repulo_adat.js
import numpy as np, json, sys
from allat_modell import M
from ember_modell import sm, smax
KI = {}
for ti, (h, db) in enumerate(((.115, 6500), (.26, 900))):
    m = M((-17.5, 17.5), (-3.2, 7.4), (-16.4, 16.4), h); f, k, o, g = '#f7f8f8', '#2f6fd1', '#f2a93a', '#c9ced3'
    # törzs: x > 10,4 felett hosszan elnyúló, lefelé hajló, mai orrforma; hátul felfelé szűkülő farok
    def torzs(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]; fe = np.clip((x - 10.4) / 6.1, 0, 1); ha = np.clip((-x - 6.5) / 9.5, 0, 1); r = 1.95 * np.maximum(1 - fe ** 2.05, .0) ** .70 * (1 - .82 * ha ** 1.5); yc = -.60 * fe ** 1.75 + 1.15 * ha ** 1.6; return np.where(x > 16.42, x - 16.35, np.where(x < -16.2, -x - 16.0, (np.hypot(y - yc, z) - np.maximum(r, .04)) * .72))
    m.rak(torzs, (-16.3, -2.2, -2.2), (16.6, 3, 2.2), f, .05)
    def szarny(x0, sw, c0, c1, y0, dih, th0, th1, z0, z1):
        def q(P):
            x, y, z = P[..., 0], P[..., 1], np.abs(P[..., 2]); t = np.clip((z - z0) / (z1 - z0), 0, 1); xc = x0 - sw * t; c = c0 + (c1 - c0) * t; u = np.clip(np.abs(x - xc) / c, 0, 1); th = (th0 + (th1 - th0) * t) * np.sqrt(np.maximum(1 - u ** 2, .0)) + .015; return np.maximum(np.maximum((np.abs(x - xc) - c), (np.abs(y - (y0 + dih * t)) - th)), np.maximum(z - z1, z0 - z)) * .7
        return q
    m.rak(szarny(1.2, 6.4, 2.9, .95, -1.0, 1.25, .34, .12, .8, 15.6), (-7, -1.8, -15.7), (4.4, .9, 15.7), f, .22)
    m.rak(szarny(-13.6, 2.3, 1.45, .62, .95, .35, .16, .08, .2, 5.6), (-17, .6, -5.8), (-11.8, 1.8, 5.8), f, .10)
    def farok(P): x, y, z = P[..., 0], P[..., 1], np.abs(P[..., 2]); t = np.clip((y - 1.3) / 5.6, 0, 1); xc = -12.6 - 3.0 * t; c = 2.3 - 1.25 * t; u = np.clip(np.abs(x - xc) / c, 0, 1); return np.maximum(np.maximum(np.abs(x - xc) - c, z - .17 * np.sqrt(np.maximum(1 - u ** 2, 0)) - .015), np.maximum(y - 6.9, 1.2 - y)) * .7
    m.rak(farok, (-17.2, 1.2, -.4), (-10, 7, .4), k, .10)
    for s in (-1, 1):
        # hajtómű: vaskos, elöl lekerekített gondola üreges beömlővel, hátul szűkülő fúvóka; felül pilon tartja a szárnyon
        def gondola(P, s=s):
            x, y, z = P[..., 0], P[..., 1], P[..., 2]; ro = np.hypot(y + 2.02, z - s * 5.2); t = np.clip((x + 1.15) / 4.45, 0, 1); R = 1.08 * (1 - .46 * (1 - t) ** 1.9) - .16 * np.clip((t - .90) / .10, 0, 1) ** 2; d = np.maximum(ro - R, np.maximum(x - 3.30, -1.15 - x)); return np.maximum(d, -np.maximum(ro - .80, 1.62 - x)) * .8
        m.rak(gondola, (-1.4, -3.3, s * 5.2 - 1.3), (3.5, -.8, s * 5.2 + 1.3), f, .03)
        def pilon(P, s=s):
            x, y, z = P[..., 0], P[..., 1], P[..., 2]; return np.maximum(np.maximum(np.abs(z - s * 5.2) - .11, np.abs(y + 1.02) - .42), np.abs(x - .55 - (y + 1.0) * 1.3) - 1.35) * .7
        m.rak(pilon, (-1.8, -1.6, s * 5.2 - .3), (2.9, -.5, s * 5.2 + .3), g, .06)
    KI['repulo' + ('t' if ti else '')] = m.kesz(db, 'repulo' + ('t' if ti else ''))
s = json.dumps(KI, separators=(',', ':')); open(sys.argv[1], 'w').write('/* TutorIA Island – repülőgép (készíti: eszkozok/varos_teszt/repulo_modell.py) */\nObject.assign(MODELL_ADAT, ' + s + ');\n'); print('KB', len(s) // 1024)
