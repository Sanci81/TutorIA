import sys,json,os,base64,io; sys.path.insert(0,'/tmp/sz')
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
import stub
PORT=9200+os.getpid()%90; stub.indit(PORT); KI=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=b.new_page(viewport={'width':480,'height':360}); e=[]; pg.on('pageerror',lambda x:e.append(str(x)[:300])); pg.add_init_script('window.FIX=1;'); pg.goto(f'http://127.0.0.1:{PORT}/varos-uj?c=HU&g=4'); pg.wait_for_function('window.READY===true',timeout=200000)
    pg.evaluate("()=>{window.setIdo(12);VAROS.jatek.zar();VAROS.kovet||window.walkMode()}")
    for i in json.loads(sys.argv[2]):
        for d,h,a in [[7,3,0],[9,3.5,.9],[13,5,-.9],[24,16,.2]]:
            r=pg.evaluate("""([i,d,h,a])=>{const V=VAROS,o=V.AJTOLISTA[i],R=V.renderer,c=Math.cos(o.rot),s=Math.sin(o.rot),vil=(x,z)=>[o.g.position.x+x*c+z*s,o.g.position.z-x*s+z*c],q0=vil(o.a.x,o.zp+1.5);V.figP[0]=q0[0];V.figP[1]=q0[1];V.ules={x:q0[0],z:q0[1],y:0,yaw:o.rot,rejt:true};const q=vil(o.a.x+Math.sin(a)*d,o.zp+1.5+Math.cos(a)*d),cam=V.camera,t=vil(o.a.x,o.zp+1);V.szemKam=()=>{cam.position.set(q[0],V.alapY(q[0],q[1])+h,q[1]);cam.lookAt(t[0],V.alapY(t[0],t[1])+.8,t[1]);cam.updateMatrixWorld()};const RR=R.render;R.render=()=>{};V.friss();for(let k=0;k<3;k++)LEPKOCKA(.05,window.TT=(window.TT||1000)+400);V.lodFriss();V.nagyFriss();LEPKOCKA(.05,window.TT+=400);R.render=RR;LEPKOCKA(.01,window.TT+=30);return [o.id,document.getElementById('c').toDataURL('image/jpeg',.85)]}""",[i,d,h,a])
            im=Image.open(io.BytesIO(base64.b64decode(r[1].split(',')[1]))).convert('RGB').resize((480,360)); ImageDraw.Draw(im).text((5,5),f'{i} {r[0]}',fill=(255,0,0)); KI.append(im)
    print(e[:2]); b.close()
o=4; c=Image.new('RGB',(480*o,360*((len(KI)+o-1)//o)))
for i,k in enumerate(KI): c.paste(k,(i%o*480,i//o*360))
c.save(sys.argv[1],quality=86)
