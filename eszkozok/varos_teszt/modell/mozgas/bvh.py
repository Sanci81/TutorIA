# CMU mozgásfelvételek (szabadon, üzleti célra is használható) → átlagos járásciklus a mi csontvázunk szögeivel
import numpy as np, sys, re
def olvas(f):
    T = open(f).read().split(); i = 0; J = []; st = []; chn = 0
    while T[i] != 'MOTION':
        t = T[i]
        if t in ('ROOT', 'JOINT'): J.append(dict(n=T[i+1], p=st[-1] if st else -1, o=None, c=[], k=0)); akt = len(J) - 1; i += 2; continue
        if t == 'End': J.append(dict(n='End', p=st[-1], o=None, c=[], k=0)); akt = len(J) - 1; i += 2; continue
        if t == '{': st.append(akt)
        elif t == '}': st.pop()
        elif t == 'OFFSET': J[akt]['o'] = np.array([float(x) for x in T[i+1:i+4]]); i += 4; continue
        elif t == 'CHANNELS': n = int(T[i+1]); J[akt]['c'] = T[i+2:i+2+n]; J[akt]['k'] = chn; chn += n; i += 2 + n; continue
        i += 1
    n = int(T[i+2]); dt = float(T[i+5]); D = np.array([float(x) for x in T[i+6:i+6+n*chn]]).reshape(n, chn); return J, D, dt
def rot(a, d):
    c, s = np.cos(np.radians(d)), np.sin(np.radians(d)); o, z = np.ones_like(c), np.zeros_like(c)
    M = {'X': [[o, z, z], [z, c, -s], [z, s, c]], 'Y': [[c, z, s], [z, o, z], [-s, z, c]], 'Z': [[c, -s, z], [s, c, z], [z, z, o]]}[a]; return np.moveaxis(np.array(M), 2, 0)
def fk(J, D):
    n = len(D); G, P = [None] * len(J), [None] * len(J); I = np.repeat(np.eye(3)[None], n, 0)
    for i, j in enumerate(J):
        R = I.copy(); t = np.repeat(j['o'][None], n, 0)
        for k, c in enumerate(j['c']):
            v = D[:, j['k'] + k]
            if c.endswith('position'): t = t.copy(); t[:, 'XYZ'.index(c[0])] = v if j['p'] < 0 else t[:, 'XYZ'.index(c[0])] + 0
            else: R = R @ rot(c[0], v)
        if j['p'] < 0: G[i], P[i] = R, t
        else: p = j['p']; G[i] = G[p] @ R; P[i] = P[p] + np.einsum('nij,nj->ni', G[p], t)
    N = {}
    for i, j in enumerate(J): N.setdefault(j['n'], i)
    return N, G, P
def yxz(M):  # M = Ry Rx Rz
    x = np.arcsin(np.clip(-M[:, 1, 2], -1, 1)); y = np.arctan2(M[:, 0, 2], M[:, 2, 2]); z = np.arctan2(M[:, 1, 0], M[:, 1, 1]); return np.stack([x, y, z], 1)
def sima(a, w):
    if w < 2: return a
    k = np.hanning(w + 2)[1:-1]; k /= k.sum(); p = np.pad(a, [(w // 2, w - 1 - w // 2)] + [(0, 0)] * (a.ndim - 1), mode='edge'); return np.apply_along_axis(lambda q: np.convolve(q, k, 'valid'), 0, p)
def ry(a): c, s = np.cos(a), np.sin(a); z, o = np.zeros_like(c), np.ones_like(c); return np.moveaxis(np.array([[c, z, s], [z, o, z], [-s, z, c]]), 2, 0)
T_ = lambda M: np.swapaxes(M, 1, 2)
def adat(f, irany='halad'):
    J, D, dt = olvas(f); D = D[1:]; N, G, P = fk(J, D); g = lambda n: G[N[n]]; p = lambda n: P[N[n]]; fps = 1 / dt
    H = p('Hips'); v = np.gradient(sima(H, int(fps * .9) | 1), axis=0)
    if irany == 'halad': yaw = np.unwrap(np.arctan2(v[:, 0], v[:, 2]))
    else: e = yxz(g('Hips')); yaw = sima(np.unwrap(e[:, 1])[:, None], int(fps * 2.5) | 1)[:, 0]
    R = ry(-yaw); rel = lambda a, b: T_(g(a)) @ g(b); dirr = lambda b, w: (lambda q: q / np.linalg.norm(q, axis=1, keepdims=True))(np.einsum('nji,nj->ni', g(b), w)); ki = {}
    ki['medence'] = yxz(R @ g('Hips')); ch = 'Spine1'; ki['derek'] = yxz(rel('Hips', 'Spine')); ki['mellkas'] = yxz(rel('Spine', ch)); nk = 'Neck' if 'Neck' in N else 'Neck1'; ki['nyak'] = yxz(rel(ch, 'Neck1' if 'Neck1' in N else nk)); ki['fej'] = yxz(rel('Neck1' if 'Neck1' in N else nk, 'Head'))
    for o, S in (('B', 'Left'), ('J', 'Right')):
        ki['comb' + o] = yxz(rel('Hips', S + 'UpLeg')); ki['lab' + o] = yxz(rel(S + 'UpLeg', S + 'Leg')); ki['fejLab' + o] = yxz(rel(S + 'Leg', S + 'Foot')); tb = S + 'ToeBase'; ki['labujj' + o] = yxz(rel(S + 'Foot', tb))
        a, b, c = p(S + 'Arm'), p(S + 'ForeArm'), p(S + 'Hand'); ki['u' + o] = dirr(ch, b - a); ki['f' + o] = dirr(ch, c - b); h = g(S + 'Hand'); q = 1 if o == 'B' else -1; ki['d' + o] = dirr(ch, h @ np.array([q * 1., 0, 0])); ki['n' + o] = dirr(ch, h @ np.array([0, -1., 0])); ki['sh' + o] = yxz(rel(ch, S + 'Shoulder'))
        rr = np.einsum('nij,nj->ni', R, p(S + 'Foot') - H); ki['tb' + o] = rr; rk = np.einsum('nij,nj->ni', R, p(S + 'ToeBase') - H); ki['tj' + o] = rk
    ki['H'] = np.einsum('nij,nj->ni', R, H - sima(H, int(fps * 1.1) | 1)); lab = np.linalg.norm(J[N['LeftLeg']]['o']) + np.linalg.norm(J[N['LeftFoot']]['o']); ki['H'] /= lab; ki['seb'] = np.linalg.norm(v, axis=1)[:, None] / lab * fps; return ki, fps, yaw
PMIN = .75
def ciklus(f, mut=False):
    k, fps, yaw = adat(f); z = sima(k['tbB'][:, 2:3], 9)[:, 0]; seb = k['seb'][:, 0]; # sarokérés: a boka legelöl
    cs = [i for i in range(3, len(z) - 3) if z[i] == z[max(0, i - int(fps * .35)):i + int(fps * .35)].max() and seb[i] > .55 * np.median(seb[seb > .3 * seb.max()])]
    per = [(a, b) for a, b in zip(cs, cs[1:]) if PMIN * fps < b - a < 1.7 * fps and abs(yaw[b] - yaw[a]) < .25]; 
    if mut: print(f, 'fps', round(fps), 'kocka', len(z), 'ciklus', [(a, b) for a, b in per][:12], 'idő', [round((b - a) / fps, 2) for a, b in per][:12])
    return k, fps, per
if __name__ == '__main__':
    for f in sys.argv[1:]: ciklus(f, True)
