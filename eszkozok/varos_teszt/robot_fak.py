import sys,os,base64,io; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image
import stub
PORT=9700+os.getpid()%90; stub.indit(PORT)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':900,'height':500}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:400])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=300000)
    # 1) törzsbe lépés: gyerek + járókelők 3 percig
    print(pg.evaluate("""()=>{const V=VAROS,J=V.jatek,R=V.renderer;J.zar();window.walkMode();window.setIdo(12);const rr=R.render;R.render=()=>{};let t=0;const lep=()=>{t+=.05;window.LEPKOCKA(.05,1000+t*1000)};const N=V.G.walk.nodes,P=V.player;let gy=0,em=0,L=0,jel=[],elfordul=0;const vart=[];let elozoY=null,rang=0,var_=0;
      const cel=V.G.buildings.filter(b=>V.G.walk.comp[b.node]===V.G.walk.comp[P.at]).map(b=>b.node);let ci=0;
      for(let i=0;i<4200;i++){if(!P.path&&P.pending==null)window.VAROS.F.goTo(P,cel[(ci++*7)%cel.length]);lep();let kr=0;V.torzsek.korul(V.figP[0],V.figP[1],q=>{if(Math.hypot(q[0]-V.figP[0],q[1]-V.figP[1])<q[2]+.12){kr=1}});if(kr){gy++;if(jel.length<5&&(!jel.length||Math.hypot(jel[jel.length-1][0]-V.figP[0],jel[jel.length-1][1]-V.figP[1])>4))jel.push(V.figP.map(v=>+v.toFixed(1)))}
        if(P.var){var_++;const y=V.fig.rotation.y;if(elozoY!==null){const d=y-elozoY;if(Math.abs(d)>.02)rang++}elozoY=y}else elozoY=null;
        if(i%5==0)V.F.peds.forEach(p=>{if(!p.vis||p.player||!p.rp)return;L++;V.torzsek.korul(p.rp[0],p.rp[1],q=>{if(Math.hypot(q[0]-p.rp[0],q[1]-p.rp[1])<q[2]+.1)em++})})}
      R.render=rr;return JSON.stringify({gyerek_torzsben:gy,hol:jel,emberek:[em,L],zebranal:var_,forog:rang})}"""),e[:3])
    b.close()
