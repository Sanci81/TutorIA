# A „terkepjel” feladat domborzati térképe: python3 terkep_rajz.py  → terkep1.webp (440×310 egység, S-szeres felbontás)
# Saját rajz: magasságmodell, domborzatárnyékolás, színezés; a jelek helye a chat.html DM.terkepjel J táblájával egyezik.
import numpy as np, cairocffi as cairo, cv2, math, random
S = 3.2; W, H = 440, 310; w, h = int(W * S), int(H * S); rn = np.random.default_rng(7); random.seed(7)
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); X, Y = xx / S, yy / S
def zaj(cella, mag=1, ridge=False):
    ki = np.zeros((h, w), np.float32); a = 1.; o = 0
    for k in range(5):
        c = cella / 2 ** k; n = rn.random((int(H / c) + 4, int(W / c) + 4)).astype(np.float32); f = cv2.resize(n, (int((n.shape[1]) * c * S), int(n.shape[0] * c * S)), interpolation=cv2.INTER_CUBIC)[:h, :w]
        f = 1 - np.abs(f * 2 - 1) if ridge else f; ki += a * f; o += a; a *= .5
    return np.clip(ki / o, 0, 1) * mag
def bez(p):  # köbös Bézier-lánc → pontok
    ki = []
    for i in range(0, len(p) - 1, 3):
        a, b, c, d = map(np.array, p[i:i + 4]); t = np.linspace(0, 1, 60)[:, None]; ki.append((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d)
    return np.concatenate(ki)
FOLYO = bez([(104, 62), (150, 66), (172, 98), (214, 96), (262, 94), (262, 130), (292, 150), (312, 164), (306, 178), (318, 200)])
TO = bez([(272, 222), (268, 190), (306, 178), (338, 184), (380, 186), (406, 204), (397, 232), (390, 262), (352, 272), (318, 266), (286, 264), (274, 250), (272, 222)])
UT1 = bez([(0, 158), (60, 150), (110, 160), (160, 164), (210, 168), (236, 146), (250, 96), (262, 60), (300, 62), (440, 104)]); UT2 = bez([(212, 162), (224, 210), (208, 262), (214, 310)]); UTT = bez([(150, 140), (154, 150), (158, 156), (164, 164)])
SIN = bez([(0, 292), (90, 282), (190, 286), (260, 290), (330, 294), (380, 290), (440, 282)]); ERDO = bez([(8, 198), (40, 172), (128, 178), (150, 206), (166, 230), (142, 272), (104, 276), (62, 282), (14, 280), (4, 250), (0, 230), (0, 210), (8, 198)])
def maszk(p, vast=None):
    m = np.zeros((h, w), np.uint8); q = np.round(np.array(p) * S * 8).astype(np.int32)
    if vast is None: cv2.fillPoly(m, [q], 255, cv2.LINE_AA, 3)
    else: cv2.polylines(m, [q], False, 255, max(1, int(vast * S)), cv2.LINE_AA, 3)
    return m
def tav(m): return cv2.distanceTransform(255 - m, cv2.DIST_L2, 5) / S
dF, dT = tav(maszk(FOLYO, 1)), tav(maszk(TO)); torz = (zaj(60) - .5) * 26
hegy = np.exp(-(((X - 62 + torz) / 82) ** 2 + ((Y - 34 + torz * .6) / 46) ** 2) ** 1.25); domb = np.exp(-(((X - 336) / 46) ** 2 + ((Y - 74) / 24) ** 2))
Z = .10 + .10 * (zaj(90) - .5) + .13 * np.clip(hegy * 1.6, 0, 1) + hegy * (.10 + .30 * zaj(34, ridge=True) ** 1.5) + .17 * domb + .035 * (zaj(16) - .5)
Z *= 1 - .75 * np.exp(-(dF / 7) ** 2) * (X > 96); Z -= .05 * np.exp(-(dT / 9) ** 2); Z = np.clip(Z, 0, 1.05); Zs = cv2.GaussianBlur(Z, (0, 0), 2.2)
gy, gx = np.gradient(Zs * 230); N = np.dstack([-gx, -gy, np.ones_like(gx)]); N /= np.linalg.norm(N, axis=2, keepdims=True); L = np.array([-.55, -.60, .58]); arny = np.clip((N @ L.astype(np.float32)), 0, 1)
K = [(0, '#A7CF8C'), (.12, '#B7D898'), (.20, '#D3E2A4'), (.30, '#EFE2AA'), (.42, '#E2C489'), (.55, '#C79C68'), (.68, '#A67E5C'), (.80, '#948479'), (.88, '#EDEBE8'), (1.05, '#FFFFFF')]
rgb = lambda c: [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]; kep = np.dstack([np.interp(Zs, [k[0] for k in K], [rgb(k[1])[c] for k in K]) for c in range(3)]).astype(np.float32)
kep *= (.60 + .66 * arny)[..., None]; kep *= (.985 + .03 * zaj(3))[..., None]
# szintvonalak
for k in np.arange(.18, 1, .055):
    v = np.abs(Zs - k) / (np.hypot(*np.gradient(Zs)) + 1e-5); a = np.clip(1.0 - v / 1.0, 0, 1) * .30 * np.clip((dT - 2) / 4, 0, 1); kep = kep * (1 - a[..., None]) + np.array(rgb('#8A5A2C'), np.float32) * a[..., None]
# tó: mélység a parttól
mt = maszk(TO).astype(np.float32) / 255; be = cv2.distanceTransform((mt > .5).astype(np.uint8) * 255, cv2.DIST_L2, 5) / S; t = np.clip(be / 26, 0, 1)[..., None]; viz = np.array(rgb('#9ADCEB')) * (1 - t) + np.array(rgb('#2F86BE')) * t; viz = viz * (1 + .05 * (zaj(7)[..., None] - .5)); part = np.clip(1 - dT / 3.4, 0, 1)[..., None] * (1 - mt[..., None])
kep = kep * (1 - part * .8) + np.array(rgb('#F3E3B4')) * part * .8; kep = kep * (1 - mt[..., None]) + viz * mt[..., None]
kep = (np.clip(kep, 0, 1) * 255).astype(np.uint8); buf = np.zeros((h, w, 4), np.uint8); buf[..., 0], buf[..., 1], buf[..., 2], buf[..., 3] = kep[..., 2], kep[..., 1], kep[..., 0], 255
sf = cairo.ImageSurface.create_for_data(bytearray(buf.tobytes()), cairo.FORMAT_ARGB32, w, h); c = cairo.Context(sf); c.scale(S, S); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
def szin(q, a=1): r = rgb(q); c.set_source_rgba(*r, a)
def vonal(p, v, q, a=1, dash=None):
    c.save(); c.set_line_width(v); szin(q, a); c.set_dash(dash or []); (c.set_line_cap(cairo.LINE_CAP_BUTT) if dash else None); [c.line_to(*map(float, z)) for z in p]; c.stroke(); c.restore()
def folt(p, q, a=1, kont=None, v=.5):
    c.new_path(); [c.line_to(float(x), float(y)) for x, y in p]; c.close_path(); szin(q, a); c.fill_preserve() if kont else c.fill()
    if kont: szin(kont); c.set_line_width(v); c.stroke()
def ell(x, y, rx, ry, q, a=1): c.new_path(); c.save(); c.translate(x, y); c.scale(rx, ry); c.arc(0, 0, 1, 0, 7); c.restore(); szin(q, a); c.fill()
# szántóföldek
for x, y, bw, bh, a, q, s in [(262, 206, 0, 0, 0, '', 0), (172, 196, 30, 20, .12, '#E9CF7C', '#CDA94E'), (176, 224, 30, 24, .06, '#B9D27E', '#93B457'), (236, 234, 26, 24, -.10, '#EBD78C', '#D0B45E'), (238, 262, 28, 18, -.06, '#A9C96F', '#86AE50'), (178, 254, 26, 20, .04, '#E2B96D', '#C2924A'), (270, 288, 0, 0, 0, '', 0), (424, 252, 22, 24, .10, '#E9CF7C', '#CDA94E'), (408, 272, 0, 0, 0, '', 0), (330, 126, 34, 18, -.05, '#B9D27E', '#93B457'), (370, 134, 30, 20, .08, '#EBD78C', '#D0B45E')]:
    if not bw: continue
    c.save(); c.translate(x, y); c.rotate(a); c.rectangle(-bw / 2, -bh / 2, bw, bh); szin(q, .85); c.fill_preserve(); c.clip(); [vonal([(-bw / 2, k), (bw / 2, k)], .55, s, .55) for k in np.arange(-bh / 2, bh / 2, 2.1)]; c.restore()
# folyó (a tóba nem lóg bele)
c.save(); c.rectangle(0, 0, W, H); [c.line_to(*map(float, z)) for z in TO[::-1]]; c.close_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); n = len(FOLYO)
for v0, v1, q in ((6.5, 13, '#F0E2B2'), (4.6, 10.4, '#3F8FC0'), (2.8, 8, '#7CC6E2')):
    for i in range(n - 1): vonal(FOLYO[i:i + 2], v0 + (v1 - v0) * i / n, q)
