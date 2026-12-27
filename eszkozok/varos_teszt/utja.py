import sys,os; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
import stub
PORT=9850+os.getpid()%40; stub.indit(PORT); id,a=sys.argv[1:3]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':760,'height':420}); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=200000)
    print(pg.evaluate("""async ([id,a])=>{const V=VAROS,J=V.jatek,b=J.EPID[id];J.zar();V.kovet||window.walkMode();V.renderer.render=()=>{};J.tedd(b.node===undefined?b.kapu:b.node);await V.belso.nyit(id,b);J.zar();const T=V.belso.terem;return a.split(';').map(s=>{const q=s.split(',').map(Number),l=V.belso.utKeres(T,[T.ajto[0],T.ajto[1]-2.5],q);return s+' → '+(l?l.map(p=>p.map(v=>v.toFixed(1)).join(',')).join(' | '):'nincs')}).join('\\n')}""",[id,a])); b.close()
