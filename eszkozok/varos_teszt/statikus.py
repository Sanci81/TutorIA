# a bejelentkezés nélküli próbaoldal (static/varos/uj/varos3d.html) előállítása a sablonból
import jinja2, re
t = open('/tmp/sz/varos_uj.html').read()
t = re.sub(r'window\.VAROS_CFG = \{\{ cfg\|tojson \}\}; ', '', t)
t = re.sub(r'<a href="\{\{ url_for\(\'(select_tasks|dashboard)\'.*?</a>', '', t)
h = jinja2.Template(t).render(proba_oldal=True, cfg={'curr': 'HU'}, url_for=lambda n, **k: '../three.module.min.js' if 'three' in k['filename'] else '../../' + k['filename'] if k['filename'].startswith('css/') else ('../' if k['filename'] == 'varos/' else k['filename'].split('/')[-1]))
open('/tmp/sz/web/uj/varos3d.html', 'w').write(h); print('kész', len(h), 'cfg' in h)
