# Húzható tárgyak a gyerekszobához (egy atlaszban): négy labda, plüssmaci, plüsscica, plüsskutya, alma, könyv, játékautó, kalap, kacsa
import sys; sys.path.insert(0, '/tmp/blk'); from seged import *
from skimage.measure import marching_cubes; import fast_simplification as fs, cv2, cairocffi as ca
mag = float(sys.argv[1]) if len(sys.argv) > 1 else 3; CW = 84; OSZ, SOR = 6, 2; W, H = CW * OSZ, CW * SOR; sc = uj(W, H, mag, 96, vilag=(1., .98, .95), ero=.55); rng = np.random.default_rng(2)
def sm(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def el(P, c, r): q = P - np.array(c, float); r = np.array(r, float); k0 = np.linalg.norm(q / r, axis=-1); k1 = np.linalg.norm(q / (r * r), axis=-1) + 1e-9; return k0 * (k0 - 1) / k1
def cap(P, a, b, r1, r2): a, b = np.array(a, float), np.array(b, float); d = b - a; t = np.clip(((P - a) @ d) / (d @ d), 0, 1); return np.linalg.norm(P - a - d * t[..., None], axis=-1) - (r1 + (r2 - r1) * t)
def cella(i): return (CW * (i % OSZ) + CW / 2, CW * (i // OSZ) + CW / 2 + 4)
def pluss(nev, reszek, i, any, ho=1.45, db=7000, gy=26, h=.75, sug=.0016):   # SDF-részek → háló → szőr (Cycles hajszálak)
    cx, cy = cella(i); ax = [np.arange(a, b, h) for a, b in ((-38, 38), (-40, 32), (-34, 22))]; G = np.stack(np.meshgrid(*ax, indexing='ij'), -1).astype(np.float32); D = None
    for f, k in reszek: d = f(G); D = d if D is None else sm(D, d, k)
    v, f, _, _ = marching_cubes(D, 0, spacing=(h,) * 3); v += np.array([a[0] for a in ax]); f = f[:, ::-1]; v, f = fs.simplify(v.astype(np.float32), f.astype(np.int32), max(0, 1 - 9000 / len(f)), agg=2); o = ob(nev, [S(cx + p[0], cy + p[1], p[2]) for p in v], f[:, ::-1], any)
    ps = o.modifiers.new('sz', 'PARTICLE_SYSTEM'); s = ps.particle_system.settings; s.type = 'HAIR'; s.count = db; s.hair_length = ho * .01; s.hair_step = 3; s.child_type = 'INTERPOLATED'; s.child_percent = gy; s.rendered_child_count = gy; s.child_length = 1; s.roughness_1 = .004; s.roughness_2 = .010; s.roughness_endpoint = .012; s.clump_factor = .25; s.root_radius = sug; s.tip_radius = sug * .35; s.radius_scale = 1.; s.brownian_factor = .006; s.tangent_factor = .0; s.normal_factor = ho * .01 * .30; s.render_step = 3; s.display_step = 2; return o
def szoranyag(nev, a, b): m = An(nev, a, erdes=.75, fenye=.12, sss=0); z = m.zaj(24, 3); m.szinez(m.rampa(z, [(.3, a), (.7, b)])); return m
fen = An('fekete', '#120c0a', erdes=.08, coat=1.); feh = An('csill', '#ffffff', izz='#ffffff', izze=1.2); 
def szemek(i, L, r=1.75):
    cx, cy = cella(i)
    for x, y, z in L: gomb(S(cx + x, cy + y, z), r * .01, fen, 'szem', 4); gomb(S(cx + x - .55, cy + y - .65, z - r * .86), r * .0030, feh, 'szcs', 2)
# 0–3: labdák – gumilabda körbefutó fehér sávval és csillaggal
def labda(i, szin, vil):
    cx, cy = cella(i); s = ca.ImageSurface(ca.FORMAT_RGB24, 1200, 600); x = ca.Context(s); x.set_source_rgb(*[int(szin[q:q + 2], 16) / 255 for q in (1, 3, 5)]); x.paint(); x.set_source_rgb(.98, .97, .94); x.rectangle(0, 246, 1200, 108); x.fill(); x.set_source_rgb(*[int(vil[q:q + 2], 16) / 255 for q in (1, 3, 5)]); x.rectangle(0, 262, 1200, 10); x.rectangle(0, 328, 1200, 10); x.fill()
    for a in range(8):
        x.save(); x.translate(75 + a * 150, 300); x.move_to(0, -25); [x.line_to((25 if q % 2 == 0 else 10.5) * math.sin(q * math.pi / 5), -(25 if q % 2 == 0 else 10.5) * math.cos(q * math.pi / 5)) for q in range(1, 10)]; x.close_path(); x.fill(); x.restore()
    ut = f'/tmp/blk/ki/labda{i}.png'; s.write_to_png(ut); m = An('labda%d' % i, erdes=.20, coat=.65, sss=.05); m.kep(ut); V, F, U = [], [], []; n, k = 64, 40; R = Euler((math.radians(24), math.radians(-22), math.radians(20))).to_matrix()
    for j in range(k + 1):
        for q in range(n + 1): t, f = math.pi * j / k, 2 * math.pi * q / n; p = R @ Vector((math.sin(t) * math.cos(f), math.sin(t) * math.sin(f), math.cos(t))); V.append(Vector(S(cx, cy, 0)) + p * .25); U.append((q / n, 1 - j / k))
    ob('labda', V, [(j * (n + 1) + q, (j + 1) * (n + 1) + q, (j + 1) * (n + 1) + q + 1, j * (n + 1) + q + 1) for j in range(k) for q in range(n)], m, uv=U)
for i, (a, b) in enumerate((('#df2f24', '#a81c16'), ('#2f7fd6', '#1b579c'), ('#f7c021', '#cf9206'), ('#35a552', '#1f7436'))): labda(i, a, b)
# 4: plüssmaci
E_ = lambda c, r: (lambda P: el(P, c, r)); C_ = lambda a, b, r1, r2: (lambda P: cap(P, a, b, r1, r2)); T2 = lambda f: (lambda P: f(np.concatenate([np.abs(P[..., :1]), P[..., 1:]], -1)))
ba, vi = szoranyag('mbarna', '#a86f38', '#d39f60'), szoranyag('mvilagos', '#ecd0a0', '#fbe9c8'); i = 4; cx, cy = cella(i)
pluss('maci', [(E_((0, 9, 0), (17, 17, 14)), 1), (E_((0, -15, 0), (16, 14, 13.5)), 6), (T2(E_((12.2, -26.5, 1), (6.2, 6.2, 3.6))), 3), (T2(C_((14, 2, -2), (20, 14, -9), 5.8, 5.2)), 4), (T2(C_((10, 20, -5), (15.5, 21, -17), 7.4, 7.2)), 4)], i, ba)
pluss('macipofa', [(E_((0, -11.0, -11.2), (7.4, 5.8, 5.2)), 1), (T2(E_((12.4, -26.4, -1.6), (3.6, 3.7, 1.5))), .1), (E_((0, 9.5, -11.6), (9.5, 10.5, 3.2)), .1), (T2(E_((15.8, 21.2, -23.2), (4.9, 4.9, 1.6))), .1)], i, vi, .85, 3600)
szemek(i, ((-6.2, -17.6, -13.4), (6.2, -17.6, -13.4)), 2.25); gomb(S(cx, cy - 13.0, -17.6), (.037, .024, .026), fen, 'orr', 4); vo = An('fonal', '#3a2114', erdes=.7)
for s in (1, -1): cso([S(cx, cy - 11.2, -18.9), S(cx, cy - 9.2, -18.7), S(cx + s * 2.0, cy - 7.8, -18.1), S(cx + s * 4.2, cy - 8.8, -17.0)], .0062, vo, nev='szaj')
ma = An('masni', '#d8322b', erdes=.5, sss=.15, coat=.1)
for s in (1, -1): o = gomb(S(cx + s * 6.2, cy - 1.4, -15.8), (.066, .030, .044), ma, 'masni', 4, (0, s * .28, 0))
gomb(S(cx, cy - 1.4, -17.4), .024, ma, 'masni', 3)
# 5: plüsscica (vörös cirmos)
na, kr, cs = szoranyag('cnar', '#ea8a34', '#fbb868'), szoranyag('ckrem', '#f6e3c6', '#fff6e6'), szoranyag('ccsik', '#bb5a1a', '#d9762a'); i = 5; cx, cy = cella(i)
def kup(a, b, r1, r2): return C_(a, b, r1, r2)
pluss('cica', [(E_((0, 10, 1), (14, 17, 13)), 1), (E_((0, -14, -1), (15.4, 12.8, 12.6)), 5), (T2(kup((9.6, -21, 0), (13.4, -33.5, 1), 5.6, .9)), 2.4), (T2(C_((6.4, 12, -8), (6.8, 25, -13), 4.6, 4.8)), 3), (C_((11, 22, 6), (24, 22, 2), 4.0, 3.8), 3), (C_((24, 22, 2), (28, 10, 0), 3.8, 3.5), 2), (C_((28, 10, 0), (25.5, 0, 0), 3.5, 3.0), 2)], i, na, 1.35)
pluss('cicapofa', [(T2(E_((3.4, -9.4, -12.0), (4.4, 3.7, 3.2))), 1), (E_((0, -6.6, -11.0), (4.2, 3.2, 3.0)), 2), (E_((0, 7, -11.6), (7.2, 11, 3.4)), .1), (T2(E_((6.8, 26.2, -15.2), (4.4, 3.2, 3.4))), .1), (C_((26.4, 3.2, 0), (25.3, -1.0, 0), 3.5, 3.1), .1)], i, kr, .80, 3400)
def csik(nev, L, r): pluss(nev, [(C_(a, b, r, r * .6), .5) for a, b in L], i, cs, 1.5, 1700, 20, .6)
csik('cicacsik', [((0, -27.0, -5.5), (0, -21.5, -11.2)), ((-4.2, -26.2, -6), (-3.4, -21.8, -10.9)), ((4.2, -26.2, -6), (3.4, -21.8, -10.9)), ((-15.2, -12.5, -3), (-11.2, -11.6, -9.4)), ((15.2, -12.5, -3), (11.2, -11.6, -9.4)), ((-14.6, -8.0, -3), (-11.0, -8.0, -8.6)), ((14.6, -8.0, -3), (11.0, -8.0, -8.6)), ((-13.8, 4, -2), (-9.2, 6, -9.6)), ((13.8, 4, -2), (9.2, 6, -9.6)), ((-14.3, 11, -2), (-10.4, 12.4, -8.9)), ((14.3, 11, -2), (10.4, 12.4, -8.9)), ((24.4, 14.8, .4), (30.0, 14.4, -1)), ((25.4, 7.6, .4), (30.6, 8.2, -1)), ((17, 18.4, 1), (17.4, 22, -2.6))], 1.35)
ro = An('rozsa', '#e88f86', erdes=.35, coat=.3, sss=.2); zo = An('zoldsz', '#3f8f46', erdes=.08, coat=1.)
for x in (-6.4, 6.4): gomb(S(cx + x, cy - 15.6, -12.4), .0300, zo, 'szem', 4); gomb(S(cx + x, cy - 15.6, -14.2), (.0165, .0130, .0230), fen, 'pup', 3); gomb(S(cx + x - 1.0, cy - 16.8, -15.4), .0062, feh, 'szcs', 2)
gomb(S(cx, cy - 11.9, -15.7), (.0260, .017, .0175), ro, 'orr', 3); [gomb(S(cx + s * 10.9, cy - 25.2, -3.6), (.026, .010, .052), ro, 'ful', 3, (0, s * .30, 0)) for s in (1, -1)]; ba_ = An('bajusz', '#fff8ea', erdes=.4)
for s in (1, -1): [cso([S(cx + s * 5.4, cy - 9.6 + q * 1.5, -14.9), S(cx + s * 12, cy - 10.6 + q * 2.5, -15.6), S(cx + s * 18, cy - 10.2 + q * 3.8, -13.6)], .0030, ba_, nev='baj', bevr=1) for q in range(3)]; cso([S(cx, cy - 10.4, -16.5), S(cx + s * .5, cy - 8.5, -16.5), S(cx + s * 2.2, cy - 7.7, -16.0), S(cx + s * 4.0, cy - 9.1, -15.2)], .0052, vo, nev='szaj')
# 6: plüsskutya (lógó fülek, fehér mellény)
kb, kf, ks_ = szoranyag('ktan', '#d59a57', '#efc284'), szoranyag('kfeh', '#f7efe0', '#ffffff'), szoranyag('ksot', '#7d4a24', '#a3683a'); i = 6; cx, cy = cella(i)
pluss('kutya', [(E_((0, 10, 1), (14.4, 16.5, 13)), 1), (E_((0, -15, -1), (14.6, 13.2, 12.8)), 5), (T2(C_((6.8, 12, -8), (7.2, 25, -13.5), 4.9, 5.1)), 3), (T2(C_((11.5, 19, -3), (14.5, 24.5, -10), 6.2, 4.6)), 4), (C_((12, 17, 9), (23, 4, 6), 3.4, 2.4), 3)], i, kb, 1.35)
pluss('kutyapofa', [(E_((0, -9.6, -12.4), (8.0, 6.2, 6.4)), 1), (C_((0, -13, -11.6), (0, -25.6, -6.6), 2.9, 2.0), 3), (E_((0, 7, -11.6), (7.6, 11, 3.4)), .1), (T2(E_((7.2, 26.0, -16.2), (4.8, 3.4, 3.2))), .1), (C_((21.8, 5.4, 6.2), (23.2, 3.6, 6), 3.0, 2.5), .1)], i, kf, .85, 3800)
pluss('kutyaful', [(T2(C_((12.4, -22.5, 0), (18.6, -14, -2), 3.4, 5.2)), 1), (T2(C_((18.6, -14, -2), (18.4, -4.5, -4), 5.2, 4.8)), 4)], i, ks_, 1.6, 3200)
szemek(i, ((-6.2, -17.4, -13.2), (6.2, -17.4, -13.2)), 2.5); gomb(S(cx, cy - 12.6, -19.0), (.045, .030, .031), fen, 'orr', 4); ny = An('nyelv', '#ea6f74', erdes=.25, coat=.6, sss=.2); gomb(S(cx, cy - 4.0, -17.8), (.030, .014, .036), ny, 'nyelv', 4)
for s in (1, -1): cso([S(cx, cy - 10.2, -19.9), S(cx, cy - 7.6, -19.6), S(cx + s * 2.6, cy - 6.0, -18.6), S(cx + s * 5.1, cy - 7.4, -17.0)], .0062, vo, nev='szaj')
ny2 = An('nyakorv', '#2f7fd6', erdes=.35, coat=.4); bpy.ops.mesh.primitive_torus_add(major_radius=.120, minor_radius=.016, location=S(cx, cy - 2.6, -2.6), rotation=(.22, 0, 0)); o = bpy.context.object; o.scale = (1, .98, 1.2); o.data.materials.append(ny2.m); bpy.ops.object.shade_smooth(); ar = An('arany', '#f0b93a', erdes=.2, fem=.9); gomb(S(cx, cy + 2.6, -16.4), (.028, .010, .028), ar, 'biléta', 4)
# 7: alma
i = 7; cx, cy = cella(i); N = 600; yy, xx = np.mgrid[0:N, 0:N * 2].astype(np.float32); z2 = lambda s, a: (lambda k: cv2.resize(k / k.std(), (N * 2, N), interpolation=cv2.INTER_CUBIC))(cv2.GaussianBlur(rng.normal(size=(N // (s * a) + 2, N * 2 // s + 2)).astype(np.float32), (0, 0), .9)); cs_ = z2(9, 9) * .5 + z2(4, 12) * .5; v = yy / N; pir = np.clip(.80 + .34 * np.sin(xx / N * 3.1 + .6) + .22 * cs_ - .9 * np.exp(-(v / .10) ** 2) - .55 * np.exp(-((1 - v) / .09) ** 2), 0, 1)[..., None]; K = np.array([233, 190, 74.]) + (np.array([196, 24, 28.]) - np.array([233, 190, 74.])) * pir; K *= (1 + .05 * cs_)[..., None]; pt = rng.random((N, N * 2)) > .9986; pt = cv2.GaussianBlur(pt.astype(np.float32), (0, 0), 1.3) * 5; K += (np.array([250, 226, 160.]) - K) * np.clip(pt, 0, .8)[..., None]; cv2.imwrite('/tmp/blk/ki/alma.png', np.clip(K, 0, 255).astype(np.uint8)[..., ::-1])
am = An('alma', erdes=.22, coat=.7, sss=.08, sssr=(.05, .02, .01)); am.kep('/tmp/blk/ki/alma.png'); V, F, U = [], [], []; n, k = 72, 52
for j in range(k + 1):
    t = math.pi * j / k; r = math.sin(t) * (1 + .10 * math.cos(t)) + .0; yv = math.cos(t) * .93 - .34 * math.exp(-(math.sin(t) / .36) ** 2) * (1 if t < 1.57 else -.42)
    for q in range(n + 1): f = 2 * math.pi * q / n; b = 1 + .022 * math.cos(5 * f + .4) * (.3 + max(0, -math.cos(t)) * 1.7); V.append(S(cx + 24.5 * r * b * math.cos(f), cy + 2 - 24 * yv, 24.5 * r * b * math.sin(f))); U.append((q / n, 1 - j / k))
ob('alma', V, [(j * (n + 1) + q, j * (n + 1) + q + 1, (j + 1) * (n + 1) + q + 1, (j + 1) * (n + 1) + q) for j in range(k) for q in range(n)], am, uv=U); sr = An('szar', '#5f3f22', erdes=.7); cso([S(cx, cy - 8, 0), S(cx + .6, cy - 20, 0), S(cx + 3.4, cy - 31, -1)], .015, sr, r2=.024, nev='almaszar')
if os.path.exists('/tmp/blk/ki/levelke.png'):
    lm = An('alev', erdes=.35, coat=.4); lm.kep('/tmp/blk/ki/levelke.png'); V, F, U = [], [], []; nv, nu = 30, 10; o0 = Vector(S(cx + 1.6, cy - 24, -1)); e, o_ = Vector((.92, -.10, .36)).normalized(), Vector((-.30, -.45, .80)).normalized()
    for j in range(nv + 1):
        v = j / nv; w = .30 * math.sin(math.pi * v ** .8) ** .9
        for q in range(nu + 1): u = q / nu * 2 - 1; V.append(o0 + (e * v + o_ * u * w + e.cross(o_) * (.16 * u * u * (1 - v) - .30 * v * v)) * .20); U.append((u * w / 1.1 + .5, v))
    ob('almalevel', V, [(j * (nu + 1) + q, j * (nu + 1) + q + 1, (j + 1) * (nu + 1) + q + 1, (j + 1) * (nu + 1) + q) for j in range(nv) for q in range(nu)], lm, uv=U)
# 8: könyv
i = 8; cx, cy = cella(i); s = ca.ImageSurface(ca.FORMAT_RGB24, 600, 760); x = ca.Context(s); x.set_source_rgb(.16, .42, .70); x.paint(); x.set_source_rgb(.98, .80, .26); x.set_line_width(9); x.rectangle(34, 34, 532, 692); x.stroke(); x.select_font_face('Nunito', 0, 1); x.set_font_size(190)
for a, t_, c in ((64, 'A', (.98, .42, .32)), (232, 'B', (.99, .84, .34)), (400, 'C', (.52, .84, .52))): x.set_source_rgb(*c); x.move_to(a, 300); x.show_text(t_)
x.set_source_rgb(.97, .95, .88); [(x.rectangle(140, 420 + q * 60, 320 - (q == 2) * 110, 18), x.fill()) for q in range(3)]; s.write_to_png('/tmp/blk/ki/borito.png')
bo = An('borito', erdes=.38, coat=.4); bo.kep('/tmp/blk/ki/borito.png'); kk = An('kotes', '#1d4f88', erdes=.4, coat=.35); lp = An('lapok', '#f6efdc', erdes=.8); tc = lp.n.new('ShaderNodeTexCoord'); wv = lp.n.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 60; wv.bands_direction = 'Y'; lp.kot(tc.outputs['Object'], wv.inputs['Vector']); lp.dudor(wv.outputs[1] if len(wv.outputs) > 1 else wv.outputs[0], .5, .003); R = Euler((math.radians(-14), math.radians(-7), math.radians(-34))).to_matrix(); c0 = Vector(S(cx, cy, 0))
def doboz(x0, x1, y0, y1, z0, z1, m, uv=False):
    V = [c0 + R @ Vector((a, b, c_)) for a in (x0, x1) for b in (y0, y1) for c_ in (z0, z1)]; F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]; o = ob('konyv', V, F, m, sima=False); 
    if uv: L = o.data.uv_layers.new(name='uv'); [setattr(L.data[l], 'uv', ((V.index(o.data.vertices[o.data.loops[l].vertex_index].co) >> 2), (V.index(o.data.vertices[o.data.loops[l].vertex_index].co) & 1))) for l in range(len(o.data.loops))] if False else None
    return o
hw, hh, ht = .200, .255, .042; doboz(-hw + .012, hw - .010, -ht + .010, ht - .010, -hh + .012, hh - .012, lp); doboz(-hw, hw, ht - .010, ht, -hh, hh, kk); doboz(-hw, hw, -ht, -ht + .010, -hh, hh, kk); doboz(-hw - .006, -hw + .012, -ht, ht, -hh, hh, kk)
V = [c0 + R @ Vector((a, -ht - .001, b)) for a, b in ((-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh))]; ob('boritokep', V, [(0, 1, 2, 3)], bo, sima=False, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
# 9: játékautó
i = 9; cx, cy = cella(i); pi_ = An('autop', '#d92b22', erdes=.18, coat=1.); uv_ = An('uveg', '#a9d6ee', erdes=.06, coat=1.); gu = An('gumi', '#1c1b1b', erdes=.6); kr_ = An('krom', '#e8e8e8', erdes=.18, fem=.95); lm_ = An('lampa', '#fff2b8', erdes=.1, coat=1, izz='#ffe9a0', izze=.35); A = Euler((math.radians(16), 0, math.radians(-32))).to_matrix(); c0 = Vector(S(cx, cy + 6, 0)); 
h = .9; ax = [np.arange(a, b, h) for a, b in ((-34, 34), (-24, 18), (-18, 18))]; G = np.stack(np.meshgrid(*ax, indexing='ij'), -1).astype(np.float32)
def rbox(P, c, b, r): q = np.abs(P - np.array(c)) - (np.array(b) - r); return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - r
D = sm(rbox(G, (0, 4, 0), (30, 8.5, 14.5), 7), rbox(G, (-3, -7, 0), (16.5, 9.5, 12.6), 7.5), 7)
for wx_ in (-18, 18): D = np.maximum(D, -(np.hypot(G[..., 0] - wx_, G[..., 1] - 11) - 8.0 + np.where(np.abs(G[..., 2]) > 8, 0, 99)))
v, f, _, _ = marching_cubes(D, 0, spacing=(h,) * 3); v += np.array([a[0] for a in ax]); f = f[:, ::-1]; TA = lambda p: c0 + A @ Vector((p[0] * .01, p[2] * .01, -p[1] * .01)); ob('auto', [TA(p) for p in v], f[:, ::-1], pi_)
def adob(c, b, r, m, nev='autor', seg=4):
    V = []; bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.name = nev; o.scale = (2 * b[0] * .01, 2 * b[2] * .01, 2 * b[1] * .01); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); bv = o.modifiers.new('b', 'BEVEL'); bv.width = r * .01; bv.segments = seg; o.matrix_world = Matrix.Translation(TA(c)) @ A.to_4x4(); bpy.ops.object.shade_smooth(); o.data.materials.append(m.m); return o
adob((-3, -8.6, 0), (12.6, 5.2, 12.85), 2.6, uv_); adob((-3, -8.6, 0), (16.75, 4.9, 9.4), 2.6, uv_); adob((-2.6, -8.6, 0), (1.3, 6.4, 12.95), .3, pi_); adob((29, 9.6, 0), (2.6, 2.0, 13), 1.4, kr_); adob((-29, 9.6, 0), (2.6, 2.0, 13), 1.4, kr_)
for s in (1, -1): gomb(TA((28.6, 3.4, s * 8.6)), (.022, .030, .030), lm_, 'lampa', 4, (0, 0, math.radians(-32))); cso([TA((2.6, 1.6, s * 14.6)), TA((6.4, 1.6, s * 14.6))], .008, kr_, simit=False, nev='kilincs')
for wx_ in (-18, 18):
    for s in (1, -1):
        for rr, vast, m, off in ((7.4, 2.9, gu, 0), (4.3, 3.1, kr_, .25), (1.5, 3.4, pi_, .4)): bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=rr * .01, depth=vast * 2 * .01); o = bpy.context.object; o.name = 'kerek'; o.matrix_world = Matrix.Translation(TA((wx_, 11, s * (12.4 + off)))) @ A.to_4x4() @ Euler((math.pi / 2, 0, 0)).to_matrix().to_4x4(); bv = o.modifiers.new('b', 'BEVEL'); bv.width = .012 if rr > 5 else .005; bv.segments = 3; bpy.ops.object.shade_smooth(); o.data.materials.append(m.m)
# 10: szalmakalap
i = 10; cx, cy = cella(i); sz_ = An('szalma', '#e6bf72', erdes=.6, sss=.1); tc = sz_.n.new('ShaderNodeTexCoord'); b1 = sz_.n.new('ShaderNodeTexBrick'); b1.inputs['Scale'].default_value = 1.; b1.inputs['Color1'].default_value = (*lin('#e9c47a'), 1); b1.inputs['Color2'].default_value = (*lin('#d9ad5c'), 1); b1.inputs['Mortar'].default_value = (*lin('#a97b34'), 1); b1.inputs['Brick Width'].default_value = .022; b1.inputs['Row Height'].default_value = .012; b1.inputs['Mortar Size'].default_value = .0016; sz_.kot(tc.outputs['UV'], b1.inputs['Vector']); sz_.szinez(b1.outputs[0]); sz_.dudor(b1.outputs[1], .7, -.006); c0 = Vector(S(cx, cy + 10, 0)); B = Euler((math.radians(20), math.radians(-6), 0)).to_matrix(); prof = [(0, 25.6), (6, 25.4), (12, 24.0), (15.6, 20.6), (17.2, 14), (18.0, 6), (18.4, 1.6), (20, .4), (26, -.2), (32, -1.2), (36, -2.6), (37, -3.2), (36.6, -3.8), (32, -2.2), (26, -1.2), (19, -.6), (17.4, 1), (16.4, 10), (14, 20), (0, 24)]; V, F, U = [], [], []; n = 96; hossz = 0; elo = prof[0]
for j, (r, y) in enumerate(prof):
    hossz += math.hypot(r - elo[0], y - elo[1]); elo = (r, y)
    for q in range(n + 1): f = 2 * math.pi * q / n; hu = .9 * math.sin(f * 3 + 1) * max(0, (r - 20) / 17); V.append(c0 + B @ Vector((r * .01 * math.cos(f), r * .01 * math.sin(f), (y + hu) * .01))); U.append((q / n * 1.2, hossz * .01))
o = ob('kalap', V, [(j * (n + 1) + q, j * (n + 1) + q + 1, (j + 1) * (n + 1) + q + 1, (j + 1) * (n + 1) + q) for j in range(len(prof) - 1) for q in range(n)], sz_, uv=U); ss_ = o.modifiers.new('s', 'SUBSURF'); ss_.levels = ss_.render_levels = 1
sa = An('szalagk', '#d8436a', erdes=.4, sss=.15, coat=.15); V, F = [], []
for j, (r, y) in enumerate(((18.9, 1.5), (18.75, 4), (18.35, 8.2), (18.2, 8.6))):
    for q in range(n): f = 2 * math.pi * q / n; V.append(c0 + B @ Vector((r * .01 * math.cos(f), r * .01 * math.sin(f), y * .01)))
ob('szalag', V, [(j * n + q, j * n + (q + 1) % n, (j + 1) * n + (q + 1) % n, (j + 1) * n + q) for j in range(3) for q in range(n)], sa)
for s in (1, -1): gomb(c0 + B @ Vector((.115 + s * .046, -.155 - (0 if s > 0 else -.004), .055)), (.050, .018, .030), sa, 'masnik', 4, (0, s * -.25, .55)); cso([c0 + B @ Vector((.115, -.158, .052)), c0 + B @ Vector((.115 + s * .035, -.172, .022)), c0 + B @ Vector((.115 + s * .050, -.190, -.006))], .011, sa, nev='masnik')
gomb(c0 + B @ Vector((.115, -.166, .055)), .018, sa, 'masnik', 3)
# 11: gumikacsa
i = 11; cx, cy = cella(i); kc = An('kacsa', '#ffc81f', erdes=.22, coat=.8, sss=.15, sssr=(.05, .03, .005)); ko_ = An('csor', '#f0761c', erdes=.25, coat=.7, sss=.1); h = .8; ax = [np.arange(a, b, h) for a, b in ((-34, 34), (-34, 30), (-22, 22))]; G = np.stack(np.meshgrid(*ax, indexing='ij'), -1).astype(np.float32); D = sm(el(G, (4, 10, 0), (23, 14.5, 16)), el(G, (-9, -11, 0), (13.6, 13, 12.8)), 6); D = sm(D, cap(G, (18, 4, 0), (29, -6, 0), 8, 2.0), 7); D = sm(D, el(G * np.array([1, 1, -1]) if False else np.concatenate([G[..., :2], np.abs(G[..., 2:])], -1), (7, 6, 14.5), (12, 7.4, 4.2)), 2.4); D = np.maximum(D, G[..., 1] - 21); v, f, _, _ = marching_cubes(D, 0, spacing=(h,) * 3); v += np.array([a[0] for a in ax]); f = f[:, ::-1]; A = Euler((math.radians(8), 0, math.radians(30))).to_matrix(); c0 = Vector(S(cx, cy + 3, 0)); TA = lambda p: c0 + A @ Vector((p[0] * .01, p[2] * .01, -p[1] * .01)); ob('kacsa', [TA(p) for p in v], f[:, ::-1], kc)
gomb(TA((-23, -8.6, 0)), (.078, .066, .024), ko_, 'csor', 4, (0, .10, math.radians(30))); gomb(TA((-22.0, -5.6, 0)), (.064, .056, .017), ko_, 'csor', 4, (0, -.05, math.radians(30)))
for s in (1, -1): gomb(TA((-15.8, -15.0, s * 9.6)), .0225, fen, 'szem', 4); gomb(TA((-17.2, -16.2, s * 11.2)), .0060, feh, 'szcs', 2)
cam = sc.camera; feny((-.8, -5.5, 2.6), (W * .005, 0, -H * .005), 3.0, 330, (1, .97, .92)); feny((W * .01 + 2.5, -4, .5), (W * .005, 0, -H * .005), 3.4, 150, (.92, .96, 1)); nap((.35, .60, -.80), 1.25, (1, .96, .90), 14)
ment('/tmp/blk/ki/targyak.png')
