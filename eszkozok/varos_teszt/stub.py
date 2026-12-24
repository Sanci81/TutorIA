# próbaszerver: a valódi oldal (sablon) helyettesítője, kitalált adatokkal
import http.server, functools, json, threading, re
ALL = {'erme': 60, 'perc': 0, 'log': []}
HU4 = ['Magyar nyelv és irodalom', 'Matematika', 'Környezetismeret', 'Etika', 'Ének-zene', 'Vizuális kultúra', 'Technika és tervezés', 'Testnevelés', 'Digitális kultúra', 'Idegen nyelv']
ES3 = [('conocimiento', 'Conocimiento del Medio'), ('artistica', 'Educación Artística'), ('fisica', 'Educación Física'), ('lengua', 'Lengua Castellana y Literatura'), ('extranjera', 'Lengua Extranjera'), ('matematicas', 'Matemáticas'), ('valores', 'Educación en Valores Cívicos y Éticos')]
def cfg(curr, grade):
    s = HU4 if curr == 'HU' else ES3
    if curr == 'HU' and grade <= 2: s = ['Magyar nyelv és irodalom', 'Matematika', 'Etika', 'Ének-zene', 'Vizuális kultúra', 'Technika és tervezés', 'Testnevelés']
    ar = json.loads(open('/tmp/sz/arak.json').read())
    return dict(be=True, childId=1, curr=curr, grade=grade, egyszeru=grade <= 2, csakHang=grade == 1, subjects=[dict(value=x[0], label=x[1]) if isinstance(x, tuple) else dict(value=x, label=x) for x in s if x != ES3[6] or grade > 4], napi='/stub/napi', tanulasElol=True, chatBase='/stub/chat', allapot='/stub/allapot', vasarlas='/stub/vasarlas', kartyabolt='/stub/bolt', album='/stub/album', arak=ar, erme=ALL['erme'], perc=ALL['perc'])
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def ki(self, t, b, c=200): self.send_response(c); self.send_header('Content-Type', t); self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        u, _, q = self.path.partition('?')
        if u == '/stub/allapot': return self.ki('application/json', json.dumps(dict(ok=True, erme=ALL['erme'], perc=ALL['perc'])).encode())
        if u.startswith('/stub/chat'): ALL['log'].append(self.path); return self.ki('text/html; charset=utf-8', f'<html><body style="font:28px Arial;padding:40px;background:#eef7ff"><h1>TANÓRA (próba)</h1><p id="p">{q}</p><script>addEventListener("beforeunload",()=>navigator.sendBeacon("/stub/vege"))</script></body></html>'.encode())
        if u.startswith('/stub/'): return self.ki('text/html; charset=utf-8', f'<h1>{u}</h1>'.encode())
        if u.endswith('csomag.bin') and not __import__('os').environ.get('CSOMAG'): return self.ki('text/plain', b'', 404) # próbánál mindig a friss, külön fájlok
        if u == '/varos-uj':
            m = dict(x.split('=') for x in q.split('&') if '=' in x); t = open(__import__('os').environ.get('SABLON', '/tmp/sz/varos_uj.html')).read(); c = cfg(m.get('c', 'HU'), int(m.get('g', 4))); c['figura'] = m.get('f', '')
            import jinja2; t = jinja2.Template(t, autoescape=True).render(cfg=c, proba_oldal=True, url_for=lambda n, **k: ('/' + k['filename'].replace('varos/', '', 1)) if n == 'static' else '/stub/' + n); return self.ki('text/html; charset=utf-8', t.encode())
        return super().do_GET()
    def do_POST(self):
        b = self.rfile.read(int(self.headers.get('Content-Length') or 0))
        if self.path == '/stub/vege': ALL['log'].append('VEGE'); ALL['perc'] += 12; ALL['erme'] += 50; return self.ki('text/plain', b'ok')
        if self.path == '/stub/napi':
            k = json.loads(b)['feladat']; ad = {'lista': 1, 'felf': 1, 'mind': 2}[k]
            if ALL['perc'] < 5: return self.ki('application/json', json.dumps(dict(ok=False, hiba='tanulas', erme=ALL['erme'], perc=ALL['perc'])).encode())
            ALL['erme'] += ad; return self.ki('application/json', json.dumps(dict(ok=True, kapott=ad, erme=ALL['erme'], perc=ALL['perc'])).encode())
        if self.path == '/stub/vasarlas':
            k = json.loads(b)['kosar']; ar = json.loads(open('/tmp/sz/arak.json').read()); o = sum(ar[i] * n for i, n in k.items())
            if o > ALL['erme']: return self.ki('application/json', json.dumps(dict(ok=False, hiba='keves', hiany=o - ALL['erme'], erme=ALL['erme'], perc=ALL['perc'])).encode())
            ALL['erme'] -= o; return self.ki('application/json', json.dumps(dict(ok=True, ar=o, erme=ALL['erme'], perc=ALL['perc'])).encode())
        self.ki('text/plain', b'', 404)
def indit(port):
    s = http.server.ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=__import__('os').environ.get('WEB', '/tmp/sz/web'))); threading.Thread(target=s.serve_forever, daemon=True).start(); return s
