# „Luces del puerto” – SAJÁT rumba-dal TutorIA Island óvárosába: python3 rumba.py → rumba.mp3
# Hangszer: FluidR3 GM (MIT-licenc) nejlonhúros gitár; a taps (palmas) és a kopogás (golpe) számolt hang. A dallam, a kíséret és a forma saját.
import mido, random, subprocess, numpy as np, soundfile as sf, scipy.signal as sg
random.seed(11); rn = np.random.default_rng(11); BPM = 116; T16 = 60 / BPM / 4; SR = 44100
N = lambda s: {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}[s[0]] + (1 if '#' in s else 0) + 12 * (int(s[-1]) + 1)
AKK = {'Am': [45, 52, 57, 60, 64, 69], 'G': [43, 50, 55, 59, 62, 67], 'F': [41, 48, 53, 57, 60, 65], 'E': [40, 47, 52, 56, 59, 64], 'Dm': [50, 57, 62, 65, 69], 'C': [48, 52, 55, 60, 64, 67], 'E7': [40, 47, 52, 56, 62, 64], 'Fm7': [41, 48, 53, 57, 60, 64]}
SAV = {k: [] for k in 'g1 g2 g3 lead lead2 bass arp'.split()}   # (idő mp, hossz mp, hang, erő)
PALMA, GOLPE = [], []
hum = lambda s=.006: random.gauss(0, s)
def pengetes(sav, t, ak, le, ero, hossz, n=None, kes=.011):
    h = AKK[ak]; h = h if le else h[::-1][:n or 4]; h = h[:n] if (le and n) else h
    for i, p in enumerate(h): SAV[sav].append((t + i * kes * (1 + rn.random() * .3), hossz, p, max(20, min(120, int(ero * (1 - .05 * i if le else 1 - .09 * i) + random.gauss(0, 3))))))
# a rumba ritmusa tizenhatodokban: (hely, le/fel, erő, hossz) ; T = tompított ütés + kopogás a gitár testén
MINTA = [(0, 1, 92, 2.6), (2, 0, 52, .9), (3, 1, 80, .9), (4, 'T', 0, 0), (5, 0, 46, .8), (6, 1, 98, 1.8), (8, 0, 56, .9), (9, 1, 62, .8), (10, 0, 84, 1.6), (12, 'T', 0, 0), (13, 0, 50, .8), (14, 1, 94, 1.0), (15, 0, 58, .8)]
def kiseret(ut, ak, ero=1., savok=('g1', 'g2'), ritka=False):
    for si, sav in enumerate(savok):
        for h, d, e, l in MINTA:
            if ritka and h in (2, 5, 8, 9, 13): continue
            if si and h in (5, 13) and random.random() < .5: continue
            t = (ut * 16 + h) * T16 + hum(.005) + si * .008
            if d == 'T':
                if si == 0: GOLPE.append((t, .9 * ero)); pengetes(sav, t, ak, 1, 60 * ero, .035, 4, .004)
                continue
            pengetes(sav, t, ak, d == 1, e * ero * (.92 if si else 1), l * T16 * .95, None if d == 1 else 4)
def basszus(ut, ak, e=1.):
    a = AKK[ak][0]; a = a - 12 if a > 45 else a; o = a + 7 if a + 7 < 50 else a - 5
    for h, p, l, v in ((0, a, 3, 92), (6, o, 2, 76), (8, a, 2, 70), (10, a + 12 if a < 40 else a, 2, 72), (14, o, 2, 80)): SAV['bass'].append(((ut * 16 + h) * T16 + hum(.004), l * T16 * .9, p, int(v * e)))
def tapsok(ut, e=1., tele=True):
    for h, v in ((0, .5), (3, .8), (6, 1.), (8, .5), (10, .8), (12, .55), (14, 1.)) if tele else ((4, .9), (12, .9)): PALMA.append(((ut * 16 + h) * T16 + hum(.006), v * e))
SKALA = [0, 2, 4, 5, 7, 8, 9, 11]
def terc(p):   # diatonikus terc lefelé (a-moll, E-akkordnál gisz)
    for d in (3, 4):
        if (p - d) % 12 in (0, 2, 4, 5, 7, 9, 11): return p - d
    return p - 3
def dallam(ut, jegyek, ero=1., masodik=False):
    for h, l, p in jegyek:
        q = N(p) if isinstance(p, str) else p; t = (ut * 16 + h) * T16 + hum(.006); v = int(min(124, (100 + (8 if h % 4 == 0 else 0) + random.gauss(0, 4)) * ero)); SAV['lead'].append((t, l * T16 * .97, q, v))
        if masodik: SAV['lead2'].append((t + .004, l * T16 * .97, terc(q), int(v * .82)))
