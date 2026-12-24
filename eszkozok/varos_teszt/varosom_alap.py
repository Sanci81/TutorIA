# A „varosom” feladat háttere (utcák, járda, zebra, fű, fák, autók): python3 varosom_alap.py
import numpy as np, cairocffi as cairo, cv2, math, random, re
src = open('/tmp/sz/terkep/terkep_rajz.py', encoding='utf8').read(); S = 3; W, H = 480, 344; w, h = W * S, H * S; rn = np.random.default_rng(3); random.seed(3)
rgb = lambda c: [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]
def zaj(c, okt=4):
    ki = np.zeros((h, w), np.float32); a = 1; o = 0
    for k in range(okt): q = c / 2 ** k; n = rn.random((int(H / q) + 3, int(W / q) + 3)).astype(np.float32); ki += a * cv2.resize(n, (int(n.shape[1] * q * S), int(n.shape[0] * q * S)), interpolation=cv2.INTER_CUBIC)[:h, :w]; o += a; a *= .6
    return ki / o
z = zaj(40)[..., None]; fu = np.array(rgb('#9CCB78')) * (1 - z) + np.array(rgb('#BFE29A')) * z; fu *= (.97 + .06 * rn.random((h, w, 1))); a0 = (np.clip(fu, 0, 1) * 255).astype(np.uint8)
asz = (np.array(rgb('#5F6870')) * (.95 + .10 * rn.random((h, w, 1))) * (.96 + .08 * zaj(30)[..., None]) * 255).astype(np.uint8)
buf = np.dstack([a0[..., 2], a0[..., 1], a0[..., 0], np.full((h, w), 255, np.uint8)]); sf = cairo.ImageSurface.create_for_data(bytearray(buf.tobytes()), cairo.FORMAT_ARGB32, w, h); c = cairo.Context(sf); c.scale(S, S); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
i, j = src.index('def szin(q'), src.index('# szántóföldek'); exec(src[i:j]); i, j = src.index('def lomb('), src.index('LQ = '); exec(src[i:j]); LQ = [('#2F6E3A', '#4B9150', '#86BE6E'), ('#357A40', '#579C58', '#93C878'), ('#4A7F36', '#6FA44C', '#A9CD74')]
T = [(-6, 142, 152, 8.5), (174, 142, 132, 8.5), (334, 142, 152, 8.5), (-6, 193.5, 152, 8.5), (174, 193.5, 132, 8.5), (334, 193.5, 152, 8.5)]
def lekt(x, y, b, m, r): c.new_path(); c.arc(x + b - r, y + r, r, -math.pi / 2, 0); c.arc(x + b - r, y + m - r, r, 0, math.pi / 2); c.arc(x + r, y + m - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
# úttest: a teljes hálózat, a tömbök járdával körülvéve
ab = np.dstack([asz[..., 2], asz[..., 1], asz[..., 0], np.full((h, w), 255, np.uint8)]); asf = cairo.ImageSurface.create_for_data(bytearray(ab.tobytes()), cairo.FORMAT_ARGB32, w, h)
tomb = [(-12, -12, 158, 163), (174, -12, 132, 163), (334, -12, 158, 163), (-12, 193, 158, 163), (174, 193, 132, 163), (334, 193, 158, 163)]
c.save(); c.rectangle(0, 0, W, H); [lekt(x, y, b, m, 9) or c.rectangle(0, 0, 0, 0) for x, y, b, m in []]; c.restore()
ut = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); cu = cairo.Context(ut); cu.set_source_surface(asf); cu.paste() if hasattr(cu, 'paste') else cu.paint(); cu.scale(S, S); c0 = c; c = cu; cu.set_operator(cairo.OPERATOR_CLEAR)
for t in tomb: lekt(*t, 9); cu.fill()
cu.set_operator(cairo.OPERATOR_OVER); c = c0; c.save(); c.identity_matrix(); c.set_source_surface(ut); c.paint(); c.restore()
for x, y, b, m in tomb:
    lekt(x + 4.2, y + 4.2, b - 8.4, m - 8.4, 6); c.set_line_width(8.4); szin('#D8CFBF'); c.stroke(); lekt(x + .5, y + .5, b - 1, m - 1, 8.6); c.set_line_width(1.1); szin('#F4F0E6'); c.stroke(); lekt(x + 1.5, y + 1.5, b - 3, m - 3, 8); c.set_line_width(.5); szin('#A79C88'); c.stroke(); lekt(x + 8.3, y + 8.3, b - 16.6, m - 16.6, 3); c.set_line_width(.5); szin('#A79C88'); c.stroke()
    c.save(); lekt(x, y, b, m, 9); lekt(x + 8.4, y + 8.4, b - 16.8, m - 16.8, 3); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); [vonal([(k, y), (k, y + m)], .3, '#B7AC98', .8) for k in np.arange(x, x + b, 6)]; [vonal([(x, k), (x + b, k)], .3, '#B7AC98', .8) for k in np.arange(y, y + m, 6)]; c.restore()