for i in range(18, n - 20, 17): vonal(FOLYO[i:i + 7] + np.array([0, (-1) ** i * 1.3]), .7, '#FFFFFF', .65)
c.restore()
c.save(); c.new_path(); [c.line_to(*map(float, z)) for z in TO]; c.close_path(); c.clip()
for x, y in [(296, 214), (322, 206), (352, 200), (376, 214), (300, 236), (330, 250), (356, 254), (380, 238), (318, 230)]: vonal([(x + k * .5, y + math.sin(k * .9) * .9) for k in range(-9, 10)], .75, '#FFFFFF', .6)
c.restore()
# utak
def ut(p, v): vonal(p + np.array([.6, .9]), v + 1.6, '#3B2A12', .25); vonal(p, v + 1.5, '#8E6A34'); vonal(p, v, '#FFF1C9'); vonal(p, v * .16, '#E0BC74', .9, [3, 2.6])
ut(UTT, 2.6); ut(UT2, 4.6); ut(UT1, 5.4); vonal(UT2[:3], 4.6, '#FFF1C9')
# vasút: talpfák + két sín
d = np.cumsum(np.r_[0, np.hypot(*np.diff(SIN, axis=0).T)]); hol = lambda s: np.array([np.interp(s, d, SIN[:, 0]), np.interp(s, d, SIN[:, 1])]); vonal(SIN, 7.2, '#B9AC95'); vonal(SIN, 5.8, '#CFC4AE')
for s in np.arange(1, d[-1], 2.7):
    a, b = hol(s - .3), hol(s + .3); u = (b - a) / np.linalg.norm(b - a); nn = np.array([-u[1], u[0]]); vonal([hol(s) - nn * 2.9, hol(s) + nn * 2.9], 1.0, '#6B4A2C')
