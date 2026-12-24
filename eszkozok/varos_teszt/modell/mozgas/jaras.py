import numpy as np, json, bvh, sys
VAR = {'a': '35_01', 'b': '07_01', 'c': '39_01', 'd': '113_25', 'e': '08_01', 'f': '91_01'}
def atlag(f):
    k, fps, per = bvh.ciklus(f + '.bvh'); ki = {}; F = 24
    for n in k:
        if n in ('seb',): continue
        S = []
        for a, b in per:
            m = b - a; q = np.arange(m + 1); x = k[n][a:b + 1].copy()
            if n in ('medence',): x[:, 1] = np.unwrap(x[:, 1])
            x -= (x[-1] - x[0])[None] * (q / m)[:, None] - 0; x -= -(k[n][b] - k[n][a])[None] * .5 * 0  # a vége az elejéhez ér
            t = np.linspace(0, m, 240, endpoint=False); S.append(np.stack([np.interp(t, q, x[:, c]) for c in range(x.shape[1])], 1))
        X = np.mean(S, 0); W = np.fft.rfft(X, axis=0); W[7:] = 0; X = np.fft.irfft(W, 240, axis=0); ki[n] = X
    ki['ido'] = np.mean([(b - a) / fps for a, b in per]); return ki
if __name__ == '__main__':
    d = np.degrees; np.set_printoptions(precision=0, suppress=True, linewidth=220)
    for v, f in VAR.items():
        k = atlag(f); s = slice(0, 240, 20); print('==', v, f, 'idő', round(k['ido'], 2)); print('comb x', d(k['combB'][s, 0])); print('comb z', d(k['combB'][s, 2])); print('térd x', d(k['labB'][s, 0])); print('boka x', d(k['fejLabB'][s, 0]))
        for n in ('medence', 'derek', 'mellkas', 'nyak', 'fej'): print(n, 'átlag', d(k[n].mean(0)), 'terjedelem', d(np.ptp(k[n], 0)))
        print('uB z(előre)', np.round(k['uB'][s, 2], 2), 'x', np.round(k['uB'][s, 0], 2)); print('fB z', np.round(k['fB'][s, 2], 2), 'x', np.round(k['fB'][s, 0], 2)); print('H', np.round(np.ptp(k['H'], 0), 3))
