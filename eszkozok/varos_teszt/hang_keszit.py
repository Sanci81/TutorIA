# -*- coding: utf-8 -*-
"""TutorIA Island – az egyszerű mód mondatainak felvétele az Azure hangjával (EGYSZER kell, utána minden meghallgatás ingyen van).

  python eszkozok/varos_teszt/hang_keszit.py --ar     csak kiírja, mennyibe kerül (semmit nem küld el)
  python eszkozok/varos_teszt/hang_keszit.py          kiírja az árat, megkérdezi, és csak „igen” után dolgozik

A kulcsot az AZURE_SPEECH_KEY és AZURE_SPEECH_REGION környezeti változóból veszi; ha nincs, bekéri (nem írja ki, nem menti el).
Csak állandó mondatokat küld (hangok.json), gyerek adatát soha. Ami már megvan, azt nem készíti el újra.
A mondatok listáját a hangok.py gyűjti össze; ha a városban szöveg változik, azt kell előbb lefuttatni."""
import getpass, json, os, sys, time, urllib.error, urllib.request
from xml.sax.saxutils import escape

ITT = os.path.dirname(os.path.abspath(__file__)); CEL = os.path.normpath(os.path.join(ITT, '..', '..', 'static', 'varos', 'hang'))
HANG = {'hu': ('hu-HU', 'hu-HU-NoemiNeural'), 'es': ('es-ES', 'es-ES-ElviraNeural')}; AR = 16.0  # dollár / 1 millió karakter (Azure neurális hang)
JEGY = '0123456789abcdefghijklmnopqrstuvwxyz'


def b36(n):
    s = ''
    while True:
        n, m = divmod(n, 36); s = JEGY[m] + s
        if not n: return s


def jel(szoveg):  # ugyanaz az azonosító, amit az egyszeru.js számol
    h, k = 5381, 52711
    for c in szoveg:
        n = ord(c); h = ((h * 33) & 0xffffffff) ^ n; k = (k * 31 + n) & 0xffffffff
    return b36(h) + b36(k)


def main():
    lista = json.load(open(os.path.join(ITT, 'hangok.json'), encoding='utf-8')); kell = []; megvan = {'hu': [], 'es': []}
    for ny, mondatok in lista.items():
        for m in mondatok:
            j = jel(m); ut = os.path.join(CEL, ny, j + '.mp3')
            if os.path.exists(ut) and os.path.getsize(ut) > 500: megvan[ny].append(j)
            else: kell.append((ny, m, j, ut))
    kar = sum(len(m) for _, m, _, _ in kell); print(f'Hiányzó mondat: {len(kell)}, összesen {kar} karakter. Ára egyszer: kb. {kar / 1e6 * AR:.2f} dollár. Már kész: {sum(map(len, megvan.values()))}.')
    if '--ar' in sys.argv or not kell: iras(megvan); return
    if input('Elkészítsem? Írd be, hogy igen: ').strip().lower() != 'igen': print('Nem csináltam semmit.'); return
    kulcs = (os.environ.get('AZURE_SPEECH_KEY') or '').strip() or getpass.getpass('Azure beszéd kulcs (nem látszik): ').strip(); regio = (os.environ.get('AZURE_SPEECH_REGION') or '').strip() or input('Azure régió (pl. westeurope): ').strip()
    for i, (ny, m, j, ut) in enumerate(kell, 1):
        nyelv, hang = HANG[ny]; ssml = f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="{nyelv}"><voice name="{hang}"><prosody rate="-6%">{escape(m)}</prosody></voice></speak>'.encode('utf-8')
        ker = urllib.request.Request(f'https://{regio}.tts.speech.microsoft.com/cognitiveservices/v1', data=ssml, headers={'Ocp-Apim-Subscription-Key': kulcs, 'Content-Type': 'application/ssml+xml', 'X-Microsoft-OutputFormat': 'audio-24khz-48kbitrate-mono-mp3', 'User-Agent': 'TutorIA'})
        for proba in range(5):
            try: adat = urllib.request.urlopen(ker, timeout=30).read(); break
            except urllib.error.HTTPError as e:
                if e.code in (401, 403): print('A kulcs vagy a régió nem jó, megálltam.'); iras(megvan); return
                time.sleep(2 + proba * 4); adat = None
            except OSError: time.sleep(2 + proba * 4); adat = None
        if not adat: print('Kimaradt:', m); continue
        os.makedirs(os.path.dirname(ut), exist_ok=True); open(ut, 'wb').write(adat); megvan[ny].append(j)
        if i % 25 == 0 or i == len(kell): print(f'{i} / {len(kell)}'); iras(megvan)
        time.sleep(.05)
    iras(megvan); print('Kész. A static/varos/hang mappát kell feltölteni.')


def iras(megvan):
    os.makedirs(CEL, exist_ok=True); json.dump({k: sorted(set(v)) for k, v in megvan.items()}, open(os.path.join(CEL, 'lista.json'), 'w', encoding='utf-8'))


if __name__ == '__main__': main()