for k in (-1.7, 1.7): vonal(SIN + np.array([0, k]), .75, '#3F474E'); vonal(SIN + np.array([0, k - .2]), .25, '#D7DDE2')
# erdő és facsoportok
def lomb(x, y, r, q): ell(x + r * .55, y + r * .75, r * 1.0, r * .55, '#1E3318', .30); ell(x, y, r, r * .96, q[0]); ell(x - r * .22, y - r * .26, r * .70, r * .64, q[1]); ell(x - r * .36, y - r * .44, r * .34, r * .28, q[2], .9)
def fenyo(x, y, r, q):
    ell(x + r * .6, y + r * 1.0, r * .95, r * .42, '#1E3318', .30); c.rectangle(x - r * .12, y + r * .7, r * .24, r * .5); szin('#6B4A2C'); c.fill()
    for k, (b, y0, y1) in enumerate(((1.0, -.35, .95), (.80, -.95, .35), (.56, -1.55, -.35))): folt([(x, y + r * y0 - r * .55), (x + r * b, y + r * y1), (x - r * b, y + r * y1)], q[0]); folt([(x, y + r * y0 - r * .55), (x - r * b * .15, y + r * y1), (x - r * b, y + r * y1)], q[1])
LQ = [('#2F6E3A', '#4B9150', '#86BE6E'), ('#357A40', '#579C58', '#93C878'), ('#2A6236', '#43864B', '#74AE64'), ('#4A7F36', '#6FA44C', '#A9CD74')]; FQ = [('#1F5A3C', '#347C55'), ('#1A4F36', '#2D7049'), ('#256544', '#3E8A60')]
me = maszk(ERDO); pt = []; pr = 0
while len(pt) < 330 and pr < 40000:
    pr += 1; x, y = rn.random() * 168, 170 + rn.random() * 112
    if me[min(h - 1, int(y * S)), min(w - 1, int(x * S))] < 128 or any((x - a) ** 2 + ((y - b) * 1.25) ** 2 < 5.6 ** 2 for a, b in pt): continue
    pt.append((x, y))