for (a, b) in (((2, 172), (126, 172)), ((196, 172), (284, 172)), ((356, 172), (478, 172)), ((160, 2), (160, 126)), ((160, 220), (160, 342)), ((320, 2), (320, 126)), ((320, 220), (320, 342))): vonal([a, b], 1.5, '#FFFFFF', .95, [9, 8])
for x in (133, 187, 293, 347):   # zebrák
    for k in range(6): c.rectangle(x - 6, 154.2 + k * 6.3, 12, 3.5); szin('#FFFFFF', .96); c.fill()
for y in (138, 206):
    for x0 in (147.4, 307.4):
        for k in range(4): c.rectangle(x0 + 1.4 + k * 6.3, y - 5, 3.5, 10); szin('#FFFFFF', .96); c.fill()
def auto(x, y, ir, q):
    c.save(); c.translate(x, y); c.rotate(ir); lekt(-11, -4.4, 23, 10.6, 3); szin('#10151A', .28); c.fill(); lekt(-12, -5.4, 24, 10.8, 3.4); szin(q); c.fill_preserve(); szin('#2B2F33'); c.set_line_width(.4); c.stroke(); lekt(-6.5, -4.4, 13.5, 8.8, 2.4); szin('#2F4656'); c.fill(); lekt(-3.8, -4.0, 8.2, 8.0, 1.8); szin(q); c.fill(); lekt(-3.8, -4.0, 8.2, 3.2, 1.6); szin('#FFFFFF', .28); c.fill()
    for s in (-1, 1): ell(10.6, s * 3.5, 1.0, 1.2, '#FFF3B8'); ell(-11.2, s * 3.6, .8, 1.2, '#D9372B')
    c.restore()
auto(246, 182.5, 0, '#E9B321'); auto(420, 161.5, math.pi, '#D9483B'); auto(152.8, 64, math.pi / 2, '#2F7FD1'); auto(327, 286, -math.pi / 2, '#F2F2EE')
fak = [(8, 134, 6), (136, 20, 6.5), (184, 134, 5.5), (296, 22, 6.5), (344, 132, 5.5), (472, 24, 7), (6, 214, 6), (136, 330, 6.5), (184, 334, 6), (296, 330, 6), (345, 214, 5.5), (472, 330, 7), (472, 134, 5.5), (296, 214, 5)]
for x, y, r in sorted(fak, key=lambda q: q[1]): lomb(x, y, r, random.choice(LQ))
sf.flush(); k = np.frombuffer(bytes(sf.get_data()), np.uint8).reshape(h, w, 4)[..., :3].copy(); f = '/mnt/user-data/outputs/TutorIA/static/terkep/varosom_alap.webp'; cv2.imwrite(f, k, [cv2.IMWRITE_WEBP_QUALITY, 80]); cv2.imwrite('/tmp/sz/kk.jpg', k); import os; print(os.path.getsize(f) // 1024, 'KB')
