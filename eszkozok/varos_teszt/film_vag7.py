# „KÉRDEZZ BÁTRAN” 2. változat (2026-12-26): új képek + „egy város, ahol tanulni lehet”: végig csak kérdések, egy villogó kurzor a kép ugyanazon helyén.
# python3 film_vag3.py [hu|es] [kep]  → varos_reklam7_{hu,es}.mp4 (1080×1350, 30 kép/mp); „kep”: csak próbakockák
import cv2, numpy as np, subprocess, sys, os, json, wave
from PIL import Image, ImageDraw, ImageFont
D = '/tmp/sz2/film/'; K = '/tmp/w/fk_'; W, H, FPS = 1080, 1350, 30; SARGA = (255, 205, 74); X0, Y0 = 84, 96
NYT = [x for x in ('hu', 'es') if x in sys.argv[1:]] or ['hu', 'es']; KEP = 'kep' in sys.argv
F = {}
def betu(m): return F.setdefault(m, ImageFont.truetype('/tmp/sz/nunito800.ttf', m))
# --- szöveg: egyszer kirajzolva, árnyékkal; a gépelés csak annyi betűt mutat
TAR = {}
def szoveg(t, m, n, kurzor, szin=(255, 255, 255)):
    k = (t, m, n, kurzor)
    if k in TAR: return TAR[k]
    f = betu(m); sm = int(m * 1.17); b = Image.new('RGBA', (W, sm * 3 + 150), (0, 0, 0, 0)); d = ImageDraw.Draw(b); m0 = n; x, y = X0, Y0
    for sor in t.split('\n'):
        r = sor[:m0]; d.text((X0, y), r, font=f, fill=(*szin, 255)); x = X0 + d.textlength(r, font=f); yy = y
        if m0 <= len(sor): break
        m0 -= len(sor) + 1; y += sm
    if kurzor: d.rounded_rectangle((x + 9, yy + m * .2, x + 9 + m * .105, yy + m * 1.13), 4, fill=(*SARGA, 255))
    a = np.array(b); al = a[..., 3]; ar = cv2.GaussianBlur(cv2.resize(al, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), 4.5); ar = cv2.resize(ar, (W, al.shape[0]))
    ar = cv2.convertScaleAbs(ar, alpha=.62); TAR[k] = (a[..., :3].copy(), cv2.merge([al] * 3), 255 - cv2.merge([ar] * 3)); return TAR[k]
def ratesz(kep, s):
    c, al, ar = s; h = c.shape[0]; r = cv2.multiply(kep[:h], ar, scale=1 / 255); r = cv2.multiply(r, 255 - al, scale=1 / 255); kep[:h] = cv2.add(r, cv2.multiply(c, al, scale=1 / 255)); return kep
grad = np.repeat((255 - 118 * np.clip(1 - np.arange(H) / 520, 0, 1) ** 1.3).astype(np.uint8)[:, None], W, 1); grad = cv2.merge([grad] * 3)
class Vid:
    def __init__(s, n, ss=0): s.c = cv2.VideoCapture(D + n + '.mp4'); s.c.set(cv2.CAP_PROP_POS_FRAMES, int(ss * 30)); s.u = None; assert s.c.isOpened(), n
    def __call__(s):
        ok, k = s.c.read()
        if ok: s.u = cv2.cvtColor(k, cv2.COLOR_BGR2RGB)
        return s.u.copy()
KATT = []   # billentyűkoppanások a hanghoz (mp, erő)
def gepel(t, i, be, hossz, tartas_vege, T0, kph=19):  # hány betű látszik az i. kockán; visszatörléssel a végén
    n = len(t); t_ = i / FPS
    if t_ < be: return 0
    k = min(n, int((t_ - be) * kph) + 1)
    if tartas_vege and t_ > tartas_vege: k = max(0, n - int((t_ - tartas_vege) * n / .42))
    return k
