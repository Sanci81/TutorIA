import sys,os,base64,io; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
import stub
PORT=9700+os.getpid()%90; stub.indit(PORT)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':900,'height':500}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:400])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=300000)
    r=pg.evaluate("""()=>{const V=VAROS,J=V.jatek,R=V.renderer;J.zar();window.walkMode();window.setIdo(12);const rr=R.render.bind(R);R.render=()=>{};let t=0;const lep=()=>{t+=.05;window.LEPKOCKA(.05,1000+t*1000)};const O={be:0,ki:0,falban:0,hol:{}},el=new Map();let KE=null;
      for(let i=0;i<6000;i++){lep();V.F.peds.forEach(p=>{if(p.player)return;const v=p.vis&&p.rp,f=el.get(p.id);if(f&&!v){const d=V.AJTOLISTA.reduce((m,o)=>{const x=p.lx-o.g.position.x,z=p.lz-o.g.position.z;return Math.min(m,Math.hypot(x*Math.cos(o.rot)-z*Math.sin(o.rot)-o.a.x,x*Math.sin(o.rot)+z*Math.cos(o.rot)-o.zp))},99);if(d<1.7)O.be++;else{O.falban++;const k=[p.sofor?1:0,p.vis,!!p.pos,!!p.path,p.k,p.inside|0,!!p.elo,p.vissza,i].join();O.hol[k]=(O.hol[k]||0)+1}}if(v){p.lx=p.rp[0];p.lz=p.rp[1]}el.set(p.id,v);if(!KE&&p.elo&&p.elo.bent&&p.elo.tovabb===null&&p.elo.t>.3&&p.rp){KE=[p.rp.slice(),p.elo.o.id,p.py]; const o=p.elo.o,c=V.camera,s=Math.sin(o.rot),k=Math.cos(o.rot);V.figP[0]=p.rp[0]+s*9;V.figP[1]=p.rp[1]+k*9;for(let q=0;q<2;q++)lep();c.position.set(p.rp[0]+s*6+k*2,2.2,p.rp[1]+k*6-s*2);c.near=.1;c.lookAt(p.rp[0],1.2,p.rp[1]);c.updateProjectionMatrix();R.shadowMap.needsUpdate=true;rr(V.scene,c);KE.push(R.domElement.toDataURL('image/jpeg',.9))}})}
      return [JSON.stringify(O),KE]}"""); print(r[0],r[1][1:3] if r[1] else None,e[:3])
    if r[1]: open('/tmp/w/a.jpg','wb').write(base64.b64decode(r[1][3].split(',')[1]))
    b.close()