def trilla(ut, h, l, a, b):
    k = 0
    while k < l: SAV['lead'].append(((ut * 16 + h + k) * T16, T16 * .52, N(a) if int(k * 2) % 2 == 0 else N(b), 92)); k += .5
A1 = [[(2, 2, 'E5'), (4, 3, 'A5'), (7, 1, 'G5'), (8, 2, 'E5'), (10, 2, 'D5'), (12, 4, 'C5')], [(0, 1, 'D5'), (1, 1, 'E5'), (2, 2, 'D5'), (4, 3, 'B4'), (8, 2, 'G4'), (10, 2, 'B4'), (12, 3, 'D5'), (15, 1, 'B4')], [(0, 2, 'C5'), (2, 1, 'C5'), (3, 1, 'D5'), (4, 2, 'E5'), (6, 2, 'F5'), (8, 3, 'A5'), (11, 1, 'G5'), (12, 2, 'F5'), (14, 2, 'E5')], [(6, 2, 'E5'), (8, 1, 'E5'), (9, 1, 'F5'), (10, 1, 'G#5'), (11, 1, 'F5'), (12, 1, 'E5'), (13, 1, 'D5'), (14, 1, 'C5'), (15, 1, 'B4')]]
A2 = [[(0, 2, 'A4'), (2, 2, 'C5'), (4, 1, 'E5'), (5, 1, 'E5'), (6, 2, 'E5'), (8, 2, 'A5'), (10, 2, 'E5'), (12, 2, 'C5'), (14, 2, 'E5')], [(0, 3, 'D5'), (3, 3, 'G5'), (6, 2, 'F5'), (8, 2, 'D5'), (10, 2, 'B4'), (12, 4, 'G4')], [(0, 1, 'A4'), (1, 1, 'C5'), (2, 2, 'F5'), (4, 2, 'E5'), (6, 2, 'F5'), (8, 1, 'A5'), (9, 1, 'A5'), (10, 2, 'A5'), (12, 2, 'G5'), (14, 2, 'F5')], [(i, 1, p) for i, p in enumerate('E5 F5 E5 D5 C5 B4 A4 G#4 B4 C5 D5 E5 F5 E5 D5 B4'.split())]]
B = [[(0, 3, 'A4'), (3, 3, 'D5'), (6, 2, 'F5'), (8, 5, 'E5'), (14, 2, 'D5')], [(0, 3, 'B4'), (3, 3, 'D5'), (6, 2, 'G5'), (8, 7, 'F5')], [(0, 3, 'E5'), (3, 3, 'G5'), (6, 2, 'C6'), (8, 4, 'B5'), (12, 4, 'G5')], [(0, 3, 'A5'), (3, 3, 'G5'), (6, 2, 'F5'), (8, 5, 'E5'), (14, 2, 'F5')], [(0, 2, 'F5'), (2, 2, 'F5'), (4, 2, 'E5'), (6, 2, 'D5'), (8, 3, 'F5'), (11, 3, 'E5'), (14, 2, 'D5')], [(0, 2, 'E5'), (2, 2, 'E5'), (4, 2, 'D5'), (6, 2, 'C5'), (8, 3, 'E5'), (11, 3, 'D5'), (14, 2, 'C5')], [(0, 2, 'B4'), (2, 2, 'C5'), (4, 2, 'D5'), (6, 2, 'E5'), (8, 2, 'F5'), (10, 2, 'E5'), (12, 2, 'D5'), (14, 2, 'B4')], [(0, 7, 'A4'), (8, 1, 'A4'), (9, 1, 'B4'), (10, 1, 'C5'), (11, 1, 'D5'), (12, 1, 'E5'), (13, 1, 'G5'), (14, 2, 'A5')]]
P = [[(i, 1, p) for i, p in enumerate(s.split())] for s in ('A5 A5 G5 A5 E5 E5 D5 E5 C5 C5 B4 C5 A4 C5 E5 A5', 'G5 G5 F5 G5 D5 D5 C5 D5 B4 B4 A4 B4 G4 B4 D5 G5', 'F5 F5 E5 F5 C5 C5 B4 C5 A4 A4 G4 A4 F4 A4 C5 F5')] + [[(0, 3, 'E5'), (3, 3, 'F5'), (6, 2, 'G#5'), (8, 3, 'A5'), (11, 3, 'G#5'), (14, 2, 'F5')]]
P2 = [[(0, 4, 'C6'), (4, 2, 'B5'), (6, 2, 'A5'), (8, 4, 'E5'), (12, 2, 'A5'), (14, 2, 'B5')], [(0, 4, 'B5'), (4, 2, 'A5'), (6, 2, 'G5'), (8, 4, 'D5'), (12, 2, 'G5'), (14, 2, 'A5')], [(0, 4, 'A5'), (4, 2, 'G5'), (6, 2, 'F5'), (8, 4, 'C5'), (12, 2, 'F5'), (14, 2, 'A5')], [(i, 1, p) for i, p in enumerate('G#5 A5 G#5 F5 E5 F5 E5 D5 C5 D5 C5 B4 A4 B4 G#4 E4'.split())]]
AC, BC = ['Am', 'G', 'F', 'E'], ['Dm', 'G', 'C', 'F', 'Dm', 'Am', 'E7', 'Am']; u = 0
for k in range(4):   # bevezető: egy gitár bontva, utána a taps
    h = AKK[AC[k]]; [SAV['arp'].append(((u * 16 + i) * T16 + hum(.004), T16 * 5, h[j], 74 + (14 if i % 8 == 0 else 0) + int(random.gauss(0, 4)))) for i, j in enumerate([0, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2])]
    if k > 1: tapsok(u, .7, False)
    if k == 3: dallam(u, [(8, 1, 'E4'), (9, 1, 'F4'), (10, 1, 'G#4'), (11, 1, 'A4'), (12, 1, 'B4'), (13, 1, 'C5'), (14, 1, 'D5'), (15, 1, 'E5')], .9)
    u += 1
