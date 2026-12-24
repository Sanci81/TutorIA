# feladatok képe a valódi chat oldalon (API nélkül): python3 fkep.py "hu:terkepjel:-,es:terkepjel:-,hu:varosom:angol" gep,mob [kor]
import os, sys, threading, io, shutil
R = '/tmp/claude-0/run'; O = '/mnt/user-data/outputs/TutorIA'
for a, b in (('/tmp/sz2/hang/app.py', 'app.py'), ('/tmp/sz2/hang/database.py', 'database.py'), ('/tmp/sz2/hang/hang.py', 'hang.py'), ('/tmp/sz2/hang/abra_ellenor.py', 'abra_ellenor.py'), ('/tmp/sz2/hang/translations.py', 'translations.py'), (O + '/templates/chat.html', 'templates/chat.html')): shutil.copy(a, f'{R}/{b}')
shutil.copytree(O + '/static/terkep', R + '/static/terkep', dirs_exist_ok=True)
os.environ.update(DATABASE_URL=f'sqlite:///{R}/t2.db', SECRET_KEY='x', OPENAI_API_KEY='sk-x', PROBA_OLDAL='1', ADMIN_EMAILEK=__import__('sqlite3').connect(f'{R}/t2.db').execute('select email from parents where id=1').fetchone()[0]); sys.path.insert(0, R); os.chdir(R)
import logging; logging.disable(logging.CRITICAL)
import app as A
from flask import session
@A.app.route('/_belep/<int:pid>/<ny>')
def _b(pid, ny): session.clear(); session['parent_id'] = pid; session['lang'] = ny; return 'ok'
from werkzeug.serving import make_server
s = make_server('127.0.0.1', 5078, A.app, threaded=True); threading.Thread(target=s.serve_forever, daemon=True).start()
from playwright.sync_api import sync_playwright
from PIL import Image
E = [x.split(':') for x in sys.argv[1].split(',')]; N = (sys.argv[2] if len(sys.argv) > 2 else 'gep').split(','); JS = sys.argv[3] if len(sys.argv) > 3 else ''; im = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for vn in N:
        for old, t, ny in E:
            es = old == 'es'; cid, tr = (2, 'extranjera' if ny != '-' else 'conocimiento') if es else (1, 'idegen_nyelv' if ny != '-' else 'matematika')
            c = b.new_context(viewport={'gep': {'width': 1366, 'height': 900}, 'mob': {'width': 390, 'height': 844}}[vn], is_mobile=vn == 'mob', has_touch=vn == 'mob'); pg = c.new_page(); h = []; pg.on('pageerror', lambda e: h.append(str(e)[:200])); pg.goto(f'http://127.0.0.1:5078/_belep/1/{old}')
            u = f'http://127.0.0.1:5078/children/{cid}/chat?subject={tr}&mode=chat&proba={t}' + (f'&language={ny}' if ny != '-' else ''); pg.goto(u); pg.evaluate("()=>{try{for(let i=0;i<40;i++)localStorage.setItem('ai_tajekoztato_'+i,'1')}catch(e){}}"); pg.goto(u); pg.wait_for_timeout(3500)
            pg.screenshot(path='/tmp/sz/fk_oldal.png'); print([x for x in pg.evaluate("[...document.querySelectorAll('[class*=feladat]')].map(x=>x.tagName+'.'+x.className).slice(0,8)")]); e = pg.query_selector('#munkater .feladat, .feladat-dm-' + t); print(old, t, ny, vn, 'hibák:', h, pg.url[-70:] if not e else '')
            if e:
                if JS: print(pg.evaluate(JS)); pg.wait_for_timeout(500)
                im.append(Image.open(io.BytesIO(e.screenshot())).convert('RGB'))
            c.close()
    b.close()
if im:
    x = y = 0; sor = 0; hely = []
    for k in im:
        if x + k.width > 1700: x = 0; y += sor + 8; sor = 0
        hely.append((x, y)); x += k.width + 8; sor = max(sor, k.height)
    c = Image.new('RGB', (1700, y + sor), 'white'); [c.paste(k, h) for k, h in zip(im, hely)]; c.save('/tmp/sz/kk.jpg', quality=86)
os._exit(0)