def kurz(T, gepelve): return gepelve or (T % 1.0) < .58
ALAP = np.zeros((H, W, 3), np.uint8)
for y in range(H): ALAP[y] = [int(a + (b - a) * y / H) for a, b in zip((9, 20, 40), (16, 42, 62))]
def kerek(w, h, r):
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); return cv2.merge([np.array(m)] * 3)
def rak(kep, k, m, x, y):
    h, w = k.shape[:2]; a, b = max(0, y), min(H, y + h); c, d = max(0, x), min(W, x + w)
    if b <= a or d <= c: return
    s = kep[a:b, c:d]; q = (slice(a - y, b - y), slice(c - x, d - x)); kep[a:b, c:d] = cv2.add(cv2.multiply(s, 255 - m[q], scale=1 / 255), cv2.multiply(k[q], m[q], scale=1 / 255))
SZ = {
 'hu': dict(nap='Miért sós\na tenger?', ovar='Ki élt itt\n500 éve?', oro='Miért van\nsörénye?', pek='Mennyi 3 croissant,\nha darabja 2 érme?', m=['Miért?', 'Hogyan?', 'Mikor?', 'Hol?', 'Mennyi?'],
   csend='Nem mindig\njut idő minden\nkérdésre.', itt='Itt jut.', ravez='Nem a választ adja.\nRávezet.', tanterv='1–8. osztály', tanterv2='nem csak szöveg: látványos feladatok', rend=('Évfolyamonként,\nleckéről leckére.', 'a magyar kerettanterv témakörei alapján', '4. osztály · Matematika', ['Szóbeli számolási eljárások', 'Fejben számolás', 'Írásbeli összeadás és kivonás', 'Írásbeli szorzás és osztás', 'Törtrészek', 'Negatív számok']), veg='Kérdezz\nbátran.', al='AI-tanár gyerekeknek', v=['Egy város,\nahol', 'közlekedni,', 'vásárolni,', 'nyomozni,', 'felfedezni', 'és tanulni\nlehet.']),
 'es': dict(nap='¿Por qué es\nsalado el mar?', ovar='¿Quién vivía aquí\nhace 500 años?', oro='¿Por qué tiene\nmelena?', pek='¿Cuánto cuestan\n3 cruasanes\na 2 monedas?', m=['¿Por qué?', '¿Cómo?', '¿Cuándo?', '¿Dónde?', '¿Cuánto?'],
   csend='No siempre\nhay tiempo para\ntodas las preguntas.', itt='Aquí sí.', ravez='No da la respuesta.\nGuía.', tanterv='1.º–6.º de Primaria', tanterv2='no solo texto: ejercicios visuales', rend=('Curso a curso,\nlección a lección.', 'temas del currículo LOMLOE', '4.º de Primaria · Matemáticas', ['Números grandes y aproximación', 'Multiplicación y división por dos cifras', 'Fracciones y decimales', 'Medidas y unidades', 'Área, ángulos y simetría', 'Expresiones y proporcionalidad sencilla']), veg='Pregunta\nsin miedo.', al='Profe con IA para niños', v=['Una ciudad\ndonde', 'cruzar\nla calle,', 'hacer\nla compra,', 'investigar,', 'descubrir', 'y aprender.'])}