for r, D in enumerate((A1, A2)):
    for k in range(4): kiseret(u, AC[k], .92); basszus(u, AC[k], .95); tapsok(u, .75); dallam(u, D[k]); (trilla(u, 0, 5, 'E5', 'F5') if (r, k) == (0, 3) else None); u += 1
for k in range(8): kiseret(u, BC[k], .98, ('g1', 'g2', 'g3')); basszus(u, BC[k]); tapsok(u, .85); dallam(u, B[k], 1., True); u += 1
for r, D in enumerate((P, P2)):
    for k in range(4): kiseret(u, AC[k], .95); basszus(u, AC[k]); tapsok(u, .85); dallam(u, D[k], .98, r == 1 and k < 3); u += 1
for k in range(4): kiseret(u, AC[k], .8, ('g1',), True); tapsok(u, .95); dallam(u, [(0, 3, 'A4'), (3, 3, 'C5'), (6, 6, 'E5')] if k == 0 else [(0, 3, 'G4'), (3, 3, 'B4'), (6, 6, 'D5')] if k == 1 else [(0, 3, 'F4'), (3, 3, 'A4'), (6, 6, 'C5')] if k == 2 else [(0, 3, 'E4'), (3, 3, 'G#4'), (6, 4, 'B4'), (12, 4, 'E5')], .8); u += 1
HOSSZ = u * 16 * T16; print('ütem', u, 'hossz', round(HOSSZ, 3), 'mp')
def render(sav, prog, fajl):
    m = mido.MidiFile(ticks_per_beat=960); tr = mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo', tempo=500000)); tr.append(mido.Message('program_change', program=prog)); E = []
    for t, l, p, v in SAV[sav]: t = max(0, t); E += [(t, 1, p, v), (t + max(.03, l), 0, p, 0)]
    E.sort(key=lambda e: (e[0], e[1])); el = 0
    for t, on, p, v in E: k = int(t * 1920); tr.append(mido.Message('note_on' if on else 'note_off', note=p, velocity=v, time=k - el)); el = k
    m.save('/tmp/sz/zene/x.mid'); subprocess.run(['fluidsynth', '-ni', '-q', '-R', '0', '-C', '0', '-g', '.8', '-r', str(SR), '-F', fajl, '/usr/share/sounds/sf2/FluidR3_GM.sf2', '/tmp/sz/zene/x.mid'], check=True, capture_output=True); y, _ = sf.read(fajl); return y.mean(1)
L = int((HOSSZ + 3.2) * SR); mix = np.zeros((L, 2))
def be(y, pan, db):
    g = 10 ** (db / 20); n = min(L, len(y)); mix[:n, 0] += y[:n] * g * np.cos((pan + 1) * np.pi / 4); mix[:n, 1] += y[:n] * g * np.sin((pan + 1) * np.pi / 4)