fo = [(x, y, 'f' if rn.random() < .62 else 'l', 4.1 + rn.random() * 1.6) for x, y in pt]
for gx0, gy0, k in [(204, 36, 8), (226, 40, 7), (396, 140, 10), (300, 112, 5), (414, 166, 6), (258, 172, 4), (164, 108, 5), (246, 214, 4), (196, 262, 4), (286, 30, 7), (404, 296, 0), (128, 150, 4), (28, 140, 5), (420, 214, 4)]: fo += [(gx0 + rn.normal() * 9, gy0 + rn.normal() * 5, 'l' if rn.random() < .7 else 'f', 3.6 + rn.random() * 1.5) for _ in range(k)]
rajz = [(y + r, (lomb if t == 'l' else fenyo), (x, y, r, random.choice(LQ if t == 'l' else FQ))) for x, y, t, r in fo]
# hegycsúcsok: napos bal oldal, árnyékos jobb oldal, hósapka, gerincvonalak
def csucs(x, y, b, m, ho=.36, mag=0):
    R = random.Random(int(x * 7 + y)); n = 9; f = lambda t, a, z: (a + (x - a) * t, z + (y - m - z) * t)
    bal = [f(i / n, x - b, y) for i in range(n + 1)]; jobb = [f(i / n, x + b * .92, y) for i in range(n + 1)]; bal = [(px + (R.random() - .5) * b * .10 * (0 < i < n), py - (R.random() - .3) * m * .05 * (0 < i < n)) for i, (px, py) in enumerate(bal)]; jobb = [(px + (R.random() - .5) * b * .10 * (0 < i < n), py - (R.random() - .3) * m * .05 * (0 < i < n)) for i, (px, py) in enumerate(jobb)]
    ger = [(x, y - m)] + [(x + (R.random() - .35) * b * .20 + b * .06 * i / 5, y - m + m * i / 6) for i in range(1, 6)] + [(x + b * .10, y)]
    ell(x + b * .30, y + 1, b * 1.0, m * .10, '#2A2A1C', .22)
    def lap(p, q0, q1): g = cairo.LinearGradient(0, y - m, 0, y); g.add_color_stop_rgb(0, *rgb(q0)); g.add_color_stop_rgb(.55, *rgb(q1)); g.add_color_stop_rgb(1, *rgb('#A9B97E' if q0 == '#B9A48C' else '#7D8F5E')); c.new_path(); [c.line_to(*q) for q in p]; c.close_path(); c.set_source(g); c.fill()
    lap(bal + ger[1:], '#B9A48C', '#C6AD88'); lap(jobb + ger[1:], '#76685F', '#8A7763')
    for k in range(7):   # barázdák
        t = .12 + .11 * k; ax, ay = f(1 - t, x - b, y); vonal([(x + (ax - x) * .50, ay + m * .02), (x + (ax - x) * .68, ay + m * .12), (x + (ax - x) * .74, ay + m * .22)], .55, '#8D7558', .55); bx, by = f(1 - t, x + b * .92, y); vonal([(x + (bx - x) * .46, by + m * .02), (x + (bx - x) * .60, by + m * .13), (x + (bx - x) * .80, by + m * .21)], .55, '#54483F', .55)
    if ho:
        a0, b0 = f(1 - ho, x - b, y), f(1 - ho, x + b * .92, y); k = 6; al = [(a0[0] + (b0[0] - a0[0]) * i / k, a0[1] + (b0[1] - a0[1]) * i / k + (m * .10 if i % 2 else -m * .05) * (0 < i < k) * (.7 + R.random() * .6)) for i in range(k + 1)]; kz = next(i for i, q in enumerate(al) if q[0] >= x + b * .02)
        csb = [(x, y - m)] + [q for q in bal[::-1][1:] if q[1] < a0[1]] + al[:kz + 1]; folt(csb, '#FFFFFF'); folt([(x, y - m)] + [q for q in jobb[::-1][1:] if q[1] < b0[1]] + al[kz:][::-1] + [(x + b * .03, al[kz][1] - m * .06)], '#C4D3E3')