def film(l):
    S = SZ[l]; L = l.upper(); van = lambda n: n + '_' + L if os.path.exists(D + n + '_' + L + '.mp4') else n + '_HU'; T = [0.0]; KATT.clear(); JEL = {}
    # minden jelenet: generátor → RGB kockák
    def kerdes(n, sz, h, be=.55, ss=0, m=96, torol=True):
        v = Vid(van(n), ss); N = int(h * FPS); ev = h - .5 if torol else None; elozo = 0
        for i in range(N):
            k = gepel(sz, i, be, h, ev, T[0]); mozog = 0 < k < len(sz)
            if k > elozo and sz[k - 1] != '\n': KATT.append((T[0] + i / FPS, 1))
            elif k < elozo and i % 3 == 0: KATT.append((T[0] + i / FPS, .45))
            elozo = k; yield ratesz(cv2.multiply(v(), grad, scale=1 / 255), szoveg(sz, m, k, kurz(i / FPS + .2, mozog)))
    def montazs():
        for n, sz, ss in zip(('hull', 'lab', 'trexA', 'mezo', 'zold'), S['m'], (1.0, .2, .2, .2, .2)):
            v = Vid(van(n), ss); KATT.append((T[0], 1.5))
            for i in range(29): yield ratesz(cv2.multiply(v(), grad, scale=1 / 255), szoveg(sz, 150, len(sz), True))
    def varos():
        be = [1.9, 1.45, 1.45, 2.5, 1.45, 3.05]; rk = np.array(Image.open(f'/tmp/w/rk_{l}.png').convert('RGB').resize((660, 660), Image.LANCZOS)); rm = kerek(660, 660, 36); JEL['vkep'] = []; t0 = T[0]; eltelt = 0
        for n, sz, h, q in zip(('legi2', 'atkel', 'vasar', 'nyom', 'felf', 'tanul'), S['v'], be, range(6)):
            v = Vid(van(n), .08); JEL['vkep'].append(t0 + eltelt); KATT.append((t0 + eltelt, 1.5 if q else 1.0)); e = 0; N = int(h * FPS)
            for i in range(N):
                k = gepel(sz, i, .10, 0, None, 0, 26)
                if k > e and sz[k - 1] != '\n': KATT.append((t0 + eltelt + i / FPS, .7))
                e = k; hk = cv2.multiply(v(), grad, scale=1 / 255)
                if n == 'nyom' and i / FPS > .75:  # a rejtély ablaka alulról becsúszik (valódi képernyőkép)
                    qk = min(1, (i / FPS - .75) / .5); qk = 1 - (1 - qk) ** 3; rak(hk, rk, rm, 210, int(H - 682 * qk))
                yield ratesz(hk, szoveg(sz, 124, k, kurz(i / FPS + .2, 0 < k < len(sz))))
            eltelt += N / FPS
    def csend():
        sz = S['csend']; f = np.zeros((H, W, 3), np.uint8); f[:] = (6, 9, 16); e = 0
        for i in range(int(4.3 * FPS)):
            k = gepel(sz, i, .7, 0, 3.75, 0, 21)
            if k > e and sz[k - 1] != '\n': KATT.append((T[0] + i / FPS, .8))
            e = k; yield ratesz(f.copy(), szoveg(sz, 96, k, kurz(i / FPS + .3, 0 < k < len(sz))))
    def chat():
        v = Vid(f'chat_{l}', .25); J = json.load(open(D + f'chat_{l}.json')); vv = 10.4; m = kerek(980, 1040, 46); a = J['a1'] - .25 + .2; e = 0; JEL['chat'] = T[0]
        for i in range(int(vv * FPS)):
            t = i / FPS; f = ALAP.copy(); q = min(1, t / .55); q = 1 - (1 - q) ** 3; k0 = v(); y = int(286 + (1 - q) * 1100); rak(f, k0, m, 50, y)
            sz, be, ki = (S['itt'], .1, a) if t < a + .42 else (S['ravez'], a + .42, None)
            k = gepel(sz, i, be, 0, ki, 0, 22)
            if k > e and sz[k - 1] != '\n': KATT.append((T[0] + t, .7))
            e = k; M = 96 if sz == S['itt'] else 74; yield rat2(f, szoveg(sz, M, k, kurz(t, 0 < k < len(sz))))
    def rat2(f, s): return np.roll(ratesz(np.roll(f, 30, 0), s), -30, 0)
    def rend():  # tanterv szerint, leckéről leckére: valódi témakörök, sorban kipipálva (a film a gyakorlatban is így működő haladást mutatja)
        JEL['rend'] = T[0]; cim, al, evf, tk = S['rend']; h0 = 5.6; N = int(h0 * FPS); e = 0; rh = 118; m = kerek(980, 130 + rh * len(tk), 44); zold = (31, 122, 77)
        def lap(kesz, uj):
            q = Image.new('RGB', (980, 130 + rh * len(tk)), 'white'); d = ImageDraw.Draw(q); d.text((44, 36), evf, font=betu(44), fill=(20, 40, 60))
            for j, n in enumerate(tk):
                y = 122 + j * rh; most = j == kesz
                if most: d.rounded_rectangle((24, y, 956, y + rh - 12), 24, fill=(232, 243, 255))
                c = (84, y + 53)
                if j < kesz: d.ellipse((c[0] - 30, c[1] - 30, c[0] + 30, c[1] + 30), fill=zold); d.line([(c[0] - 14, c[1] + 1), (c[0] - 4, c[1] + 12), (c[0] + 15, c[1] - 11)], fill='white', width=8, joint='curve')
                else: d.ellipse((c[0] - 30, c[1] - 30, c[0] + 30, c[1] + 30), outline=(47, 111, 208) if most else (190, 200, 210), width=5); w = d.textlength(str(j + 1), font=betu(32)); d.text((c[0] - w / 2, c[1] - 22), str(j + 1), font=betu(32), fill=(47, 111, 208) if most else (150, 160, 172))
                d.text((140, y + 28), n, font=betu(38), fill=(20, 40, 60) if j <= kesz else (120, 132, 146))
            return np.array(q)
        L = [lap(k, 0) for k in range(len(tk))]; elozo = -1
        for i in range(N):
            t = i / FPS; q = min(1, t / .55); q = 1 - (1 - q) ** 3; k = max(0, min(len(tk) - 1, int((t - 1.1) / .8))); f = ALAP.copy(); rak(f, L[k], m, 50, int(372 + (1 - q) * 1000))
            if k > max(elozo, 0): KATT.append((T[0] + t, 1.2))
            elozo = k; n = gepel(cim, i, .1, 0, None, 0, 24)
            if n > e and cim[n - 1] != '\n': KATT.append((T[0] + t, .7))
            e = n; f = rat2(f, szoveg(cim, 80, n, kurz(t, 0 < n < len(cim)))); p = Image.fromarray(f); ImageDraw.Draw(p).text((X0 + 2, 290), al, font=betu(40), fill=SARGA); yield np.array(p)
    def kartyak():
        ns = [('fk4_verkor', 1), ('fk4_foldszerk', 1), ('fk4_viragresz', 1), ('fk4_vakterkepvilag', 1), ('fk4_sejt', 1), ('fk4_vakterkep' + ('magyar' if l == 'hu' else 'spanyol'), 1)]; C = []; y = 0; JEL['kartya'] = T[0]
        for n, _ in ns:
            p = Image.open(f'/tmp/w/{n}_{l}.png').convert('RGB'); m = min(900 / p.width, 884 / p.height); p = p.resize((round(p.width * m), round(p.height * m)), Image.LANCZOS); q = Image.new('RGB', (980, p.height + 72), 'white'); q.paste(p, ((980 - p.width) // 2, 36)); a = np.array(q); C.append((a, kerek(980, a.shape[0], 40), y)); y += a.shape[0] + 44
        cim = Image.new('RGBA', (W, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(cim); d.text((X0, 66), S['tanterv'], font=betu(92), fill='white'); d.text((X0 + 3, 188), S['tanterv2'], font=betu(44), fill=SARGA); cim = np.array(cim)
        cel = [c[2] for c in C]; ido = 1.22; N = int((ido * len(C) + .1) * FPS)
        fej = ALAP.copy(); lagy = np.clip((330 - np.arange(H)) / 60, 0, 1)
        lm = cv2.merge([np.repeat((lagy * 255).astype(np.uint8)[:, None], W, 1)] * 3)
        for i in range(N):
            t = i / FPS; j = min(len(C) - 1, int(t / ido)); u = t - j * ido; e = min(1, u / .5); e = 1 - (1 - e) ** 4; el = cel[j - 1] if j else -900; g = el + (cel[j] - el) * e  # a kártya teteje a cím alá ér, az alja is látszik
            if u < 1 / FPS: KATT.append((T[0] + t, 1.2))
            f = ALAP.copy()
            for a, m, yy in C: rak(f, a, m, 50, int(round(yy - g)) + 330)
            f = cv2.add(cv2.multiply(f, 255 - lm, scale=1 / 255), cv2.multiply(fej, lm, scale=1 / 255)); c3 = cim[..., :3]; al = cv2.merge([cim[..., 3]] * 3); f[:330] = cv2.add(cv2.multiply(f[:330], 255 - al, scale=1 / 255), cv2.multiply(c3, al, scale=1 / 255)); yield f
    def zaro():
        v = Vid('veg_HU'); sz = S['veg']; e = 0; o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o); JEL['veg'] = T[0]
        d.text((X0, 488), 'TutorIAcademia', font=betu(92), fill=SARGA); d.text((X0 + 2, 604), S['al'], font=betu(46), fill='white'); d.text((X0 + 2, 668), 'tutoriacademia.com', font=betu(46), fill='white'); o = np.array(o); ol = cv2.merge([o[..., 3]] * 3); o = o[..., :3].copy()
        N = int(6.9 * FPS)
        for i in range(N):
            t = i / FPS; k = gepel(sz, i, .5, 0, None, 0, 12)
            if k > e and sz[k - 1] != '\n': KATT.append((T[0] + t, 1))
            e = k; f = ratesz(cv2.multiply(v(), grad, scale=1 / 255), szoveg(sz, 150, k, kurz(t, 0 < k < len(sz)))); a = np.clip((t - 2.6) / .5, 0, 1)
            if a > 0: al = cv2.convertScaleAbs(ol, alpha=a); f = cv2.add(cv2.multiply(f, 255 - al, scale=1 / 255), cv2.multiply(o, al, scale=1 / 255))
            z = min(1, (N - 1 - i) / 14); yield cv2.convertScaleAbs(f, alpha=z)
    J = [('nap', lambda: kerdes('nap', S['nap'], 5.4, 1.1)), ('ovar', lambda: kerdes('ovar', S['ovar'], 5.0, .25)), ('oro', lambda: kerdes('oro', S['oro'], 4.7, .25)), ('pek', lambda: kerdes('pek', S['pek'], 5.0, .2, m=84)),
         ('mont', montazs), ('csend', csend), ('chat', chat), ('rend', rend), ('varos', varos), ('kartya', kartyak), ('veg', zaro)]
    be = []; proba = []
    for n, g in J:
        JEL[n] = T[0]; o = D + f'w6_{n}_{l}.mp4'; db = 0
        if not KEP: ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '20', '-maxrate', '5M', '-bufsize', '10M', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-video_track_timescale', '15360', o + '.tmp.mp4'], stdin=subprocess.PIPE)
        kk = {'nap': (95,), 'ovar': (90,), 'oro': (90,), 'pek': (95,), 'mont': (10, 40, 70, 100, 130), 'csend': (85,), 'chat': (45, 150, 290), 'rend': (30, 85, 160), 'varos': (45, 85, 128, 160, 180, 200, 245, 270, 330), 'kartya': (30, 66, 104, 140, 176, 212), 'veg': (50, 150)}[n]
        for f in g():
            if KEP:
                if db in kk: proba.append(cv2.resize(f, (432, 540), interpolation=cv2.INTER_AREA))
            else: ff.stdin.write(f.tobytes())
            db += 1
        if not KEP: ff.stdin.close(); assert ff.wait() == 0; os.replace(o + '.tmp.mp4', o)
        be.append(o); T[0] += db / FPS
    print(l, round(T[0], 2), {k: round(v, 2) for k, v in JEL.items() if k != 'vkep'})
    if KEP:
        c = np.zeros((540 * ((len(proba) + 6) // 7), 432 * 7, 3), np.uint8)
        for i, p in enumerate(proba): c[i // 7 * 540:i // 7 * 540 + 540, i % 7 * 432:i % 7 * 432 + 432] = p
        Image.fromarray(c).save(D + f'proba6_{l}.jpg', quality=88); return
    import film_hang6; film_hang6.hang(D + f'hang6_{l}.wav', T[0], JEL, list(KATT))
    open(D + f'l6_{l}.txt', 'w').write(''.join(f"file '{x}'\n" for x in be))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', D + f'l6_{l}.txt', '-i', D + f'hang6_{l}.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=14', '-ar', '44100', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', D + f'varos_reklam7_{l}.mp4'], check=True); print(os.path.getsize(D + f'varos_reklam7_{l}.mp4') // 1024, 'KB')
for l in NYT: film(l)
