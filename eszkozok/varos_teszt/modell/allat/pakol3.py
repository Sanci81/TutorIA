# az állatkert összes állata egy fájlba: a régi modell_adat2 + az új, élethű állatok → static/varos/uj/modell_adat2.js (tömörítve, csak az állatkertnél töltődik le)
import json, zlib, base64, glob, re, os
t = open('/tmp/sz/modell3/regi2.js', encoding='utf-8').read(); b = re.search(r'KIBONT\("([^"]+)"', t).group(1); D = json.loads(zlib.decompress(base64.b64decode(b), -15)); N = {}
for f in sorted(glob.glob('/tmp/sz/modell3/a_*.json')) + ['/tmp/sz/modell3/cica2.json']: N.update(json.load(open(f)))
ALAPBAN = ('pingvin', 'teknos')   # ezek az alap modell_adat.js-ben vannak (a múzeum is használja őket)
[N.pop(k, None) for k in ALAPBAN]; [d.pop('n', None) for d in N.values()]; D.update(N); s = json.dumps(D, separators=(',', ':')).encode(); c = zlib.compressobj(9, zlib.DEFLATED, -15, 9); z = c.compress(s) + c.flush()
open('/tmp/sz/web/uj/modell_adat2.js', 'w').write('/* TutorIA Island – az állatkert lakói (készíti: eszkozok/varos_teszt/uj_allatok.py, cica.py, allat3.py, pakol3.py; ne szerkeszd kézzel) */\nObject.assign(MODELL_ADAT, JSON.parse(new TextDecoder().decode(KIBONT("' + base64.b64encode(z).decode() + '", ' + str(len(s)) + '))));\nwindow.MOD_FRISS && window.MOD_FRISS();\n'); print(len(D), 'állat, KB', len(z) * 4 // 3 // 1024)
