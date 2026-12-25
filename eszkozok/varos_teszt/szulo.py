import os, sys, threading, io, json, shutil
R='/tmp/claude-0/run'; shutil.copy(R+'/t2.db',R+'/t3.db')
os.environ.update(DATABASE_URL=f'sqlite:///{R}/t3.db', SECRET_KEY='x', OPENAI_API_KEY='sk-x', PROBA_OLDAL='1'); sys.path.insert(0,R); os.chdir(R)
import logging; logging.disable(logging.WARNING)
import app as A, database as D
from flask import session
from datetime import datetime,timedelta,timezone,date
@A.app.route('/_belep/<int:pid>/<ny>')
def _b(pid,ny): session.clear(); session['parent_id']=pid; session['lang']=ny; return 'ok'
if os.environ.get('TISZTA'):
    import sqlite3; _c=sqlite3.connect(R+'/t3.db'); [_c.execute(q) for q in ('delete from vocabulary','delete from child_learning_time','delete from chat_messages')]; _c.commit(); _c.close()
now=datetime.now(timezone.utc); db=D._session()
def ora(cid,targy,ny,tid,ev,tema,percek,elem,szavak=()):
    s=D.ChatSession(child_id=cid,subject=targy,language=ny,topic_id=tid,grade=ev,curriculum_position={'current_topic':tema}); db.add(s); db.flush(); db.add(D.ChatMessage(session_id=s.id,role='user',content='x',created_at=now))
    db.add(D.Tudasterkep(session_id=s.id,adat=json.dumps({'kor':5,'e':{n:{'n':n,'m':m,'a':a} for n,m,a in elem}})))
    for d,p in percek: db.add(D.ChildLearningTime(child_id=cid,subject=ny or targy,topic_id=tid,grade=ev,date=(now-timedelta(days=d)).date(),minutes=p,session_start=now))
    for a,b in szavak: db.add(D.Vocabulary(child_id=cid,subject=targy,language=ny,topic_id=tid,word_native=a,word_foreign=b))
ora(1,'idegen_nyelv','angol','t1',7,'My day – A napom',[(0,12.4),(2,9),(5,14)],[('wake up','felébredni','biztos'),('breakfast','reggeli','biztos'),('always','mindig','tanult'),('usually','általában','hibazott')],[('felébredni','wake up'),('reggeli','breakfast'),('mindig','always'),('általában','usually')])
ora(1,'matematika_5-8.json','','t3',7,'Racionális számok, hatványozás',[(1,18),(2,7)],[('2³ = 8','','biztos'),('negatív szám szorzása','','tanult'),('műveleti sorrend','','hibazott')])
ora(2,'matematicas','','t2',6,'Fracciones y decimales',[(0,16),(3,11)],[('fracción equivalente','','biztos'),('denominador común','','tanult'),('simplificar','','hibazott')])
ora(2,'extranjera','angol','t1',6,'Daily routines',[(1,13)],[('breakfast','desayuno','biztos'),('homework','deberes','tanult')],[('desayuno','breakfast'),('deberes','homework')])
db.commit(); db.close()
from werkzeug.serving import make_server
s=make_server('127.0.0.1',5079,A.app,threaded=True); threading.Thread(target=s.serve_forever,daemon=True).start()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for i,(pid,ny,ut,w,h) in enumerate(json.loads(sys.argv[1])):
        c=b.new_context(viewport={'width':w,'height':h}); pg=c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:200])); pg.goto(f'http://127.0.0.1:5079/_belep/{pid}/{ny}'); r=pg.goto(f'http://127.0.0.1:5079{ut}',timeout=120000); pg.wait_for_timeout(900)
        print(ut,ny,w,r.status,er,'szélesség túl:',pg.evaluate('document.documentElement.scrollWidth-innerWidth')); pg.screenshot(path=f'/tmp/sz2/sz{i}.png',full_page=True); c.close()
    b.close()
os._exit(0)
