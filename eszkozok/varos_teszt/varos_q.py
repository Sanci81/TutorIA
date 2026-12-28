# varos_q.py "js" : lekérdezés a kész városban
import sys,os; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
import stub,base64
PORT=9100+os.getpid()%400; stub.indit(PORT); NY=os.environ.get('NY','HU')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':int(os.environ.get('W',960)),'height':int(os.environ.get('H',540))}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:400])); pg.set_default_timeout(580000); pg.add_init_script('window.FIX=%s;'%os.environ.get('FIX','1')); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c={NY}&g=4')
    try: pg.wait_for_function('window.READY===true',timeout=300000)
    except Exception: print('NEM READY',e[:4]); raise SystemExit
    r=pg.evaluate("async js=>await eval('(async()=>{const V=VAROS;'+js+'})()')",open(sys.argv[1]).read() if os.path.exists(sys.argv[1]) else sys.argv[1])
    if isinstance(r,dict) and 'kep' in r:
        for i,k in enumerate(r.pop('kep')): open(os.environ.get('KI','/tmp/w/q')+f'{i}.jpg','wb').write(base64.b64decode(k.split(',')[1]))
    print(r,e[:5]); b.close()
