# TutorIA Island: ELETHU OROSZLAN (him + nosteny), masodik valtozat 2026-12-26: hosszabb, szogletesebb pofa, kis szemek nagy szemoldokivvel, egyenes hatvonal, izmos vall, nagy mancs.
# A fej sajat tere: x jobbra, y fel, z elore, origo a szemek mogott, a koponya kozepen; HO = a fej helye a testen, HS = nagyitas. A festes (szem, orr, szaj, bajuszpottyok) keppontonkent a modell.js-ben.
import numpy as np, json
from allat_modell import M, KI
from cica import kesz
HO = np.array([0, 1.135, .84])
def fej2(m, c, w, d, s=1.0, him=True):
    # 3. valtozat (Sandor mintakepe szerint): magasan ulo szemek, hosszu, szeles orrnyereg, lejjebb ulo haromszog orr, nagy bajuszparna, eros all
    q = lambda x, y, z: tuple(np.array([x, y, z]) * s + HO); R = lambda *a: tuple(np.array(a) * s); K = lambda k: k * s; e = lambda p, r, sz, k, t=False, forg=None, ki=False: m.e(q(*p), R(*r), sz, K(k), t, forg, ki); r = lambda a, b, r1, r2, sz, k, t=False, ki=False: m.r(q(*a), q(*b), r1 * s, r2 * s, sz, K(k), t, ki)
    e((0, .046, -.050), (.106, .098, .125), c, .05); e((0, .082, .026), (.080, .046, .066), c, .045)                          # koponya, homlok
    e((.083, -.004, .034), (.044, .060, .076), c, .045, True); e((.076, -.078, -.012), (.054, .072, .088), c, .05, True)      # jaromcsont, ragoizom
    e((.0520, .0755, .0880), (.0400, .0165, .0300), c, .020, True, (.10, .25, -.16)); e((.0300, .0560, .1080), (.0160, .0130, .0180), c, .016, True)   # szemoldokiv, belso szemzug feletti dudor
    r((0, .066, .072), (0, -.012, .222), .0410, .0350, c, .035); e((0, .016, .150), (.0530, .0240, .095), c, .030, False, (.60, 0, 0))   # orrnyereg: hosszu, szeles, lapos
    e((.0500, -.0100, .1150), (.0290, .0330, .0480), c, .035, True)                                                             # az orrnyereg es a jaromcsont kozti arc: nincs godor a szem alatt
    e((0, -.080, .165), (.068, .052, .085), c, .035); e((.0410, -.0790, .2080), (.0470, .0420, .0510), w, .020, True); e((.069, -.078, .128), (.031, .044, .060), c, .03, True)     # pofa, bajuszparna
    e((0, -.134, .104), (.060, .036, .108), w, .03); e((0, -.146, .184), (.0470, .0350, .0480), w, .025)                       # allkapocs, all
    e((0, -.0385, .2500), (.0430, .0130, .0200), d, .010); e((0, -.0560, .2530), (.0270, .0200, .0165), d, .012); e((0, -.0300, .2300), (.0360, .0180, .0240), c, .016)                # orr: felul szeles, lefele hegyes
    e((.0270, -.0470, .2700), (.0105, .0062, .0120), d, .004, True, (0, 0, -.35), True); r((0, -.0740, .2680), (0, -.1050, .2570), .0030, .0040, d, .006, False, True)
    for a, b in (((.003, -.107, .2560), (.034, -.1215, .2360)), ((.034, -.1215, .2360), (.066, -.1220, .1900)), ((.066, -.1220, .1900), (.086, -.1130, .1300))): r(a, b, .0050, .0050, d, .008, True, True)   # szajvonal
    e((.0635, .0400, .1200), (.0300, .0190, .0200), c, .014, True, (0, 0, .12), True); e((.0620, .0395, .0905), (.0262, .0250, .0250), c, .004, True)                                                       # sekely szemgodor, benne a szem domborulata (a szemet a textura festi)
    r((.0400, .0385, .1190), (.0600, .0605, .1140), .0040, .0060, c, .008, True); r((.0600, .0605, .1140), (.0880, .0490, .0960), .0060, .0050, c, .008, True)                                             # felso szemhej
    r((.0420, .0250, .1190), (.0640, .0185, .1130), .0035, .0042, c, .008, True); r((.0640, .0185, .1130), (.0880, .0350, .0960), .0042, .0040, c, .008, True)                                             # also szemhej
    fx, fy, fz = (.118, .122, -.062) if him else (.108, .132, -.058); f = (-.15, .32, -.42)
    e((fx, fy, fz), (.046, .048, .022), c, .022, True, f); e((fx - .002, fy + .002, fz + .021), (.033, .034, .017), d, .006, True, f, True); e((fx - .006, fy - .036, fz - .004), (.046, .036, .036), c, .02, True)
