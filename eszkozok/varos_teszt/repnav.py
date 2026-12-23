import sys; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
import stub, os
os.chdir('/tmp/sz'); srv=stub.indit(8875)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':600,'height':400}); pg.on('pageerror',lambda x:print('HIBA',x)); pg.add_init_script('window.FIX=1;'); pg.goto('http://127.0.0.1:8875/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=200000)
    print(pg.evaluate("""async()=>{const B=VAROS.belso;VAROS.jatek.zar();await B.nyit('repter',{nev:'Repülőtér',p:[0,0],rot:0,node:VAROS.homeB.node});const T=B.terem,g=T.gk[0],nx=T.nx,nz=T.nz,ki=[T.w,T.d,nx,nz],be=[Math.floor((0+T.w/2)/.25),Math.floor((3+T.d/2)/.25)];const L=new Uint8Array(nx*nz),q=[be[1]*nx+be[0]];L[q[0]]=1;while(q.length){const k=q.pop(),x=k%nx,y=(k-x)/nx;for(const [a,c] of [[1,0],[-1,0],[0,1],[0,-1]]){const i=x+a,j=y+c;if(i<0||j<0||i>=nx||j>=nz)continue;const m=j*nx+i;if(L[m]||g[m])continue;L[m]=1;q.push(m)}}
    const sor=[];for(let j=0;j<nz;j+=4){let r='';for(let i=0;i<nx;i+=3)r+=L[j*nx+i]?'.':g[j*nx+i]?'#':'o';sor.push(((j+.5)*.25-T.d/2).toFixed(1).padStart(6)+' '+r)}return ki.join(' ')+'\\n'+sor.join('\\n')}"""))
    b.close()