for a in sorted([(26, 66, 30, 42, .36), (62, 58, 34, 50, .40), (100, 62, 30, 40, .34), (140, 50, 26, 28, .22), (12, 96, 26, 30, .22), (46, 96, 32, 42, .34), (84, 96, 30, 36, .30), (118, 88, 24, 25, 0), (166, 30, 24, 22, 0)], key=lambda q: q[1]): rajz.append((a[1], csucs, a))
# épületek (ferde felülnézet délről)
def haz(x, y, b, m, te, fal='#F8EBD2', tet='#C9553B', aj=True):
    folt([(x + b, y), (x + b + m * .9, y + 1.6), (x + b + m * .9, y - te * .8), (x + b, y - m - te)], '#2A2A1C', .26); folt([(x, y), (x + b, y), (x + b, y - m), (x, y - m)], fal, 1, '#7F6B4E', .35); c.save(); c.rectangle(x + b * .86, y - m, b * .14, m); szin('#000000', .10); c.fill(); c.restore()
    folt([(x - .9, y - m + .5), (x + b + .9, y - m + .5), (x + b - .3, y - m - te * .62), (x + .3, y - m - te * .62)], tet, 1, '#6E2C1C', .35); folt([(x + .3, y - m - te * .62), (x + b - .3, y - m - te * .62), (x + b - 1.0, y - m - te), (x + 1.0, y - m - te)], tet); folt([(x + .3, y - m - te * .62), (x + b - .3, y - m - te * .62), (x + b - 1.0, y - m - te), (x + 1.0, y - m - te)], '#FFFFFF', .22)
    for k in np.arange(x + 1.2, x + b - .4, 1.5): vonal([(k, y - m + .2), (k, y - m - te * .60)], .18, '#6E2C1C', .5)
    c.rectangle(x + b * .70, y - m - te * 1.25, 1.2, te * .55); szin('#A9583F'); c.fill()
    for f in (.18, .68) if aj else (): c.rectangle(x + b * f, y - m * .72, b * .15, m * .34); szin('#5C8FB0'); c.fill_preserve(); szin('#FFFFFF'); c.set_line_width(.28); c.stroke()
    if aj: c.rectangle(x + b * .43, y - m * .62, b * .15, m * .62); szin('#7A4B2B'); c.fill()
for (x, y), t, f in zip([(178, 176), (192, 182), (180, 191), (194, 198), (221, 176), (236, 182), (222, 193), (236, 198), (183, 207), (222, 210), (250, 190), (205, 152)], ['#C9553B', '#B9472F', '#D26A45', '#C9553B', '#BE4E35', '#D26A45', '#C9553B', '#B9472F', '#D26A45', '#C24F38', '#C9553B', '#C9553B'], ['#F8EBD2', '#F3DDB8', '#FFFFFF', '#F8E3C6', '#FFFFFF', '#F8EBD2', '#F3DDB8', '#FFFFFF', '#F8EBD2', '#F8E3C6', '#F3DDB8', '#FFFFFF']): rajz.append((y, haz, (x, y, 11.5, 5.2, 6.2, f, t)))
def templom(x, y):
    haz(x, y, 21, 9, 9, '#FBF3E2', '#A9452F', False); [folt([(x + k, y - 2), (x + k + 2, y - 2), (x + k + 2, y - 5.6), (x + k + 1, y - 7), (x + k, y - 5.6)], '#4F7FA0') for k in (4.5, 9.2, 13.9)]
    b = 9; folt([(x - b, y + 1), (x, y + 1), (x, y - 21), (x - b, y - 21)], '#FFF9EC', 1, '#7F6B4E', .4); c.rectangle(x - b * .28, y - 21, b * .28, 22); szin('#000000', .10); c.fill(); folt([(x - b - .8, y - 21), (x + .8, y - 21), (x - b / 2, y - 37)], '#A9452F', 1, '#6E2C1C', .4); folt([(x - b / 2, y - 21), (x + .8, y - 21), (x - b / 2, y - 37)], '#000000', .16)
    folt([(x - 6, y + 1), (x - 3, y + 1), (x - 3, y - 4), (x - 4.5, y - 6), (x - 6, y - 4)], '#7A4B2B'); ell(x - 4.5, y - 11, 2, 2, '#FFFFFF'); vonal([(x - 4.5, y - 11), (x - 4.5, y - 12.5)], .35, '#333333'); vonal([(x - 4.5, y - 11), (x - 3.5, y - 11)], .35, '#333333'); folt([(x - 5.8, y - 15), (x - 3.2, y - 15), (x - 3.2, y - 18), (x - 4.5, y - 19.3), (x - 5.8, y - 18)], '#5A4632'); vonal([(x - 4.5, y - 37), (x - 4.5, y - 43)], .8, '#4A4038'); vonal([(x - 6.5, y - 41), (x - 2.5, y - 41)], .8, '#4A4038')
