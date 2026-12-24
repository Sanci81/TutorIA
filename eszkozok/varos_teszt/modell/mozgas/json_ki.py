import numpy as np, json, bvh, kivisz, warnings; warnings.filterwarnings('ignore')
from kivisz import harm
def tav(fk, fut=False):
    S = []
    for f in fk:
        bvh.PMIN = .5 if fut else .75; s, ido = kivisz.szogek(f); S.append(s)
    s = {n: np.mean([q[n] for q in S], 0) for n in S[0]}; N = 240; r = lambda x: np.roll(x, N // 2); C = {}; mx0 = 7. if fut else 3.
    dm = s['mx'].mean() - mx0; C['mx'] = s['mx'] - dm
    for n in ('my', 'mz', 'tx', 'ty', 'tz', 'fx', 'fy', 'fz'): C[n] = s[n] - s[n].mean()
    if fut: C['tx'] += 4
    am = (s['aB'].mean() + s['aJ'].mean()) / 2
    for o in 'BJ':
        t = s['t' + o]; de = max(0, t.min() - (14 if fut else 4)); C['t' + o] = t - de; C['c' + o] = s['c' + o] - dm - de * .5
        C['a' + o] = np.clip(s['a' + o] - s['a' + o].mean() - 2.2, -11, 6); f = s['l' + o] if o == 'B' else r(s['l' + o]); alap = f[int(N * (.10 if fut else .22)):int(N * (.22 if fut else .38))].mean(); f = f - alap; f = np.where(f > 24, 24, f); C['l' + o] = f if o == 'B' else r(f)
        e = s['e' + o]; C['e' + o] = (e - e.mean()) * (1 if fut else .92) + (-12 if fut else -8); k = s['k' + o]; C['k' + o] = 13 + np.clip(k.min() - 10, 0, 9) + (k - k.min()) * .52 if not fut else k - k.mean() + min(k.mean(), 98); q = s['o' + o]; C['o' + o] = np.clip(q - q.mean(), -4, 6) + (10 if fut else 8)
    # a két csípő és a kar kissé kiegyenlítve: a felvétel féloldalassága ne legyen bántó
    for p in 'cate' + 'ko':
        a, b = C[p + 'B'], r(C[p + 'J']); m = (a + b) / 2; w = .6; C[p + 'B'] = a * (1 - w) + m * w; C[p + 'J'] = r(b * (1 - w) + m * w)
    for n in ('my', 'mz', 'ty', 'tz', 'fy', 'fz'): x = C[n]; C[n] = x * .5 + (x - r(x)) / 2 * .5
    return C
SOR = ['mx','my','mz','tx','ty','tz','fx','fy','fz','cB','cJ','aB','aJ','tB','tJ','lB','lJ','eB','eJ','kB','kJ','oB','oJ']
KI = {'a': ['35_01'], 'b': ['07_01', '07_02'], 'c': ['39_01'], 'd': ['113_25'], 'e': ['08_01', '08_02'], 'f': ['91_01']}; FT = {'r': ['35_17', '35_18'], 'w': ['113_07']}
O = {}
for fut, L in ((False, KI), (True, FT)):
    for v, fk in L.items(): C = tav(fk, fut); O[v] = [round(x * 10) for n in SOR for x in harm(C[n], 6)]
json.dump(O, open('jaras.json', 'w'), separators=(',', ':')); print({k: len(v) for k, v in O.items()}, len(open('jaras.json').read()))
