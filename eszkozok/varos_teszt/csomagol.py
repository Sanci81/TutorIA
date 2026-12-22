# az új város összes programja és adata egyetlen tömörített csomagban → web/uj/csomag.bin (a varos_uj.html tölti be, haladásjelzővel)
# MINDEN módosítás után újra kell futtatni, és a varos_uj.html-ben a verziószámot (V) léptetni!
import re, json, gzip, os
h = open('/tmp/sz/varos_uj.html', encoding='utf-8').read(); F = re.findall(r"'(\w+)'", re.search(r"for f in \[(.*?)\]", h).group(1)); R = [('three', '/tmp/sz/web/three.module.min.js')] + [(f, f'/tmp/sz/web/uj/{f}.js') for f in F]
B = [(n, open(p, 'rb').read()) for n, p in R]; fej = json.dumps([[n, len(b)] for n, b in B]).encode() + b'\n'; z = gzip.compress(fej + b''.join(b for _, b in B), 9, mtime=0)
open('/tmp/sz/web/uj/csomag.bin', 'wb').write(z); print('csomag', len(z) // 1024, 'KB; kibontva', sum(len(b) for _, b in B) // 1024, 'KB')
