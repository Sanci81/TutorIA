import sys,json,os; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
import stub
PORT=9200+os.getpid()%90; stub.indit(PORT)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':300,'height':220}); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=200000)
    n=pg.evaluate("""()=>{window.setIdo(12);const V=VAROS;V.jatek.zar();V.kovet||window.walkMode();const A=V.AJTOLISTA.map(o=>[o.id,o.g.position.x,o.g.position.z,o.rot,o.a.x,o.zp]);
      let k=0;V.hazLod.lista.forEach((q,i)=>{if(i%16||!q.y)return;const h=q.h,m=V.hazMinta[q.m];if(h.k==='lakas')return;A.push(['haz'+i+h.k,h.x,h.z,h.rot,m.ajto*q.sx,h.d/2+m.elo*q.sz])});window.AA=A;return A.length}"""); print(n,'bejárat',flush=True)
    for i in range(n):
        r=pg.evaluate("""i=>{const V=VAROS,TH=V.THREE,[id,gx,gz,rot,ax,zp]=AA[i],R=V.renderer,gl=R.getContext(),c=Math.cos(rot),s=Math.sin(rot),vil=(x,z)=>[gx+x*c+z*s,gz-x*s+z*c],q0=vil(ax,zp+1.5);V.figP[0]=q0[0];V.figP[1]=q0[1];V.ules={x:q0[0],z:q0[1],y:0,yaw:0,rejt:true};const P=[.8,1.5,2.3].map(d=>{const q=vil(ax,zp+d);return new TH.Vector3(q[0],V.JY+.01,q[1])}),ki=P.map(()=>''),cam=V.camera,RR=R.render,px=new Uint8Array(100);
          for(const [d,h] of [[7,3],[15,6],[28,11]])for(const a of [-1,0,1]){const q=vil(ax+Math.sin(a)*d,zp+1.5+Math.cos(a)*d),t=vil(ax,zp+1.5);V.szemKam=()=>{cam.position.set(q[0],V.alapY(q[0],q[1])+h,q[1]);cam.lookAt(t[0],.3,t[1]);cam.updateMatrixWorld()};R.render=()=>{};LEPKOCKA(.05,window.TT=(window.TT||1000)+400);R.render=RR;LEPKOCKA(.01,window.TT+=300);const w=gl.drawingBufferWidth,H=gl.drawingBufferHeight;P.forEach((p,k)=>{const v=p.clone().project(cam),X=Math.round((v.x+1)/2*w),Y=Math.round((v.y+1)/2*H);if(X<2||Y<2||X>w-3||Y>H-3){ki[k]+='-';return}gl.readPixels(X-1,Y-1,3,3,gl.RGBA,gl.UNSIGNED_BYTE,px);let r=0,g=0,b=0;for(let j=0;j<9;j++){r+=px[j*4];g+=px[j*4+1];b+=px[j*4+2]}ki[k]+=g>r*1.12&&g>b*1.25?'f':'k'})}return [id,ki.join(' ')]}""",i)
        if r[1].count('f')>=2: print(i,*r,flush=True)
    print('KÉSZ'); b.close()
