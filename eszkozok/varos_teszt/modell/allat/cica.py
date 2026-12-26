# TutorIA Island: nagymacskák élethű fejjel és testtel (oroszlán, nőstény, tigris).  python3 cica.py → KI szótár; a festés (szem, orr, száj, bajuszpöttyök) képpontonként a modell.js-ben
import numpy as np
from allat_modell import M, KI
def test(m, c, w, vast=1.0, lab=1.0):
    e, r, l = m.e, m.r, m.lanc
    e((0, .80, .16), (.185 * vast, .235, .42), c); e((0, .775, -.24), (.165 * vast, .185, .36), c, .10); e((0, .81, -.52), (.180 * vast, .215, .25), c, .10); e((0, .985, .34), (.085, .065, .20), c, .12); e((0, .955, -.45), (.10, .07, .22), c, .10)
    e((.125, .82, .42), (.080, .22, .145), c, .07, True); e((0, .76, .54), (.135, .185, .13), c, .10); e((.120, .70, -.55), (.090, .215, .175), c, .07, True); e((0, .635, -.20), (.10, .05, .30), c, .10)
    l([(.145, .72, .44), (.150, .52, .37), (.146, .27, .445), (.146, .085, .45)], [.088 * lab, .066 * lab, .050 * lab, .046 * lab], c, .06, True); l([(.135, .70, -.53), (.150, .47, -.41), (.146, .285, -.625), (.146, .08, -.575)], [.108 * lab, .074 * lab, .041 * lab, .042 * lab], c, .06, True); r((.146, .30, -.655), (.146, .20, -.63), .022, .018, c, .03, True)
    for z in (.515, -.515):
        e((.146, .048, z), (.066 * lab, .046, .095), c, .035, True)
        for dx, dz in ((-.047, .055), (-.017, .078), (.017, .078), (.047, .055)): e((.146 + dx * lab, .036, z + dz), (.0185 * lab, .030, .036), c, .010, True)
def fej(m, c, w, d, o=(0, 0, 0), s=1.0, ful='kerek', orr=1.0):
    ox, oy, oz = o; H = np.array([0, 1.13, .80]); q = lambda x, y, z: tuple((np.array([x, y, z]) - H) * s + H + np.array(o)); R = lambda *a: tuple(np.array(a) * s); K = lambda k: k * s
    m.e(q(0, 1.180, .755), R(.122, .108, .150), c, K(.05)); m.e(q(0, 1.120, .775), R(.128, .110, .135), c, K(.05))        # koponya
    m.e(q(.080, 1.108, .850), R(.062, .072, .085), c, K(.045), True)                                                       # járomcsont, pofa
    m.e(q(0, 1.216, .862), R(.080, .036, .062), c, K(.035)); m.e(q(.050, 1.207, .892), R(.038, .021, .030), c, K(.018), True, (.15, .1, -.20))   # homlok, szemöldökív
    m.r(q(0, 1.183, .900), q(0, 1.139, 1.040), K(.049), K(.041), c, K(.030)); m.e(q(0, 1.150, .985), R(.058, .036, .100 * orr), c, K(.030), False, (.30, 0, 0))  # orrnyereg: széles, lapos
    m.e(q(.036, 1.088, 1.022), R(.049, .044, .062), w, K(.022), True); m.e(q(.052, 1.078, .965), R(.050, .047, .070), c, K(.030), True)   # bajuszpárnák
    m.e(q(0, 1.036, .955), R(.062, .036, .100), w, K(.025)); m.e(q(0, 1.026, 1.030), R(.037, .032, .034), w, K(.020))                     # állkapocs, áll
    m.e(q(0, 1.133, 1.078), R(.0365, .0185, .020), d, K(.008)); m.e(q(0, 1.120, 1.082), R(.021, .020, .017), d, K(.008))                   # orr
    m.e(q(.021, 1.124, 1.099), R(.0085, .0065, .012), d, K(.004), True, None, True); m.r(q(0, 1.106, 1.094), q(0, 1.066, 1.086), K(.0035), K(.0045), d, K(.006), False, True)  # orrlyuk, orr alatti barázda
    m.lanc([], [], c) if False else None
    for a, b in (((.004, 1.064, 1.084), (.034, 1.050, 1.066)), ((.034, 1.050, 1.066), (.066, 1.052, 1.020)), ((.066, 1.052, 1.020), (.088, 1.066, .955))): m.r(q(*a), q(*b), K(.0055), K(.0055), d, K(.008), True, True)  # szájvonal
    m.e(q(.0605, 1.170, .935), R(.030, .020, .026), c, K(.014), True, None, True)                                          # szemgödör
    m.e(q(.0590, 1.1685, .9075), R(.0262, .0255, .0255), d, K(.002), True)                                                # szemgolyó (festés a shaderben)
    m.r(q(.034, 1.1700, .9350), q(.059, 1.1920, .9310), K(.0055), K(.0070), c, K(.006), True); m.r(q(.059, 1.1920, .9310), q(.087, 1.1740, .9120), K(.0070), K(.0055), c, K(.006), True)  # felső szemhéj
    m.r(q(.036, 1.1600, .9340), q(.062, 1.1480, .9280), K(.0050), K(.0055), c, K(.006), True); m.r(q(.062, 1.1480, .9280), q(.086, 1.1640, .9120), K(.0055), K(.0050), c, K(.006), True)  # alsó szemhéj
    fx, fy, fz = (.108, 1.268, .735); m.e(q(fx, fy, fz), R(.050, .054, .022), c, K(.022), True, (-.18, .30, -.38)); m.e(q(fx - .002, fy + .002, fz + .021), R(.035, .038, .017), d, K(.006), True, (-.18, .30, -.38), True); m.e(q(fx, fy - .034, fz - .005), R(.046, .036, .034), c, K(.02), True)