rajz.append((139, templom, (146, 139)))
def torony(x, y, r, m, tet=None):
    g = cairo.LinearGradient(x - r, 0, x + r, 0); [g.add_color_stop_rgb(k, *rgb(q)) for k, q in ((0, '#EFE6D4'), (.35, '#DCD0BA'), (1, '#9C9080'))]; c.rectangle(x - r, y - m, 2 * r, m); c.set_source(g); c.fill(); ell(x, y, r, r * .34, '#9C9080'); c.rectangle(x - r, y - m, 2 * r, m); c.set_source(g); c.fill()
    for k in range(int(m / 2.6)): vonal([(x - r * .8 + (k % 2) * r * .5, y - 1.6 - k * 2.6), (x - r * .4 + (k % 2) * r * .5, y - 1.6 - k * 2.6)], .3, '#7D7263', .55)
    if tet: folt([(x - r - .9, y - m), (x + r + .9, y - m), (x, y - m - r * 2.5)], tet, 1, '#4E2A20', .35); folt([(x, y - m), (x + r + .9, y - m), (x, y - m - r * 2.5)], '#000000', .17)
    else:
        for k in range(4): c.rectangle(x - r + k * r * .58, y - m - 2.2, r * .30, 2.4); szin('#D3C7B1'); c.fill()
    c.rectangle(x - .45, y - m * .62, .9, 2.6); szin('#3C3530'); c.fill()
def fal(x0, x1, y, m, q='#D9CDB7'):
    folt([(x0, y), (x1, y), (x1, y - m), (x0, y - m)], q, 1, '#7D7263', .3); [folt([(k, y - m), (k + 1.5, y - m), (k + 1.5, y - m - 1.8), (k, y - m - 1.8)], q, 1, '#7D7263', .25) for k in np.arange(x0 + .4, x1 - 1, 2.9)]
    for j in range(1, int(m / 2.4)): [vonal([(k, y - j * 2.4), (k + 2.2, y - j * 2.4)], .25, '#8B7F6E', .5) for k in np.arange(x0 + 1 + (j % 2) * 2.4, x1 - 2.5, 5)]
def var(x, y):
    ell(x + 6, y + 3, 42, 9, '#2B2B1A', .22); fal(x - 22, x + 22, y - 10, 10, '#C6B9A2'); torony(x - 23, y - 8, 4.6, 17, '#A9452F'); torony(x + 23, y - 8, 4.6, 17, '#A9452F'); fal(x - 9, x + 9, y - 9, 24, '#E3D8C3'); folt([(x - 9.8, y - 34.6), (x + 9.8, y - 34.6), (x + 6, y - 43), (x - 6, y - 43)], '#A9452F', 1, '#4E2A20', .35)
    for k in (-5, 0, 5): c.rectangle(x + k - .8, y - 28, 1.6, 3.4); szin('#4A5E6B'); c.fill()
    fal(x - 26, x + 26, y, 11); torony(x - 28, y + 1, 5.4, 20); torony(x + 28, y + 1, 5.4, 20); folt([(x - 4.4, y), (x + 4.4, y), (x + 4.4, y - 6), (x, y - 9.6), (x - 4.4, y - 6)], '#4A3524', 1, '#8B7F6E', .8); [vonal([(x + k, y), (x + k, y - 7.6)], .3, '#1E1712') for k in (-2.4, 0, 2.4)]
    vonal([(x, y - 43), (x, y - 52)], .7, '#4A4038'); folt([(x, y - 52), (x + 9, y - 49.8), (x, y - 47.4)], '#D9372B')
