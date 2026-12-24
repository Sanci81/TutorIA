# python3 ember_kep.py ki.jpg w h oszlop '[[K,nez,lod?],...]'
import base64,sys,json,io,threading,functools,http.server
from PIL import Image
from playwright.sync_api import sync_playwright
class _Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0), functools.partial(_Q, directory='/tmp/sz/web')); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
ki,w,h,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); L=json.loads(sys.argv[5])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':w,'height':h}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:900])); pg.on('console',lambda m:e.append(m.text[:3500]))
    pg.goto(f'http://127.0.0.1:{port}/uj/ember_proba.html')
    try: pg.wait_for_function('window.READY===true',timeout=60000)
    except Exception: print('nem indult el')
    K=[]
    for x in L: 
        try: K.append(Image.open(io.BytesIO(base64.b64decode(pg.evaluate('([w,h,k,n,l])=>KEP(w,h,k,n,l)',[w,h,x[0],x[1],x[2] if len(x)>2 else 0]).split(',')[1]))))
        except Exception as ex: print('hiba',str(ex)[:300]); break
    print('\n'.join(e[:12]) if any('ERROR' in x for x in e) else e[:3]); b.close()
n=len(K)
if n:
    I=Image.new('RGB',(w*min(o,n),h*((n+o-1)//o)))
    for i,k in enumerate(K): I.paste(k,((i%o)*w,(i//o)*h))
    I.save(ki,quality=91)