def bajusz(m, c, o=(0, 0, 0), s=1.0):
    H = np.array([0, 1.13, .80]); m.szal = getattr(m, 'szal', [])
    for i in range(9):
        a = i / 8; x0, y0, z0 = .066 + .008 * np.sin(i * 2), 1.072 + .030 * (i % 3) / 2, 1.045 - .040 * a
        for t in (1, -1): p = (np.array([x0, y0, z0]) - H) * s + H + np.array(o); v = np.array([.85, -.10 - .28 * a + .25 * (i % 3), .12 - .55 * a]); v /= np.linalg.norm(v); L = (.13 + .05 * np.sin(i * 1.7)) * s; p1 = p + v * L * .55 + np.array([0, .006, 0]); p2 = p + v * L + np.array([0, -.018, 0]); f = np.array([t, 1, 1]); m.szal.append((p * f, p1 * f, p2 * f, .0013 * s, m.szin(c)))
def kesz(m, db, nev):
    d = m.kesz(db, nev); sz = getattr(m, 'szal', [])
    if sz:
        import base64; de = lambda b, t: np.frombuffer(base64.b64decode(b), t); k = d['k']; P = de(d['p'], '<i2').reshape(-1, 3) / 32000 * k; N = de(d['n'], '<i1').reshape(-1, 3); I = de(d['i'], '<u2').reshape(-1, 3); R = de(d['r'], '<u1'); P, N, I, R = [P], [N], [I], [R]; n = len(P[0])
        for a, b, c, r, ci in sz:
            u = np.cross(c - a, (0, 1, .1)); u /= np.linalg.norm(u); v = np.cross(c - a, u); v /= np.linalg.norm(v); pts, nn = [], []
            for q, rr in ((a, r), (b, r * .8), (c, r * .2)):
                for j in range(3): w = np.cos(j * 2.094) * u + np.sin(j * 2.094) * v; pts.append(q + w * rr); nn.append(w * 127)
            f = [(i * 3 + j, i * 3 + (j + 1) % 3, i * 3 + 3 + j) for i in range(2) for j in range(3)] + [(i * 3 + (j + 1) % 3, i * 3 + 3 + (j + 1) % 3, i * 3 + 3 + j) for i in range(2) for j in range(3)]; P.append(np.array(pts)); N.append(np.array(nn)); I.append(np.array(f) + n); R.append(np.full(9, ci)); n += 9
        b6 = lambda a, t: base64.b64encode(np.ascontiguousarray(a.astype(t)).tobytes()).decode(); d.update(p=b6(np.round(np.concatenate(P) / k * 32000), '<i2'), n=b6(np.concatenate(N), '<i1'), i=b6(np.concatenate(I), '<u2'), r=b6(np.concatenate(R), '<u1'))
    KI[nev] = d
def oroszlan(nev='oroszlan', him=True):
    m = M((-.36, .36), (-.02, 1.40), (-1.18, 1.16), .0072 if him else .0072); c, w, d, s = ('#cf9d58', '#ecdcbc', '#2a1a12', '#4a2a16') if him else ('#d3a566', '#efe2c8', '#2a1a12', '#5a3a20')
    test(m, c, w, 1.04 if him else .94, 1.0 if him else .92); m.lanc([(0, .90, .46), (0, 1.06, .66)], [.165, .125] if him else [.158, .128], c, .10); m.e((0, .86, .60), (.10, .14, .09), c, .08)
    fej(m, c, w, d, s=1.08 if him else .96); bajusz(m, '#f7f2e6', s=1.08 if him else .96)
    m.lanc([(0, .93, -.72), (0, .80, -.88), (0, .55, -.99), (0, .36, -1.02), (0, .24, -1.07)], [.040, .028, .021, .018, .018], c, .04); m.e((0, .19, -1.09), (.036, .080, .036), s, .02); kesz(m, 11000, nev)
if __name__ == '__main__':
    import sys, json, zlib, base64, time; t = time.time(); oroszlan(); oroszlan('noszteny', False); print(round(time.time() - t), 's')
    KI2 = {k: KI[k] for k in ('oroszlan', 'noszteny') if k in KI}; json.dump(KI2, open('/tmp/sz/modell3/cica.json', 'w'))
