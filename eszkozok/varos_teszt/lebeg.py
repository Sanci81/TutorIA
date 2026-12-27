# kihelyezett tárgyak (fa, lámpa, pad, autó, díszek) alja és a talaj: lebeg-e, elsüllyed-e
import sys,os; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
import stub
PORT=9500+os.getpid()%90; stub.indit(PORT)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--js-flags=--max-old-space-size=6000']); pg=b.new_page(viewport={'width':640,'height':400}); pg.add_init_script('window.FIX=1;'); pg.set_default_timeout(900000); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=300000)
    r=pg.evaluate("""()=>{const V=VAROS,T=V.THREE;V.jatek.zar();window.setIdo(11.5);window.walkMode();V.scene.updateMatrixWorld(true);const ki={};const v=new T.Vector3(),al=(x,z)=>V.palloY&&V.palloY(x,z)||V.alapY(x,z);
     const nez=(geo,mx,nev)=>{const g=geo;if(!g||!g.attributes.position)return;if(!g.boundingBox)g.computeBoundingBox();const B=g.boundingBox;let mn=1e9,x=0,z=0;for(let i=0;i<8;i++){v.set(i&1?B.max.x:B.min.x,i&2?B.max.y:B.min.y,i&4?B.max.z:B.min.z).applyMatrix4(mx);mn=Math.min(mn,v.y);x+=v.x/8;z+=v.z/8}
       if(x<0||x>1300||z<-50||z>900)return;const d=mn-al(x,z);const q=ki[nev]=ki[nev]||{n:0,L:[],S:[],m:new Map()};q.n++;const k=Math.round(d*10)/10;q.m.set(k,(q.m.get(k)||0)+1);if(d>.12&&q.L.length<400)q.L.push([+x.toFixed(1),+z.toFixed(1),+d.toFixed(2)])};
     V.LODOK.forEach((L,k)=>L.lista.forEach(x=>{if(L.rejt&&L.rejt.has(x))return;nez(L.K[x.m][0].geometry,x.mx,'LOD'+k+(L===V.hazLod?' ház':'')+' m'+x.m)}));
     return Object.entries(ki).map(([k,q])=>[k,q.n,[...q.m].sort((a,b)=>b[1]-a[1]).slice(0,5).map(a=>a[0]+'×'+a[1]).join(' '),q.L.length,q.L.slice(0,3)])}""")
    for x in r:
        if x[3]: print(x)
    b.close()
