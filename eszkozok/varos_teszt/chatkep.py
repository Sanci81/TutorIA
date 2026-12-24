# a valódi chat oldal helyi futtatása (API nélkül), váltógomb: python3 chatkep.py
import os, sys, threading, io, shutil, socket
R = '/tmp/claude-0/run'
for a, b in (('/tmp/sz2/hang/app.py', 'app.py'), ('/tmp/sz2/hang/database.py', 'database.py'), ('/tmp/sz2/hang/hang.py', 'hang.py'), ('/tmp/sz2/hang/abra_ellenor.py', 'abra_ellenor.py'), ('/tmp/sz2/hang/translations.py', 'translations.py'), ('/mnt/user-data/outputs/TutorIA/templates/chat.html', 'templates/chat.html')): shutil.copy(a, f'{R}/{b}')
os.environ.update(DATABASE_URL=f'sqlite:///{R}/t2.db', SECRET_KEY='x', OPENAI_API_KEY='sk-x', PROBA_OLDAL='1'); sys.path.insert(0, R); os.chdir(R)
import logging; logging.disable(logging.CRITICAL)
import app as A
from flask import session, redirect, request
@A.app.route('/_belep/<int:pid>')
def _b(pid):
    session.clear(); session['parent_id'] = pid
    if request.args.get('fogy'): session['teszt_hang_elfogyott'] = True
    return 'ok'
from werkzeug.serving import make_server
s = make_server('127.0.0.1', 5077, A.app, threaded=True); threading.Thread(target=s.serve_forever, daemon=True).start()
from playwright.sync_api import sync_playwright
from PIL import Image
im = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for pid, cid, targy, fogy, mod, w, h in ((1, 1, 'matematika', 0, 'chat', 1280, 720), (1, 1, 'matematika', 1, 'chat', 1280, 720), (1, 1, 'matematika', 0, 'voice', 700, 420), (1, 1, 'matematika', 0, 'chat', 844, 390), (1, 1, 'matematika', 1, 'voice', 390, 760), (1, 2, 'matematicas', 0, 'chat', 700, 420), (1, 2, 'matematicas', 1, 'chat', 1280, 720)):
        c = b.new_context(viewport={'width': w, 'height': h}); pg = c.new_page(); pg.goto(f'http://127.0.0.1:5077/_belep/{pid}' + ('?fogy=1' if fogy else '')); r = pg.goto(f'http://127.0.0.1:5077/children/{cid}/chat?subject={targy}&mode={mod}', timeout=120000); pg.wait_for_timeout(1500)
        g = pg.evaluate("[...document.querySelectorAll('.chat-mode-toggle')].map(x=>[x.tagName,x.innerText,x.className,Math.round(x.getBoundingClientRect().width),getComputedStyle(x).display])"); u = pg.url
        if fogy and pg.query_selector('.mt-elfogyott'): pg.evaluate("document.getElementById('hang-keret-jel')&&document.getElementById('hang-keret-jel').remove()"); pg.click('.mt-elfogyott'); pg.wait_for_timeout(300); g.append((pg.evaluate("(document.getElementById('hang-keret-jel')||{}).textContent") or '')[:60])
        print(targy, 'fogy' if fogy else '', mod, w, r.status, u[-60:], g); im.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB')); c.close()
    b.close()
k = [x.crop((0, 0, x.width, min(x.height, 330))) for x in im]; H = sum(x.height for x in k); c = Image.new('RGB', (1280, H), 'white'); y = 0
for x in k: c.paste(x, (0, y)); y += x.height
c.save('/tmp/sz/kk.jpg', quality=85); os._exit(0)
