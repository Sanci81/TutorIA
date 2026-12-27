import sys,os; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
import stub
PORT=9500+os.getpid()%90; stub.indit(PORT)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':640,'height':400}); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=300000)
    for a in sys.argv[1:]:
        x,z=map(float,a.split(','))
        print(a,pg.evaluate("""([x,z])=>{const V=VAROS,N=V.G.walk.nodes,L=V.G.walk.links;const b=V.G.buildings.map(b=>[Math.hypot(N[b.node][0]-x,N[b.node][1]-z),b.nev]).sort((a,b)=>a[0]-b[0]).slice(0,2).map(q=>q[1]+' '+q[0].toFixed(1));const l=L.map((l,i)=>{const a=N[l.a],c=N[l.b],D=Math.hypot(c[0]-a[0],c[1]-a[1])||.01,t=Math.max(0,Math.min(1,((x-a[0])*(c[0]-a[0])+(z-a[1])*(c[1]-a[1]))/D/D));return [Math.hypot(a[0]+(c[0]-a[0])*t-x,a[1]+(c[1]-a[1])*t-z),l.type,D.toFixed(1)]}).sort((a,b)=>a[0]-b[0]).slice(0,5).map(q=>q[1]+' '+q[2]+'m@'+q[0].toFixed(1));return JSON.stringify([b,l,V.talajY({p:[x,z],typ:null}).toFixed(2)])}""",[x,z]))
    b.close()