rajz.append((84, var, (336, 84)))
def hid(x, y):
    c.save(); c.translate(x, y); c.rotate(math.radians(-74)); b, m = 17, 8.4; c.rectangle(-b + 1, -m + 2.4, 2 * b, 2 * m + 1.5); szin('#10263A', .30); c.fill(); c.rectangle(-b, -m, 2 * b, 2 * m); szin('#BDB09A'); c.fill(); c.rectangle(-b, -m + 2.6, 2 * b, 2 * m - 5.2); szin('#FFF1C9'); c.fill()
    for s in (-1, 1): c.rectangle(-b - 1, s * (m - 1.3) - 1.4, 2 * b + 2, 2.8); szin('#E6DAC4'); c.fill_preserve(); szin('#6F6350'); c.set_line_width(.4); c.stroke(); [vonal([(k, s * (m - 1.3) - 1.2), (k, s * (m - 1.3) + 1.2)], .3, '#8B7F6E') for k in np.arange(-b + 1, b, 3.2)]; [(c.rectangle(k - 1.6, s * (m - 1.3) - 2, 3.2, 4), szin('#CFC1A8'), c.fill_preserve(), szin('#6F6350'), c.set_line_width(.4), c.stroke()) for k in (-b, 0, b)]
    c.restore()
hid(250, 95.4)
def vonat():
    for k, (q, sz) in enumerate((('#D9372B', 17), ('#F4F1EA', 15), ('#F4F1EA', 15))):
        s0 = 192 - k * 17.4; a, b = hol(s0 - sz), hol(s0); u = (b - a) / np.linalg.norm(b - a); c.save(); c.translate(*map(float, a)); c.rotate(math.atan2(u[1], u[0])); c.rectangle(1, -2.2, sz - .6, 5.6); szin('#1A1A12', .28); c.fill(); c.rectangle(0, -9.4, sz - .6, 7.6); szin(q); c.fill_preserve(); szin('#5B4A40'); c.set_line_width(.35); c.stroke(); c.rectangle(0, -11, sz - .6, 1.9); szin('#8E979E' if k else '#A92A20'); c.fill(); c.rectangle(0, -4.2, sz - .6, 1.2); szin('#D9372B' if k else '#F6D266'); c.fill()
        [(c.rectangle(j, -8.2, 2, 2.6), szin('#3E6E8E'), c.fill()) for j in np.arange(1.4, sz - 3, 3.1)]; [(ell(j, -1.3, 1.5, 1.5, '#2B2F33'), ell(j, -1.3, .6, .6, '#C9CED2')) for j in (3, sz - 3.6)]; c.restore()
for z, f, a in sorted(rajz, key=lambda q: q[0]): f(*a)
vonat()
def hajo(x, y): ell(x, y + 2.6, 10, 1.6, '#0F3C5C', .28); folt([(x - 9, y), (x + 9, y), (x + 6, y + 4.4), (x - 6.4, y + 4.4)], '#8A5A30', 1, '#54351B', .4); vonal([(x, y), (x, y - 17)], .8, '#54351B'); folt([(x + .8, y - 1.6), (x + .8, y - 16.4), (x + 8.6, y - 2.2)], '#FFFFFF', 1, '#C9CED2', .3); folt([(x - .8, y - 2), (x - .8, y - 13.6), (x - 6.4, y - 2.4)], '#F39B8B')
hajo(334, 226)
sf.flush(); k = np.frombuffer(bytes(sf.get_data()), np.uint8).reshape(h, w, 4)[..., :3].copy()
vig = 1 - .10 * np.clip((np.hypot((X - W / 2) / (W / 2), (Y - H / 2) / (H / 2)) - .75) / .6, 0, 1); k = (k * vig[..., None]).astype(np.uint8)
cv2.imwrite('/tmp/sz/terkep/terkep1.webp', k, [cv2.IMWRITE_WEBP_QUALITY, 84]); cv2.imwrite('/tmp/sz/kk.jpg', k); import os; print(k.shape, os.path.getsize('/tmp/sz/terkep/terkep1.webp') // 1024, 'KB')
