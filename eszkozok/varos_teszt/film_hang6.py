# saját, szintetizált hang a 4. filmhez: tenger, koppanó betűk, egyre sűrűsödő zene, csend, majd meleg zongora. Idegen hanganyag nincs benne.
import numpy as np, wave
SR = 44100
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def zongora(m, h, ero=1.):
    n = int(h * SR); t = np.arange(n) / SR; f = hz(m); y = np.zeros(n)
    for k, a in ((1, 1), (2, .42), (3, .2), (4, .1), (5, .05), (6, .03)): y += a * np.sin(2 * np.pi * f * k * (1 + .0003 * k * k) * t + k) * np.exp(-t * (1.1 + .55 * k + max(0, m - 60) * .025))
    y *= np.minimum(1, t / .006) * np.minimum(1, (h - t) / .08); return y * .2 * ero
def parna(ms, h, be=.9, ki=1.1, feny=.35):
    n = int(h * SR); t = np.arange(n) / SR; y = np.zeros((n, 2))
    for i, m in enumerate(ms):
        for d, p in ((-.0022, .25), (.0019, .75), (0, .5)):
            f = hz(m) * (1 + d); s = np.sin(2 * np.pi * f * t + i) + feny * .5 * np.sin(4 * np.pi * f * t + 1.3 * i) + feny * .22 * np.sin(6 * np.pi * f * t); y[:, 0] += s * (1 - p); y[:, 1] += s * p
    return y * (np.minimum(1, t / be) * np.minimum(1, (h - t) / ki))[:, None] * .034
