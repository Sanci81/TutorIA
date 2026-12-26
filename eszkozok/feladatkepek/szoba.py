# Gyerekszoba az „Olvasd és tedd meg” / „Where is the cat?” feladatokhoz: háttér + külön rétegek (doboz hátulja/eleje, asztal hátulja/eleje)
import sys; sys.path.insert(0, '/tmp/blk'); from seged import *
import cv2, cairocffi as ca
mag = float(sys.argv[1]) if len(sys.argv) > 1 else 2; csak = sys.argv[2].split(',') if len(sys.argv) > 2 else None; W, H = 640, 460; DO = 22.; sd, cd = math.sin(math.radians(DO)), math.cos(math.radians(DO)); rng = np.random.default_rng(9)
sc = uj(W, H, mag, 72, vilag=(1., .97, .92), ero=.38); cam = sc.camera; R = 60.; d = math.radians(DO); cx, cy = 3.2, -2.3
# világ: x jobbra, y hátrafelé, z fel; a (sx, sy) képpont talajpontja: y = (460 - sy) / sd
Y = lambda sy: (460 - sy) / sd * .01
cz = 0.; cam.rotation_euler = (math.pi / 2 - d, 0, 0); ir = Vector((0, math.cos(d), -math.sin(d))); fel = Vector((0, math.sin(d), math.cos(d))); kp = Vector((3.2, 0, 0)) + fel * 2.30; cam.location = kp - ir * R    # a talaj y=0 vonala a kép alján (460)
def kocka(x0, x1, y0, y1, z0, z1, any, nev, kerek=.012, forg=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)); o = bpy.context.object; o.name = nev; o.scale = (x1 - x0, y1 - y0, z1 - z0); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if kerek: b = o.modifiers.new('b', 'BEVEL'); b.width = kerek; b.segments = 3; bpy.ops.object.shade_smooth()
    o.data.materials.append(any.m); return o
def famintas(nev, a, b, c, skala=(1.2, 14, 14), erdes=.42, coat=.25):
    m = An(nev, erdes=erdes, coat=coat); tc = m.n.new('ShaderNodeTexCoord'); mp = m.n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = skala; m.kot(tc.outputs['Object'], mp.inputs['Vector']); z = m.n.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value = 1.6; z.inputs['Detail'].default_value = 8; z.inputs['Roughness'].default_value = .62; z.inputs['Distortion'].default_value = .9; m.kot(mp.outputs[0], z.inputs['Vector']); f = z.outputs[0]; m.szinez(m.rampa(f, [(.30, a), (.50, b), (.72, c)])); m.dudor(f, .10, .008); return m
