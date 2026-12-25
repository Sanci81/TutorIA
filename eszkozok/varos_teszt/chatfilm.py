import os, sys, threading, io, json, shutil, sqlite3, base64
R='/tmp/claude-0/run'; DB=R+'/t6.db'; shutil.copy(R+'/t2.db',DB)
c=sqlite3.connect(DB); print([x[1] for x in c.execute('pragma table_info(children)')])
c.execute("update children set grade='5',grade_hu=5,grade_es=5,name=case id when 1 then 'Bence' else 'Lucía' end where id in (1,2)")
for k in ('grade_num','grade_level','active_grade'):
    try: c.execute(f"update children set {k}=5 where id in (1,2)")
    except Exception as e: pass
for q in ('delete from vocabulary','delete from chat_messages','delete from chat_sessions','delete from child_learning_time'): c.execute(q)
c.commit(); c.close()
os.environ.update(DATABASE_URL=f'sqlite:///{DB}', SECRET_KEY='x', OPENAI_API_KEY='sk-x', PROBA_OLDAL='1'); sys.path.insert(0,R); os.chdir(R)
import logging; logging.disable(logging.CRITICAL)
import app as A
from flask import session
@A.app.route('/_belep/<int:pid>/<ny>')
def _b(pid,ny): session.clear(); session['parent_id']=pid; session['lang']=ny; return 'ok'
from werkzeug.serving import make_server
s=make_server('127.0.0.1',5081,A.app,threaded=True); threading.Thread(target=s.serve_forever,daemon=True).start()
from playwright.sync_api import sync_playwright