def hang(ki, T, J, katt):
    N = int((T + .1) * SR); M = np.zeros((N, 2)); Z = np.zeros((N, 2)); r = np.random.default_rng(5)
    def rak(b, y, t, p=.5):
        a = int(t * SR); 
        if y.ndim == 1: y = np.stack([y * (1 - p) * 1.4, y * p * 1.4], 1)
        e = min(N, a + len(y)); 
        if a >= 0 and e > a: b[a:e] += y[:e - a]
    # tenger: szűrt zaj, lassú hullámokkal
    def zaj(n, also, felso):
        F = np.fft.rfft(r.standard_normal(n)); fr = np.fft.rfftfreq(n, 1 / SR); F *= (fr > also) * (1 / (1 + (fr / felso) ** 2)); y = np.fft.irfft(F, n); return y / np.abs(y).max()
    def tenger(t0, h, ero):
        n = int(h * SR); t = np.arange(n) / SR; b = .35 + .65 * np.clip(np.sin(2 * np.pi * (t / 5.4 + .08)), 0, 1) ** 1.4; g = np.minimum(1, t / .5) * np.minimum(1, (h - t) / 1.2)
        rak(M, np.stack([zaj(n, 60, 900), zaj(n, 60, 900)], 1) * (b * g * ero)[:, None], t0)
    tenger(0, J['ovar'] + 1.0, .34); tenger(J['veg'], T - J['veg'], .16)
    # betűkoppanás: rövid fa-szerű hang, kissé eltérő magassággal
    for t, e in katt:
        n = int(.05 * SR); q = np.arange(n) / SR; f = 1750 * (1 + .1 * r.uniform(-1, 1)); y = (np.sin(2 * np.pi * f * q) * np.exp(-q * 150) * .5 + r.standard_normal(n) * np.exp(-q * 420) * .5 + .7 * np.sin(2 * np.pi * 210 * q) * np.exp(-q * 90)) * .085 * e
        if e >= 1.2: y = np.concatenate([y, np.zeros(int(.2 * SR))]); q2 = np.arange(len(y)) / SR; y += np.sin(2 * np.pi * (52 + 60 * np.exp(-q2 * 40)) * q2) * np.exp(-q2 * 16) * .3 * (e - .9)
        rak(M, y, t, .5 + .12 * r.uniform(-1, 1))
    # kérdések: moll, jelenetenként egy réteggel több
    A = [(57, 64, 69), (53, 60, 69), (55, 62, 67), (52, 59, 67)]
    kez = [J['nap'], J['ovar'], J['oro'], J['pek'], J['mont'], J['csend']]
    for i in range(4):
        h = kez[i + 1] - kez[i]; rak(Z, parna(A[i], h + .8, feny=.15 + .15 * i) * (.55 + .2 * i), kez[i])
        nn = [0, 2, 4, 8][i]; le = h / max(nn, 1)
        for k in range(nn): rak(Z, zongora([A[i][0] + 12, A[i][1] + 12, A[i][2] + 12, A[i][1] + 12][k % 4], 1.6, .5 + .12 * i), kez[i] + k * le, .35 + .3 * (k % 2))
    h = kez[5] - kez[4]; n = int(h * SR); t = np.arange(n) / SR; rak(Z, parna((52, 59, 64, 68), h, be=.05, ki=.02, feny=.9) * (.6 + .9 * t / h)[:, None], kez[4])
    lep = h / 20
    for k in range(20): rak(Z, zongora([64, 68, 71, 76][k % 4] + (12 if k > 11 else 0), .5, .35 + .03 * k), kez[4] + k * lep, .3 + .4 * (k % 2))
    # csend → a csetnél dúr, nyugodt zongora; a kártyáknál lüktet; a végén feloldás
    B = [(48, 60, 64, 67, 71), (55, 59, 62, 67, 74), (57, 60, 64, 69, 72), (53, 60, 65, 69, 72)]
    t0, tv, t1, t2 = J['chat'], J['varos'], J['kartya'], J['veg']; m = (tv - t0) / 4
    for i in range(4):
        a = t0 + i * m; rak(Z, parna(B[i][1:4], m + .7, feny=.12) * .7, a); rak(Z, zongora(B[i][0], 3, .9), a, .45)
        for k in range(8): rak(Z, zongora(B[i][[1, 3, 2, 4, 3, 2, 4, 3][k]] + (12 if k in (3, 6) else 0), 1.8, .62), a + k * m / 8, .3 + .06 * k)
    # „egy város, ahol…”: minden képnél új akkord, egyre fényesebb; az utolsó kép tengerzúgással kitartva
    V5 = [(53, 60, 65, 69, 72), (55, 62, 67, 71, 74), (57, 64, 69, 72, 76), (59, 62, 67, 71, 79), (60, 64, 67, 72, 76), (48, 64, 67, 72, 79)]; vk = J['vkep'] + [t1]
    for i, c in enumerate(V5):
        a, h = vk[i], vk[i + 1] - vk[i]; rak(Z, parna(c[1:], h + .5, be=.06, feny=.3 + .1 * i) * (.9 + .08 * i), a); rak(Z, zongora(c[0] - 12, 2.4, 1.2), a, .45); rak(Z, zongora(c[0], 1.6, 1.0), a, .5); nn = max(4, round(h / .24))
        for k in range(nn): rak(Z, zongora(c[1 + [0, 2, 1, 3][k % 4]] + 12, 1.4, .55 + .05 * i), a + k * h / nn, .25 + .5 * (k % 2))
    tenger(vk[5], vk[6] - vk[5] + .6, .20)
    m = (t2 - t1) / 6
    for i in range(6):
        c = B[[0, 1, 2, 3, 3, 1][i]]; a = t1 + i * m; rak(Z, parna(c[1:], m + .4, be=.15, feny=.4) * .85, a); rak(Z, zongora(c[0], 1.6, 1.15), a, .45); rak(Z, zongora(c[0] + 7, .8, .6), a + m / 2, .5)
        for k in range(6): rak(Z, zongora(c[1 + [0, 2, 1, 3, 2, 1][k]] + 12, 1.1, .6), a + k * m / 6, .25 + .1 * k)
    rak(Z, parna((48, 55, 64, 67, 72), T - t2, be=.4, ki=2.2, feny=.25) * .95, t2)
    for k, q in enumerate((60, 64, 67, 72, 76, 79)): rak(Z, zongora(q, 4.5, .75), t2 + .5 + k * .32, .3 + .08 * k)
    rak(Z, zongora(36 + 12, 5, 1.2), t2 + .5); rak(Z, zongora(84, 4, .5), t2 + 2.75, .6)
    # halk terem: késleltetett visszhang
    for d, g in ((.137, .2), (.211, .15), (.323, .1), (.47, .06)): s = int(d * SR); Z[s:] += Z[:-s, ::-1] * g
    # a csendjelenetben a zene tényleg elhallgat
    q0, q1 = int(J['csend'] * SR), int(J['chat'] * SR); f = int(.06 * SR); Z[q0:q0 + f] *= np.linspace(1, 0, f)[:, None]; Z[q0 + f:q1] = 0
    Y = M + Z; Y = np.tanh(Y / max(np.abs(Y).max(), 1e-6) * 1.25) * .8
    w = wave.open(ki, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((Y * 32767).astype('<i2').tobytes()); w.close()