# ---- padló: deszkák ----
TW, TH = 1700, 1400; K = np.zeros((TH, TW, 3), np.float32); z1 = lambda s, a=1: (lambda k: cv2.resize(k / k.std(), (TW, TH), interpolation=cv2.INTER_CUBIC))(cv2.GaussianBlur(rng.normal(size=(TH // s + 2, TW // (s * a) + 2)).astype(np.float32), (0, 0), .9)); g = z1(5, 16) * .55 + z1(2, 14) * .45; g2 = z1(60, 3); sorm = 100
for j in range(TH // sorm + 1):
    x = -rng.integers(0, 500)
    while x < TW: L = int(rng.integers(420, 760)); t = rng.uniform(.88, 1.10); c = np.array([206, 158, 104.]) * t * np.array([1, rng.uniform(.96, 1.02), rng.uniform(.92, 1.04)]); K[j * sorm:(j + 1) * sorm, max(0, x):max(0, x + L)] = c; K[j * sorm:(j + 1) * sorm, max(0, x):max(0, x + 3)] = (92, 62, 36); x += L
    K[j * sorm:j * sorm + 3] = (92, 62, 36)
K *= (1 + .085 * g + .04 * g2)[..., None]; cv2.imwrite('/tmp/blk/ki/padlo.png', np.clip(K, 0, 255).astype(np.uint8)[..., ::-1]); pa = An('padlo', erdes=.33, coat=.30); pa.kep('/tmp/blk/ki/padlo.png'); FY = Y(292); ob('padlo', [(-.8, -.4, 0), (7.2, -.4, 0), (7.2, FY, 0), (-.8, FY, 0)], [(0, 1, 2, 3)], pa, sima=False, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
# ---- fal: tapéta finom mintával, lambéria, szegély ----
sf = ca.ImageSurface(ca.FORMAT_RGB24, 1600, 1000); x = ca.Context(sf); x.set_source_rgb(.965, .915, .80); x.paint()
for j in range(18):
    for i in range(26): a, b = i * 64 + (j % 2) * 32, j * 58 + 20; x.save(); x.translate(a, b); x.set_source_rgba(.90, .80, .60, .55); [(x.save(), x.rotate(q * math.pi / 2.5), x.move_to(0, 0), x.curve_to(4, -4, 5, -10, 0, -13), x.curve_to(-5, -10, -4, -4, 0, 0), x.fill(), x.restore()) for q in range(5)]; x.set_source_rgba(.96, .62, .42, .8); x.arc(0, 0, 2.4, 0, 7); x.fill(); x.restore()
sf.write_to_png('/tmp/blk/ki/tapeta.png'); fa = An('fal', erdes=.9, fenye=.1); fa.kep('/tmp/blk/ki/tapeta.png'); FH = 3.9; ob('fal', [(-.8, FY, 0), (7.2, FY, 0), (7.2, FY, FH), (-.8, FY, FH)], [(0, 1, 2, 3)], fa, sima=False, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
fe = An('feher', '#fbf7ee', erdes=.35, coat=.3); kocka(-.8, 7.2, FY - .035, FY, 0, .24, fe, 'szegely', .012); kocka(-.8, 7.2, FY - .05, FY, .92, .985, fe, 'lec', .012); la = An('lamb', '#e9f0ea', erdes=.45, coat=.2); kocka(-.8, 7.2, FY - .018, FY, .2, .93, la, 'lamb', 0)
for i in range(18): a = -.8 + i * .45; kocka(a + .05, a + .40, FY - .030, FY - .010, .32, .84, la, 'kazetta', .012)
# ---- ablak napfényes kerttel, függöny ----
def wx(sx): return sx * .01
def wz(sy): return (292 - sy) / cd * .01
def erdokep():
    s = ca.ImageSurface(ca.FORMAT_RGB24, 480, 500); x = ca.Context(s); gr = ca.LinearGradient(0, 0, 0, 380); gr.add_color_stop_rgb(0, .45, .72, .95); gr.add_color_stop_rgb(1, .86, .95, 1); x.set_source(gr); x.paint(); r = np.random.default_rng(3)
    for cxx, cyy, m in ((130, 90, 1.1), (330, 140, .8)):
        for k in range(9): x.set_source_rgba(1, 1, 1, .55); x.arc(cxx + r.normal(0, 38) * m, cyy + r.normal(0, 8), (16 + r.uniform(0, 16)) * m, 0, 7); x.fill()
    for lay, (y0, c) in enumerate(((300, (.55, .76, .52)), (350, (.42, .66, .36)), (410, (.36, .60, .27)))):
        x.move_to(0, 500); [x.line_to(a, y0 + 18 * math.sin(a * .012 + lay * 2) + 8 * math.sin(a * .03 + lay)) for a in range(0, 485, 5)]; x.line_to(480, 500); x.set_source_rgb(*c); x.fill()
    for cxx, cyy, m in ((95, 330, 1.2), (400, 350, 1.5), (300, 330, .7)):
        x.set_source_rgb(.36, .25, .16); x.rectangle(cxx - 5 * m, cyy, 10 * m, 70 * m); x.fill()
        for k in range(230): a, b = r.normal(0, 24) * m, r.normal(0, 20) * m; q = .75 + .35 * (-b / (40 * m)) + r.uniform(-.1, .1); x.set_source_rgba(.24 * q, .52 * q, .20 * q, .85); x.arc(cxx + a, cyy - 12 * m + b, r.uniform(4, 9) * m, 0, 7); x.fill()
    s.write_to_png('/tmp/blk/ki/kert.png')
erdokep(); ke = An('kert', '#000000', erdes=1, fenye=0); t = ke.kep('/tmp/blk/ki/kert.png', cel=None); ke.kot(t.outputs[0], ke.p.inputs['Emission Color']); ke.p.inputs['Emission Strength'].default_value = 1.05; x0, x1, za, zf = wx(240), wx(344), wz(146), wz(40); ob('kert', [(x0, FY - .012, za), (x1, FY - .012, za), (x1, FY - .012, zf), (x0, FY - .012, zf)], [(0, 1, 2, 3)], ke, sima=False, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
for a, b, c_, e in ((x0 - .06, x0 + .02, za - .06, zf + .06), (x1 - .02, x1 + .06, za - .06, zf + .06), (x0 - .06, x1 + .06, zf - .02, zf + .06), (x0 - .06, x1 + .06, za - .06, za + .02), ((x0 + x1) / 2 - .018, (x0 + x1) / 2 + .018, za, zf), (x0, x1, (za + zf) / 2 - .018, (za + zf) / 2 + .018)): kocka(a, b, FY - .06, FY - .012, c_, e, fe, 'ablak', .008)
kocka(x0 - .12, x1 + .12, FY - .20, FY, za - .10, za - .05, fe, 'parkany', .012)
fu = An('fugg', '#5fb3a0', erdes=.8, sss=.25, sssr=(.03, .05, .05)); ru = An('rud', '#c79a55', erdes=.35, coat=.3); cso([(x0 - .34, FY - .15, zf + .16), (x1 + .34, FY - .15, zf + .16)], .024, ru, simit=False, nev='karnis')
for s, xa in ((1, x0 - .28), (-1, x1 + .28)):
    V, F = [], []; n, m = 60, 24
    for j in range(m + 1):
        v = j / m; sz = .42 * (1 - .34 * math.exp(-((v - .60) / .20) ** 2)); 
        for i in range(n + 1): u = i / n; V.append((xa + s * u * sz, FY - .15 + .035 * math.sin(u * 30) * (.5 + .5 * v) + .01 * math.sin(v * 9 + u * 5), zf + .15 - v * (zf - za + .42)))
    for j in range(m):
        for i in range(n): q = j * (n + 1) + i; F.append((q, q + 1, q + n + 2, q + n + 1))
    ob('fuggony', V, F, fu)
# ---- polc játékokkal a jobb falon, kép a bal falon, növény ----
vil = famintas('vilagos', '#c08a4e', '#d9a566', '#ecc48c'); sot = famintas('sotet', '#8a5a2c', '#a9743e', '#c79356')
pz = wz(112); kocka(wx(420), wx(590), FY - .26, FY, pz - .035, pz, vil, 'polc', .008)
for i, (sz, h, w) in enumerate((('#d8574a', .34, .065), ('#4a90c9', .38, .055), ('#f0b13c', .31, .07), ('#5aa86a', .36, .05), ('#8b6cc4', .33, .06), ('#e98b52', .37, .055))): b = An('kv%d' % i, sz, erdes=.5, coat=.15); a = wx(430) + sum(q[2] + .006 for q in (('', 0, .065), ('', 0, .055), ('', 0, .07), ('', 0, .05), ('', 0, .06), ('', 0, .055))[:i]); kocka(a, a + w, FY - .22, FY - .03, pz, pz + h, b, 'konyv', .006)
va = An('vaza', '#e9e4da', erdes=.3, coat=.6); gomb((wx(566), FY - .13, pz + .09), (.085, .085, .10), va, 'vaza'); lv = An('lv', '#4f9a45', erdes=.45, sss=.1, coat=.2)
for i in range(16): a = i * 2.4; l = .26 + .1 * math.sin(i * 1.7); cso([(wx(566), FY - .13, pz + .16), (wx(566) + .5 * l * math.cos(a), FY - .13 + .3 * l * math.sin(a) - .02, pz + .16 + l * .75), (wx(566) + l * math.cos(a), FY - .13 + .5 * l * math.sin(a) - .04, pz + .16 + l * (.85 - .5 * abs(math.cos(a))))], .016, lv, r2=.004, nev='lev')
ks = famintas('keret', '#7a4c26', '#9a6636', '#b98450')
def kepkeret(sx0, sx1, sy0, sy1, fest):
    s = ca.ImageSurface(ca.FORMAT_RGB24, 400, 400); x = ca.Context(s); fest(x); ut = '/tmp/blk/ki/kep_%d.png' % sx0; s.write_to_png(ut); m = An('kep%d' % sx0, erdes=.6); m.kep(ut); a, b, c_, e = wx(sx0), wx(sx1), wz(sy1), wz(sy0); ob('kepl', [(a, FY - .03, c_), (b, FY - .03, c_), (b, FY - .03, e), (a, FY - .03, e)], [(0, 1, 2, 3)], m, sima=False, uv=[(0, 0), (1, 0), (1, 1), (0, 1)]); t = .045
    for q in ((a - t, a, c_ - t, e + t), (b, b + t, c_ - t, e + t), (a - t, b + t, e, e + t), (a - t, b + t, c_ - t, c_)): kocka(q[0], q[1], FY - .055, FY - .01, q[2], q[3], ks, 'keret', .008)
def hajo(x): g = ca.LinearGradient(0, 0, 0, 400); g.add_color_stop_rgb(0, .55, .80, .95); g.add_color_stop_rgb(.6, .95, .93, .82); x.set_source(g); x.paint(); x.set_source_rgb(.20, .52, .70); x.rectangle(0, 255, 400, 145); x.fill(); x.set_source_rgb(.98, .97, .93); x.move_to(200, 70); x.line_to(200, 235); x.line_to(110, 235); x.fill(); x.set_source_rgb(.90, .36, .28); x.move_to(208, 95); x.line_to(208, 235); x.line_to(285, 235); x.fill(); x.set_source_rgb(.52, .30, .16); x.move_to(100, 248); x.line_to(300, 248); x.line_to(268, 290); x.line_to(130, 290); x.fill(); x.set_source_rgba(1, 1, 1, .5); [(x.rectangle(20 + q * 90, 320 + (q % 2) * 26, 60, 5), x.fill()) for q in range(4)]
kepkeret(60, 150, 42, 122, hajo)
# ---- szőnyeg ----
RY = Y(388); sf = ca.ImageSurface(ca.FORMAT_RGB24, 1000, 1000); x = ca.Context(sf); szk = [(.95, .92, .84), (.42, .68, .74), (.97, .95, .90), (.93, .62, .42), (.97, .95, .90), (.42, .68, .74), (.90, .95, .94)]
for q, c in zip((500, 490, 430, 405, 385, 330, 312), szk): x.set_source_rgb(*c); x.arc(500, 500, q, 0, 7); x.fill()
for i in range(24): a = i * math.pi / 12; x.set_source_rgb(.93, .62, .42); x.arc(500 + 455 * math.cos(a), 500 + 455 * math.sin(a), 11, 0, 7); x.fill()
sf.write_to_png('/tmp/blk/ki/szony.png'); sz = An('szony', erdes=1, fenye=.05); sz.kep('/tmp/blk/ki/szony.png'); sz.dudor(sz.zaj(120, 3, .6, 0, 'UV'), .9, .02); V, F, U = [(3.2, RY, .024)], [], [(.5, .5)]; n = 120
for r, z in ((1, .024), (1.004, .0)):
    for i in range(n): a = 2 * math.pi * i / n; V.append((3.2 + 2.66 * r * math.cos(a), RY + .80 * r * math.sin(a), z)); U.append((.5 + .5 * math.cos(a), .5 + .5 * math.sin(a)))
F = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + i, 1 + n + i, 1 + n + (i + 1) % n, 1 + (i + 1) % n) for i in range(n)]; ob('szonyeg', V, F, sz, sima=False, uv=U)
# ---- kartondoboz (külön elöl / hátul) ----
kt = An('karton', erdes=.82, fenye=.15); z = kt.zaj(3.2, 7, .6); kt.szinez(kt.rampa(z, [(.3, '#b98650'), (.55, '#cc9a62'), (.8, '#dcb07a')])); kt.dudor(kt.zaj(70, 2), .12, .004); bx0, bx1, by0, by1, bh = .80, 2.20, Y(348), Y(348) + 1.02, .72; t = .022
kocka(bx0, bx1, by1 - t, by1, 0, bh, kt, 'dh_hat', .004); kocka(bx0, bx0 + t, by0, by1, 0, bh, kt, 'dh_bal', .004); kocka(bx1 - t, bx1, by0, by1, 0, bh, kt, 'dh_job', .004); kocka(bx0, bx1, by0, by1, .004, .02, kt, 'dh_alj', 0); kocka(bx0 - .005, bx1 + .005, by0 - .002, by0 + t, 0, bh, kt, 'de_elol', .004)
def ful(nev, p0, p1, ki, L, emel):   # behajtható fül: p0-p1 él, kifelé irány, hossz, emelés
    p0, p1, ki = Vector(p0), Vector(p1), Vector(ki); v = (ki * math.cos(emel) + Vector((0, 0, 1)) * math.sin(emel)) * L; b = (p1 - p0).normalized() * .05; V = [p0, p1, p1 + v - b, p0 + v + b]; o = ob(nev, V, [(0, 1, 2, 3)], kt, sima=False); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = t; s.offset = 0
ful('dh_f1', (bx0, by0, bh), (bx0, by1, bh), (-1, 0, 0), .36, .30); ful('dh_f2', (bx1, by0, bh), (bx1, by1, bh), (1, 0, 0), .36, .30); ful('de_f4', (bx0, by0, bh), (bx1, by0, bh), (0, -1, 0), .30, -.95)
sza = An('szalag', '#e9d5a6', erdes=.25, coat=.5); kocka(1.42, 1.58, by0 - .004, by0 + .004, 0, bh - .24, sza, 'de_szal', 0); je = An('jel', '#7a5228', erdes=.8)
for a in (1.78, 1.94): cso([(a, by0 - .008, .14), (a, by0 - .008, .36)], .010, je, simit=False, nev='de_ny'); cso([(a - .045, by0 - .008, .30), (a, by0 - .008, .37), (a + .045, by0 - .008, .30)], .010, je, simit=False, nev='de_ny')
cso([(1.72, by0 - .008, .10), (2.00, by0 - .008, .10)], .010, je, simit=False, nev='de_ny')
# ---- asztal ----
ax0, ax1, ay0, ay1, ah = 3.42, 5.98, Y(354) - .04, Y(354) + 1.00, 1.30; kocka(ax0, ax1, ay0, ay1, ah - .075, ah, vil, 'ae_lap', .022); L = .10
for i, (a, b) in enumerate(((ax0 + .10, ay0 + .08), (ax1 - .10 - L, ay0 + .08))): kocka(a, a + L, b, b + L, 0, ah - .07, vil, 'ae_lab', .014)
for i, (a, b) in enumerate(((ax0 + .10, ay1 - .08 - L), (ax1 - .10 - L, ay1 - .08 - L))): kocka(a, a + L, b, b + L, 0, ah - .07, vil, 'ah_lab', .014)
kocka(ax0 + .18, ax1 - .18, ay0 + .10, ay0 + .14, ah - .21, ah - .07, vil, 'ae_kava', .008); kocka(ax0 + .18, ax1 - .18, ay1 - .14, ay1 - .10, ah - .21, ah - .07, vil, 'ah_kava', .008)
gm = An('fg', '#e9b04a', erdes=.3, coat=.5); gomb(((ax0 + ax1) / 2, ay0 + .085, ah - .14), .030, gm, 'ae_fogo', 3)
# ---- fény ----
nap((.42, .50, -.76), 2.7, (1, .93, .82), 5); feny((-1.0, -4.5, 5.0), (3, 2, .5), 4.0, 210, (1, .97, .92)); feny((7.5, -3, 4.0), (3, 2, .5), 4.0, 110, (.92, .96, 1))
RET = {'hatter': lambda n: not n[:3] in ('dh_', 'de_', 'ae_', 'ah_'), 'doboz_hat': lambda n: n[:3] == 'dh_', 'doboz_elol': lambda n: n[:3] == 'de_', 'asztal_hat': lambda n: n[:3] == 'ah_', 'asztal_elol': lambda n: n[:3] == 'ae_'}
for k, f in RET.items():
    if csak and k not in csak: continue
    for o in sc.objects:
        if o.type in ('MESH', 'CURVE'): o.visible_camera = bool(f(o.name))
    sc.render.film_transparent = k != 'hatter'; ment(f'/tmp/blk/ki/szoba_{k}.png')
