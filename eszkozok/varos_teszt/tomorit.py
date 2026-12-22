# nagy adatfájlok tömörítése a böngészőnek (deflate + base64, kibontja: static/varos/uj/kibont.js)
# futtatás: python3 tomorit.py <forrás mappa> <cél mappa>   – a forrásban a készítők (felulet.py, *_modell.py) nyers kimenete van
import sys, re, json, zlib, base64, os
be, ki = sys.argv[1], sys.argv[2]
for f, eleje, vege in (('felulet_adat', 'var FELULET = ', ';\nif (typeof module !== "undefined") module.exports = FELULET;\n'), ('modell_adat', 'var MODELL_ADAT = ', ';\n'), ('auto_adat', 'Object.assign(MODELL_ADAT, ', ');\n'), ('repulo_adat', 'Object.assign(MODELL_ADAT, ', ');\n')):
    s = open(os.path.join(be, f + '.js'), encoding='utf-8').read()
    if 'KIBONT(' in s[:600]: print(f, 'már tömör'); continue
    fej = s[:s.index('*/') + 2]; i = s.index(eleje) + len(eleje); d, n = json.JSONDecoder().raw_decode(s[i:]); t = json.dumps(d, separators=(',', ':'), ensure_ascii=False).encode('utf-8'); c = zlib.compressobj(9, zlib.DEFLATED, -15, 9); z = c.compress(t) + c.flush()
    o = fej.replace(' */', ' Tömörítve: tomorit.py. */') + '\n' + eleje + 'JSON.parse(new TextDecoder().decode(KIBONT("' + base64.b64encode(z).decode() + '", ' + str(len(t)) + ')))' + vege
    open(os.path.join(ki, f + '.js'), 'w', encoding='utf-8').write(o); print(f, len(s), '->', len(o), 'maradek:', repr(s[i + n:i + n + 40]))
