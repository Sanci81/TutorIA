# TutorIA Island (1232p): az arcok bőrképének újrarajzolása – a belesütött fény és árnyék kivéve, dúsabb szemöldök szálakból, élőbb száj, pórusok. Bemenet: a régi arc_adat.js (MakeHuman CC0 alap + saját rajz)
import re, base64, io, json, sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
BE, KI = sys.argv[1], sys.argv[2]; s = open(BE, encoding='utf-8').read(); rn = np.random.default_rng(5)
def javit(nev, im):
    A = np.asarray(im.convert('RGB')).astype(float) / 255; H, W2, _ = A.shape; W = W2 // 2; K, Mk = A[:, :W].copy(), A[:, W:, 0].copy(); id_ = nev.endswith('_i'); gy = nev[:2] in ('fi', 'la'); no = nev[:2] in ('no', 'la')
    # szemöldök helye a régi maszkból
    ys, xs = np.nonzero(Mk[:int(H * .55)] > .35); yb = ys.mean(); st = K[..., 0] - (K[..., 1] + K[..., 2]) / 2
    # száj: a legpirosabb folt az alsó részen
    yy, xx = np.mgrid[0:H, 0:W]; al = (yy > yb + .24 * H) & (yy < yb + .52 * H) & (abs(xx - W / 2) < .13 * W); Q = np.where(al, st, 0); sz = gf(np.clip((Q - .055) / .06, 0, 1), 1.6)
    # nagy, belesütött fény–árnyék ki, a finom rajzolat marad
    L = np.stack([gf(K[..., i], 20, mode='nearest') for i in range(3)], -1); alap = np.array([.712, .703, .699]); f = K / np.maximum(L, .05) * alap; k = .72 if not id_ else .45; K2 = K * (1 - k) + f * k
    # szemhéj, szemüreg: a vörös karika eltűnik, enyhe meleg árnyék marad
    for sx in (-1, 1):
        xe = xs[xs < W / 2].mean() if sx < 0 else xs[xs > W / 2].mean(); d = ((xx - xe) / (.105 * W)) ** 2 + ((yy - yb - .085 * H) / (.062 * H)) ** 2; m = np.exp(-d * 1.1)[..., None]; K2 = K2 * (1 - m * .82) + np.array([.690, .655, .640]) * m * .82
    # orrlyuk körüli sötét folt enyhítése
    d = ((xx - W / 2) / (.075 * W)) ** 2 + ((yy - yb - .20 * H) / (.10 * H)) ** 2; m = np.exp(-d)[..., None]; K2 = K2 * (1 - m * .62) + alap * np.array([1.015, .975, .965]) * m * .62
    # száj: egyenletes szín, sötétebb zárásvonal, világosabb alsó ajak
    S = sz[..., None]; ajak = np.array([.700, .575, .575] if not gy else [.725, .605, .600]) if no or gy else np.array([.690, .600, .585]); K2 = K2 * (1 - S * .9) + (ajak + (K - gf(K, (3, 3, 0))) * 1.1) * S * .9
    # orca, orrhegy pírja
    for sx in (-1, 1): d = ((xx - W / 2 - sx * .165 * W) / (.085 * W)) ** 2 + ((yy - yb - .205 * H) / (.075 * H)) ** 2; m = (np.exp(-d) * (.50 if gy else .30))[..., None]; K2 = K2 * (1 - m) + K2 * np.array([1.035, .925, .915]) * m
    # pórusok és apró színfoltok
    p = gf(rn.normal(0, 1, (H, W)), .8); p /= p.std(); q = gf(rn.normal(0, 1, (H, W)), 5); q /= q.std(); K2 *= (1 + p * (.006 if gy else .011) + q * .007)[..., None]; K2[..., 1:] *= (1 - np.clip(gf(rn.normal(0, 1, (H, W)), 9) * 9 * .5, -1, 1) * .012)[..., None]
    if gy:   # szeplők csak a maszk nélküli képen nem kellenek mindenkinek: nagyon halvány
        pass
    # szemöldök: a régi ív mentén 2 × 260 rövid, felfelé-kifelé dőlő szál
    B = Mk.copy(); B[:int(H * .55)] = 0; SS = 4; C = np.zeros((int(H * .55) * SS, W * SS), np.float32); from PIL import ImageDraw; Ci = Image.new('L', (C.shape[1], C.shape[0]), 0); dr = ImageDraw.Draw(Ci)
    for sx in (-1, 1):
        j = xs < W / 2 if sx < 0 else xs > W / 2; X, Y = xs[j], ys[j]; o = np.argsort(X); po = np.polyfit(X, Y, 3); x0, x1 = X.min(), X.max(); bel, kul = (x1, x0) if sx < 0 else (x0, x1); vast = (10.5 if not no else 7.4) * (1. if not gy else .80)
        bel += (2 if sx < 0 else -2); kul += sx * 5
        for i in range(520):
            t = rn.random() ** .92; x = bel + (kul - bel) * t; xc = np.clip(x, x0, x1); y = np.polyval(po, xc) + (x - xc) * sx * .35 + 1.0; pr = vast * (.80 + .35 * np.sin(np.pi * min(1, t * 1.6)) - .72 * t ** 2.2); y += rn.normal(0, .36) * pr; l = (7.5 - 2.5 * t) * (.7 + rn.random() * .6) * (.85 if gy else 1); a = np.interp(t, [0, .25, .7, 1], [1.25, .75, .28, -.18]) + rn.normal(0, .16); dx, dy = np.cos(a) * l * sx, -np.sin(a) * l; v = int(150 + rn.random() * 105); dr.line([(x * SS, y * SS), ((x + dx * .55) * SS, (y + dy * .62) * SS), ((x + dx) * SS, (y + dy * .85) * SS)], fill=v, width=int(rn.choice([2, 3, 4])))
    Cn = np.asarray(Ci.resize((W, int(H * .55)), Image.LANCZOS)).astype(float) / 255; Cn = np.clip(Cn * 1.15 + gf(Cn, 2.6) * .75, 0, 1); B[:int(H * .55)] = np.maximum(B[:int(H * .55)], Cn * (.92 if not gy else .80))
    out = np.concatenate([np.clip(K2, 0, 1), np.repeat(B[..., None], 3, -1)], 1); return Image.fromarray(np.round(out * 255).astype(np.uint8))
def cs(m):
    im = Image.open(io.BytesIO(base64.b64decode(m.group(2)))); o = javit(m.group(1), im); b = io.BytesIO(); o.save(b, 'WEBP', quality=90, method=6); o.save('/tmp/w/uj_%s.png' % m.group(1)); return m.group(1) + ': "data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode() + '"'
n = re.sub(r'(\w+)\s*:\s*[\'"]data:image/\w+;base64,([^\'"]+)[\'"]', cs, s); n = n.replace('Készítő: eszkozok/varos_teszt/modell/ember2/arcbor.py', 'Készítő: eszkozok/varos_teszt/modell/ember2/arcbor.py, arcbor2.py'); open(KI, 'w', encoding='utf-8').write(n); print('KB', len(n) // 1024)