hp = lambda y, f: sg.sosfilt(sg.butter(2, f, 'hp', fs=SR, output='sos'), y); csucs = lambda y, f, q, db: sg.lfilter(*(lambda A, w, al: ([(1 + al * A), -2 * np.cos(w), (1 - al * A)], [(1 + al / A), -2 * np.cos(w), (1 - al / A)]))(10 ** (db / 40), 2 * np.pi * f / SR, np.sin(2 * np.pi * f / SR) / (2 * q)), y)
gt = lambda y, e: csucs(csucs(hp(y, 95), 230, 1.1, -2.5), 3300, .9, e)
be(gt(render('g1', 24, '/tmp/sz/zene/1.wav'), 4), -.72, -4.5); be(gt(render('g2', 25, '/tmp/sz/zene/2.wav'), 0), .74, -12.5); be(gt(render('g2', 24, '/tmp/sz/zene/2.wav'), 5), .70, -5.5); be(gt(render('g3', 24, '/tmp/sz/zene/3.wav'), 3), .15, -9)
ld = render('lead', 24, '/tmp/sz/zene/4.wav'); be(csucs(hp(ld, 140), 2600, .8, 4.5), -.10, 4.5); ls = render('lead', 25, '/tmp/sz/zene/5.wav'); be(hp(ls, 200), -.05, -9); be(csucs(hp(render('lead2', 24, '/tmp/sz/zene/6.wav'), 140), 2600, .8, 3), .28, 1.5); be(render('bass', 32, '/tmp/sz/zene/7.wav'), 0, -3.5); be(gt(render('arp', 24, '/tmp/sz/zene/8.wav'), 3), -.15, 1)
def taps(n=2600):
    y = np.zeros(n)
    for d, a in ((0, 1.), (int(rn.integers(120, 330)), .8), (int(rn.integers(380, 760)), .55)): z = rn.standard_normal(n - d) * np.exp(-np.arange(n - d) / (SR * (.0050 + rn.random() * .0025))); y[d:] += a * z
    f = 1150 + rn.random() * 700; return sg.sosfilt(sg.butter(2, [f * .72, f * 2.3], 'bp', fs=SR, output='sos'), y)
def golpe(n=6000): t = np.arange(n) / SR; y = sum(a * np.sin(2 * np.pi * f * (1 + rn.normal() * .02) * t) * np.exp(-t / d) for f, a, d in ((118, 1., .035), (212, .7, .026), (365, .5, .016), (690, .25, .009))); return y + .35 * rn.standard_normal(n) * np.exp(-t / .004)
for ev, f, e in ((PALMA, taps, .17), (GOLPE, golpe, .13)):
    for t, v in ev:
        for pan in ((-.45, .4) if f is taps else (-.3,)): y = f(); i = int((max(0, t) + (rn.random() * .009 if f is taps else 0)) * SR); n = min(len(y), L - i); g = v * e; mix[i:i + n, 0] += y[:n] * g * np.cos((pan + 1) * np.pi / 4); mix[i:i + n, 1] += y[:n] * g * np.sin((pan + 1) * np.pi / 4)
# kis tér visszhangja (utca, falak között)
ir = np.zeros((int(1.5 * SR), 2)); t = np.arange(len(ir)) / SR
for c in (0, 1): ir[:, c] = rn.standard_normal(len(ir)) * np.exp(-t / .24) * (t > .012)
for c in (0, 1): ir[:, c] = sg.sosfilt(sg.butter(2, [260, 5200], 'bp', fs=SR, output='sos'), ir[:, c]); ir[:, c] /= np.sqrt((ir[:, c] ** 2).sum())
nd = np.stack([sg.fftconvolve(mix[:, c], ir[:, c])[:L] for c in (0, 1)], 1); mix = mix + nd * .16
mix = mix / np.abs(mix).max() * 2.0; mix = np.tanh(mix * .85); mix[-int(.6 * SR):] *= np.linspace(1, 0, int(.6 * SR))[:, None]; mix *= .92 / np.abs(mix).max(); sf.write('/tmp/sz/zene/rumba.wav', mix, SR)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/sz/zene/rumba.wav', '-codec:a', 'libmp3lame', '-b:a', '112k', '-write_xing', '1', '/tmp/sz/zene/rumba.mp3'], check=True); import os; print('KB', os.path.getsize('/tmp/sz/zene/rumba.mp3') // 1024, 'RMS dB', round(20 * np.log10(np.sqrt((mix ** 2).mean())), 1))