def bajusz2(m, c, s=1.0):
    m.szal = getattr(m, 'szal', [])
    for i in range(10):
        a = i / 9; x0, y0, z0 = .066 + .008 * np.sin(i * 2), -.092 + .030 * (i % 3) / 2, .236 - .050 * a
        for t in (1, -1): p = np.array([x0, y0, z0]) * s + HO; v = np.array([.85, -.14 - .24 * a + .20 * (i % 3), .10 - .55 * a]); v /= np.linalg.norm(v); L = (.13 + .05 * np.sin(i * 1.7)) * s; p1 = p + v * L * .55 + np.array([0, .006, 0]); p2 = p + v * L + np.array([0, -.022, 0]); f = np.array([t, 1, 1]); m.szal.append((p * f, p1 * f, p2 * f, .0010 * s, m.szin(c)))
def oroszlan2(nev='oroszlan', him=True):
    m = M((-.40, .40), (-.02, 1.42), (-1.20, 1.20), .0070); c, w, d, s = ('#cb8f4e', '#ecdcbc', '#2a1a12', '#4a2a16') if him else ('#d09a58', '#efe2c8', '#2a1a12', '#5a3a20'); v, l = (1.06, 1.05) if him else (.94, .93); e, r, la = m.e, m.r, m.lanc
    # torzs: mely mellkas, egyenes hat, feszes has
    e((0, .790, .18), (.190 * v, .240, .40), c); e((0, .800, -.20), (.160 * v, .172, .38), c, .12); e((0, .825, -.52), (.160 * v, .180, .21), c, .11); la([(0, .985, .34), (0, .945, .05), (0, .925, -.25), (0, .950, -.52)], [.075, .070, .072, .070], c, .10)
    e((.130 * v, .800, .41), (.070, .205, .145), c, .075, True); e((.135 * v, .905, .33), (.045, .10, .10), c, .06, True); e((0, .735, .54), (.128, .175, .12), c, .10); e((0, .640, -.12), (.105, .050, .34), c, .10); e((.112, .715, -.535), (.086, .195, .165), c, .075, True)
    # mellso lab: vall, konyok, csuklo, manes; hatso lab: csipo, terd, sarok, manes
    la([(.140, .735, .435), (.150, .540, .350), (.146, .245, .425), (.146, .085, .445)], [.094 * l, .068 * l, .0500 * l, .0470 * l], c, .06, True); r((.150, .560, .318), (.152, .500, .322), .034, .026, c, .04, True); e((.148, .400, .372), (.056 * l, .120, .058), c, .05, True)
    la([(.128, .730, -.545), (.152, .480, -.415), (.146, .285, -.655), (.146, .085, -.595)], [.108 * l, .068 * l, .0400 * l, .0420 * l], c, .06, True); r((.146, .310, -.690), (.146, .220, -.660), .021, .018, c, .03, True); e((.150, .385, -.520), (.048 * l, .10, .060), c, .05, True, (.75, 0, 0))
    for z in (.505, -.535):
        e((.146, .046, z), (.070 * l, .044, .100), c, .035, True)
        for dx, dz in ((-.050, .060), (-.018, .086), (.018, .086), (.050, .060)):
            e((.146 + dx * l, .037, z + dz), (.0205 * l, .033, .040), c, .008, True); m.pont((.146 + dx * l, .0205, z + dz + .0415), (.0048, .0075, .0150), '#33261d', True)
    la([(0, .905, .44), (0, 1.075, .70)], [.165, .125] if him else [.150, .118], c, .10); e((0, .86, .60), (.10, .14, .09), c, .08)
    fej2(m, c, w, d, 1.10 if him else .97, him); bajusz2(m, '#f7f2e6', 1.10 if him else .97)
    Q = np.array([(0, .945, -.66), (0, .905, -.76), (0, .800, -.865), (0, .660, -.930), (0, .510, -.965), (0, .370, -.990), (0, .240, -1.050)]); tt = np.linspace(0, 6, 25); from scipy.interpolate import CubicSpline; S = CubicSpline(np.arange(7), Q)(tt); la([tuple(a) for a in S], list(np.interp(tt, [0, 1, 2, 3, 6], [.050, .036, .027, .022, .017])), c, .03); e((0, .190, -1.07), (.036, .080, .036), s, .02); kesz(m, 15000 if him else 14000, nev)
if __name__ == '__main__':
    import time; t = time.time(); oroszlan2(); oroszlan2('noszteny', False); json.dump({k: KI[k] for k in ('oroszlan', 'noszteny')}, open('/tmp/w/oro3/cica2.json', 'w')); print(round(time.time() - t), 's')
