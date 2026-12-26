# A Blender-képek kivitele: static/feladat/kep/*.webp + koppintható körvonalak → utak.json
import sys, json, cv2, numpy as np, math; sys.path.insert(0, '/tmp/blk'); from maszk import utak; import cairocffi as ca
KI = '/mnt/user-data/outputs/TutorIA/static/feladat/kep/'; B = '/tmp/blk/ki/'; U = {}; Q = [cv2.IMWRITE_WEBP_QUALITY, 88]
def be(n): return cv2.imread(B + n + '.png', -1).astype(np.float32)
def ra(alap, s, x=0, y=0): h, w = s.shape[:2]; a = s[..., 3:] / 255; r = alap[y:y + h, x:x + w]; r[:] = s[..., :3] * a + r * (1 - a); return alap
def ment(n, im, q=88): cv2.imwrite(KI + n + '.webp', np.clip(im, 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, q]); import os; print(n, im.shape, os.path.getsize(KI + n + '.webp') // 1024, 'KB')
def atmenet(h, w, L):  # L: [(hely 0..1, '#rrggbb')] függőleges
    y = np.linspace(0, 1, h); C = np.array([[int(c[i:i + 2], 16) for i in (5, 3, 1)] for _, c in L], float); return np.repeat(np.stack([np.interp(y, [p for p, _ in L], C[:, k]) for k in range(3)], -1)[:, None], w, 1).astype(np.float32)
rng = np.random.default_rng(3)
# 1. Föld + vulkán (640×340, kétszeres)
im = atmenet(680, 1280, [(0, '#070d24'), (1, '#16264f')])
for _ in range(240): x, y = rng.integers(0, 1280), rng.integers(0, 680); r = rng.uniform(.5, 1.7); cv2.circle(im, (int(x), int(y)), int(math.ceil(r)), [float(rng.uniform(150, 255))] * 3, -1, cv2.LINE_AA)
g = cv2.GaussianBlur((be('fold')[..., 3] / 255), (0, 0), 16)[..., None]; im[:, 0:660] += g * np.array([150, 96, 40.]) * .75; ra(im, be('fold'), 0, 0)
v = be('vulkan'); eg = atmenet(680, 600, [(0, '#6fb4e6'), (.36, '#bfe0f2'), (.48, '#fbe6c6'), (1, '#fbe6c6')]); ra(eg, v); m = np.zeros((680, 600), np.uint8); x0, x1, y0, y1, r = 8, 576, 28, 652, 28; cv2.rectangle(m, (x0 + r, y0), (x1 - r, y1), 255, -1); cv2.rectangle(m, (x0, y0 + r), (x1, y1 - r), 255, -1); [cv2.circle(m, c, r, 255, -1, cv2.LINE_AA) for c in ((x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r))]; a = (m / 255.)[..., None]; im[:, 680:1280] = eg * a + im[:, 680:1280] * (1 - a); ment('fold', im)
U['fold'] = utak(B + 'fold_id.png', 2, {'kereg': 2, 'kopeny': 3, 'kulso': 4, 'belso': 1}); U['vulkan'] = utak(B + 'vulkan_id.png', 2, {'kamra': 1, 'kurto': 3, 'krater': 2}); U['vulkan']['krater']['d'] = 'M124 70h44v22h-44Z'
# 2. sejt
im = atmenet(760, 1280, [(0, '#f5fbff'), (1, '#d9ecf3')]); s = be('sejt'); ar = cv2.GaussianBlur(s[..., 3] / 255, (0, 0), 13); ar = np.roll(ar, (12, 5), (0, 1))[..., None]; im *= 1 - .26 * ar; ra(im, s); ment('sejt', im); U['sejt'] = utak(B + 'sejt_id.png', 2, {'faln': 1, 'hartyaa': 2, 'hartyan': 3, 'klorn': 4, 'maga': 5, 'magn': 6, 'mitoa': 7, 'miton': 8, 'plazmaa': 9, 'plazman': 10, 'vakuolumn': 11})
# 3. szív
im = atmenet(1040, 920, [(0, '#fff8f5'), (1, '#fbe2da')]); s = be('sziv'); ar = np.roll(cv2.GaussianBlur(s[..., 3] / 255, (0, 0), 11), (12, 6), (0, 1))[..., None]; im *= 1 - .22 * ar; ra(im, s); ment('sziv', im); U['sziv'] = utak(B + 'sziv_id.png', 2, {'ao': 1, 'bk': 2, 'bp': 3, 'jk': 4, 'jp': 5, 'ta': 7, 'test': 8, 'tudo': 9, 'tv': 10, 'uv': 11})
# 4. növény: teljes és üres háttér; palánták
def eg(): 
    im = atmenet(1040, 1200, [(0, '#7cc1ee'), (.45, '#cfeafa'), (.70, '#eef8fd'), (1, '#eef8fd')]); f = np.zeros((1040, 1200), np.float32); r = np.random.default_rng(5)
    for cx, cy, k in ((250, 150, 1.), (880, 260, .8), (560, 90, .6)): [cv2.circle(f, (int(cx + r.normal(0, 90) * k), int(cy + r.normal(0, 16) * k)), int(r.uniform(18, 52) * k), 1., -1, cv2.LINE_AA) for _ in range(16)]
    f = cv2.GaussianBlur(f, (0, 0), 15)[..., None] * .75; return im + (np.array([255, 253, 250.]) - im) * f
ment('noveny', ra(eg(), be('noveny'))); ment('noveny_ures', ra(eg(), be('noveny_ures')))
for n in ('palanta', 'palanta_h'): s = be(n); ment(n, s[480:760, 420:780])    # svg: x 210..390, y 240..380
U['noveny'] = utak(B + 'noveny_id.png', 2, {'gyoker': 1, 'level': 2, 'szar': 3, 'termes': 4, 'virag': 5}, eps=.9, zar=9)
idk = cv2.imread(B + 'noveny_id.png'); p = np.argwhere((idk[..., 1] > 120) & (np.abs(idk[..., 2].astype(int) - 20) <= 6))[:, ::-1].astype(np.float32); h = cv2.convexHull(p)[:, 0] / 2; h = cv2.approxPolyDP(h.reshape(-1, 1, 2).astype(np.float32), 1.5, True)[:, 0]; U['noveny']['gyoker']['fed'] = 'M' + 'L'.join('%g %g' % (round(float(a), 1), round(float(b), 1)) for a, b in h) + 'Z'
# 5. szoba + rétegek (kivágva)
ment('szoba', be('szoba_hatter')[..., :3], 86)
for n in ('doboz_hat', 'doboz_elol', 'asztal_hat', 'asztal_elol'):
    s = be('szoba_' + n); y, x = np.where(s[..., 3] > 3); a, b, c, d = x.min() // 2 * 2, x.max() // 2 * 2 + 2, y.min() // 2 * 2, y.max() // 2 * 2 + 2; ment('szoba_' + n, s[c:d, a:b]); U.setdefault('szoba', {})[n] = [int(a) // 2, int(c) // 2, int(b - a) // 2, int(d - c) // 2]
# 6. tárgyak
s = be('targyak'); C = s.shape[1] // 6
for i, n in enumerate(('piros', 'kek', 'sarga', 'zold', 'maci', 'cica', 'kutya', 'alma', 'konyv', 'auto', 'kalap', 'kacsa')): q = s[i // 6 * C:(i // 6 + 1) * C, i % 6 * C:(i % 6 + 1) * C]; y, x = np.where(q[..., 3] > 8); print(n, 'doboz', x.min() / C * 84 - 42, x.max() / C * 84 - 42, y.min() / C * 84 - 42, y.max() / C * 84 - 42); ment('t_' + n, cv2.resize(q, (252, 252), interpolation=cv2.INTER_AREA))
# 7. testrészek: a körvonalat tiszta vonalak mentén osztjuk részekre
s = be('alak'); ment('alak', s); A = (s[..., 3] > 110); H, W = A.shape; yy, xx = np.mgrid[0:H, 0:W] / 4.; ax = np.abs(xx - 100) ; v, kn, cs, ujj = (22., 60.), (45.5, 90.), (58.5, 107.), (70., 126.)
def vet(a, b): d = np.array(b) - np.array(a); return ((ax - a[0]) * d[0] + (yy - a[1]) * d[1]) / (d @ d)
kar = A & ((ax > np.interp(yy, [48, 60, 76, 90, 140], [15, 20.5, 20.5, 26, 34]))) & (yy < 130) & (yy > 48); t1, t2 = vet(v, kn), vet(kn, cs); fej = A & (yy < 53.5) & (ax < 24) & ~((yy > 50) & (ax > 9.5)); vall = kar & (t1 < .42); kez = kar & (t2 > .98) & (yy > 98); karr = kar & ~vall & ~kez; torzs = A & ~kar & ~fej; R = {'fej': fej, 'vall': vall, 'kar': karr, 'kez': kez, 'mellkas': torzs & (yy < 92), 'has': torzs & (yy >= 92) & (yy < 134), 'comb': torzs & (yy >= 134) & (yy < 176.5), 'terd': torzs & (yy >= 176.5) & (yy < 193), 'labszar': torzs & (yy >= 193) & (yy < 230.5), 'labfej': torzs & (yy >= 230.5)}
idm = np.zeros((H, W, 3), np.uint8); 
for i, (k, m) in enumerate(R.items()): idm[m] = (0, 255, (i + 1) * 20)
cv2.imwrite(B + 'alak_id2.png', idm); U['alak'] = utak(B + 'alak_id2.png', 4, {k: i + 1 for i, k in enumerate(R)}, eps=.35, mint=8, zar=5); json.dump(U, open(B + 'utak.json', 'w')); print({k: len(json.dumps(v)) for k, v in U.items()}); print({k: U['alak'][k]['c'] for k in U['alak']}, U['szoba'])
e = cv2.imread(B + 'alak.png', -1).astype(np.float32); al = e[..., 3:] / 255; e = e[..., :3] * al + 235 * (1 - al); szk = rng.integers(60, 255, (12, 3)); o = e.copy()
for i, m in enumerate(R.values()): o[m] = o[m] * .5 + szk[i] * .5
cv2.imwrite(B + 'alak_r.jpg', o)
