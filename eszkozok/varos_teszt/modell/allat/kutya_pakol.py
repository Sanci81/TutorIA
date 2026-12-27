# a családi kutya hálója → static/varos/uj/kutya_adat.js   (előtte: python3 uj3.py eb)
import json, zlib, base64
d = json.load(open('/tmp/sz/modell3/a_eb.json')); [v.pop('n', None) for v in d.values()]
s = json.dumps(d, separators=(',', ':')).encode(); c = zlib.compressobj(9, zlib.DEFLATED, -15, 9); z = c.compress(s) + c.flush()
o = '/* TutorIA Island – a családi kutya hálója (készíti: eszkozok/varos_teszt/modell3/uj3.py eb + kutya_pakol.py; ne szerkeszd kézzel) */\nObject.assign(window.MODELL_ADAT, JSON.parse(new TextDecoder().decode(KIBONT("' + base64.b64encode(z).decode() + '", %d))));\n' % len(s)
open('/tmp/sz/web/uj/kutya_adat.js', 'w', encoding='utf-8').write(o); print(len(o) // 1024, 'KB')
